# average walk out of recordings of the CMU motion library (mocap.cs.cmu.edu, BVH by cgspeed). python3 gait.py <folder with 07_01-03 08_01-03 12_01 16_15 35_01-02 39_01 .bvh>
import numpy as np,glob,sys
def load(f):
    J=[];st=[];L=open(f).read().split('\n');i=0;ch=0
    while not L[i].startswith('MOTION'):
        w=L[i].split()
        if w and w[0] in('ROOT','JOINT','End'): J.append(dict(n=w[1],p=st[-1] if st else -1,c=0));cur=len(J)-1
        elif w and w[0]=='{': st.append(cur)
        elif w and w[0]=='}': st.pop()
        elif w and w[0]=='OFFSET': J[cur]['o']=np.array(list(map(float,w[1:4])))
        elif w and w[0]=='CHANNELS': J[cur]['c']=int(w[1]);J[cur]['i']=ch;ch+=int(w[1])
        i+=1
    n=int(L[i+1].split()[1]);D=np.array([list(map(float,l.split())) for l in L[i+3:i+3+n] if l.strip()]);return J,D[1:]
def R(a,k):
    a=np.radians(a);c,s=np.cos(a),np.sin(a);o=np.ones_like(a);z=np.zeros_like(a)
    m={'z':[[c,-s,z],[s,c,z],[z,z,o]],'y':[[c,z,s],[z,o,z],[-s,z,c]],'x':[[o,z,z],[z,c,-s],[z,s,c]]}[k];return np.moveaxis(np.array(m),2,0)
def fk(J,D):
    P={};Q={}
    for k,j in enumerate(J):
        if j['c']: b=D[:,j['i']+j['c']-3:j['i']+j['c']];r=R(b[:,0],'z')@R(b[:,1],'y')@R(b[:,2],'x')
        else: r=np.tile(np.eye(3),(len(D),1,1))
        if j['p']<0: Q[k]=r;P[k]=D[:,:3]
        else: Q[k]=Q[j['p']]@r;P[k]=P[j['p']]+Q[j['p']]@j['o']
    return {j['n']+('' if j['n']!='Site' else str(k)):P[k] for k,j in enumerate(J)}
keys=['thigh','knee','foot','arm','elbow'];N=64;A={k:[] for k in keys};B={k:[] for k in['pelyaw','shyaw','sway','bob','lean']}
from scipy.signal import find_peaks
for f in sorted(glob.glob(sys.argv[1]+'/*.bvh')):
    J,D=load(f);p=fk(J,D);h=p['Hips'];n=len(h);w=40
    ker=np.ones(121)/121
    d=np.gradient(h[:,[0,2]],axis=0);d=np.array([np.convolve(np.pad(d[:,k],60,'edge'),ker,'valid') for k in(0,1)]).T;sp=np.linalg.norm(d,axis=1);d/=sp[:,None];u=np.stack([d[:,0],0*sp,d[:,1]],1);s=np.stack([d[:,1],0*sp,-d[:,0]],1)# s = to the walker's left
    leg=np.mean([np.linalg.norm(p[a]-p[b],axis=1).mean() for a,b in(('LeftUpLeg','LeftLeg'),('LeftLeg','LeftFoot'),('RightUpLeg','RightLeg'),('RightLeg','RightFoot'))])*2
    m=.80/leg; v=sp.mean()*120*m
    dot=lambda a,b:(a*b).sum(1)
    ang=lambda a,b:np.degrees(np.arctan2(dot(p[b]-p[a],u),-(p[b]-p[a])[:,1]))
    row=[];lean=np.degrees(np.arctan2(dot(p['Neck']-h if np.linalg.norm(p['Neck']-h)>.1 else p['Neck1']-h,u),(p['Neck1']-h)[:,1]))
    yaw=lambda a,b:np.degrees(np.arctan2(dot(p[a]-p[b],u),dot(p[a]-p[b],s)))
    path=np.array([np.convolve(np.pad(h[:,k],60,'edge'),ker,'valid') for k in(0,2)]).T;off=np.stack([h[:,0]-path[:,0],0*sp,h[:,2]-path[:,1]],1)
    cnt=0
    for side,sg in(('Left',1),('Right',-1)):
        fw=dot(p[side+'Foot']-h,u);pk,_=find_peaks(fw,distance=80,prominence=.3*leg)
        th=ang(side+'UpLeg',side+'Leg');sh=ang(side+'Leg',side+'Foot');to=p[side+'ToeBase']-p[side+'Foot'];ft=np.degrees(np.arctan2(to[:,1],dot(to,u)))
        ar=ang(side+'Arm',side+'ForeArm');fa=ang(side+'ForeArm',side+'Hand')
        for a,b in zip(pk[:-1],pk[1:]):
            if b-a>190 or a<20 or b>n-20: continue
            t=np.linspace(a,b,N,endpoint=False);I=lambda x:np.interp(t,np.arange(n),x)
            base=np.sort(ft[a:b])[len(ft[a:b])//2] if False else np.median(ft[int(a+.15*(b-a)):int(a+.35*(b-a))])
            for k,x in zip(keys,(th,th-sh,ft-base,ar,fa-ar)): A[k].append(I(x))
            B['pelyaw'].append(I(yaw('LeftUpLeg','RightUpLeg'))*sg);B['shyaw'].append(I(yaw('LeftArm','RightArm'))*sg);B['sway'].append(I(dot(off,s))*m*100*sg);B['bob'].append((I(h[:,1])-h[a:b,1].mean())*m*100);B['lean'].append(I(lean));cnt+=1;row.append((b-a)/120)
    print(f[-9:-4],'v %.2f m/s'%v,'stride %.2f s'%np.mean(row) if row else '','length %.2f m'%(v*np.mean(row)) if row else '',cnt)
def F(y,n):
    c=np.fft.rfft(y)/len(y);return [round(float(c[0].real),4)]+[(round(float(2*c[k].real),4),round(float(-2*c[k].imag),4)) for k in range(1,n+1)]
for D_,n in((A,4),(B,2)):
    for k,v in D_.items():
        y=np.mean(v,0);r=np.radians(y) if k not in('sway','bob') else y/100;c=F(r,n);t=np.arange(N)/N*2*np.pi;z=c[0]+sum(a*np.cos((i+1)*t)+b*np.sin((i+1)*t) for i,(a,b) in enumerate(c[1:]))
        print(k,'min %.1f max %.1f sd %.1f'%(y.min(),y.max(),np.std(v,0).mean()),'fit err %.3f'%np.abs(z-r).max(),c);print('   ',' '.join('%.0f'%q for q in y[::4]))
