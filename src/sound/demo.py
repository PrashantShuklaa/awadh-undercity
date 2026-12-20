# ride demo like the game mixes it: idle -> full throttle up -> hold -> throttle shut down -> idle
import numpy as np,json,base64,sys,subprocess
FS=24000
ERV={'ng':[1600,12500],'sb':[1500,12000],'raja':[1300,7800],'toofan':[1500,9400],'nawab':[950,5400],'bijli':[1400,10800]}
def unlaw(b):
    u=np.frombuffer(base64.b64decode(b),np.uint8).astype(float); y=(u-128)/127; return np.sign(y)*(256**np.abs(y)-1)/255
def load(f):
    d=json.load(open(f)); L=[]
    for n,v in d['s'].items():
        import re; m=re.match(r'^(i|on|off)(\d+)$',n); L.append(dict(t=m[1],r=int(m[2]),b=unlaw(v['d']),p=0.))
    return sorted(L,key=lambda e:e['r'])
def render(L,k,secs=11.0):
    lo,hi=ERV[k]; dt=.01; N=int(secs/dt); out=np.zeros(int(secs*FS)+FS)
    ON=[e for e in L if e['t']!='off']; OFF=[e for e in L if e['t']!='on']; pos=0
    for s in range(N):
        t=s*dt
        if t<1.6: R,l=lo,0.
        elif t<5.6: R,l=lo+(hi*.95-lo)*((t-1.6)/4)**.8,1.
        elif t<6.6: R,l=hi*.95,1.
        elif t<9.4: R,l=hi*.95-(hi*.95-lo)*((t-6.6)/2.8)**.7,0.
        else: R,l=lo,0.
        for e in L: e['w']=0.
        for B,m in((ON,np.sqrt(l)),(OFF,np.sqrt(1-l))):
            if not B: continue
            i=0
            while i<len(B)-2 and R>B[i+1]['r']: i+=1
            if len(B)==1: B[0]['w']+=m; continue
            a,b=B[i],B[i+1]; tt=np.clip(np.log(R/a['r'])/np.log(b['r']/a['r']),0,1); a['w']+=np.cos(tt*1.5708)*m; b['w']+=np.sin(tt*1.5708)*m
        n=int(dt*FS); seg=np.zeros(n)
        for e in L:
            if e['w']<1e-3: e['p']=(e['p']+n*np.clip(R/e['r'],.4,2.4))%len(e['b']); continue
            rt=np.clip(R/e['r'],.4,2.4); idx=(e['p']+np.arange(n)*rt)%len(e['b']); i0=idx.astype(int); fr=idx-i0; bb=e['b']
            seg+=e['w']*(bb[i0]*(1-fr)+bb[(i0+1)%len(bb)]*fr); e['p']=(e['p']+n*rt)%len(bb)
        out[pos:pos+n]+=seg; pos+=n
    out=out[:pos]; out/=max(1e-9,np.abs(out).max()); return out*.9
if __name__=='__main__':
    k,f,o=sys.argv[1:4]; y=render(load(f),k)
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(FS),'-ac','1','-i','-','-b:a','96k',o],input=y.astype(np.float32).tobytes())
