import cv2,numpy as np;from cut import *
TW,TH,SW=160,200,40   # torso cell and sleeve strip size
def runs(row):
    r=[];s=None
    for i,v in enumerate(list(row)+[0]):
        if v and s is None:s=i
        if not v and s is not None:r.append((s,i));s=None
    return r
def torso(m):
    x0,y0,x1,y1=bbox(m);cx=(x0+x1)/2;H=y1-y0
    L=[];R=[]
    for y in range(int(y0+.72*H),int(y0+.94*H)):
        for a,b in runs(m[y]):
            if a<=cx<=b:L.append(a);R.append(b)
    if not L: return x0,x1,y0,y1
    return int(np.median(L)),int(np.median(R)),y0,y1
def strip(c,m,P0,P1,width,n=TH,w=SW):
    # sample along P0->P1 (shoulder->cuff), across +-width/2, across axis oriented toward +image x
    d=np.array(P1,float)-P0;L=np.linalg.norm(d);d/=L;a=np.array([-d[1],d[0]])
    if a[0]<0:a=-a
    t=np.linspace(0,1,n)[:,None];s=np.linspace(-.5,.5,w)[None,:]
    X=(P0[0]+d[0]*L*t+a[0]*width*s).astype(np.float32);Y=(P0[1]+d[1]*L*t+a[1]*width*s).astype(np.float32)
    img=cv2.remap(c,X,Y,cv2.INTER_LINEAR,borderValue=(255,255,255));mm=cv2.remap(m*255,X,Y,cv2.INTER_LINEAR)
    return img,mm
def view(c,m,dbg=None):
    tl,tr,y0,y1=torso(m);H=y1-y0
    T=cv2.resize(c[y0:y1,tl:tr],(TW,TH),interpolation=cv2.INTER_AREA);Tm=cv2.resize((m[y0:y1,tl:tr]*255),(TW,TH))
    sl=[]
    for side in (0,1):
        sm=m.copy();
        if side==0: sm[:,tl+2:]=0
        else: sm[:,:tr-2]=0
        ys,xs=np.where(sm>0)
        if len(xs)<150: sl.append(None);continue
        P=np.c_[xs,ys].astype(float);mu=P.mean(0);U,S,Vt=np.linalg.svd(P-mu,full_matrices=False);d=Vt[0]
        pr=(P-mu)@d;e0=mu+d*pr.min();e1=mu+d*pr.max()
        if e0[1]>e1[1]:e0,e1=e1,e0          # shoulder is the upper end
        width=np.percentile(np.abs((P-mu)@np.array([-d[1],d[0]])),97)*2+4
        ln=np.linalg.norm(e1-e0)
        img,mm=strip(c,m,e0,e1,width)
        sl.append((img,mm,ln/H))
        if dbg is not None: cv2.line(dbg,tuple(map(int,e0)),tuple(map(int,e1)),(0,0,255),2)
    if dbg is not None: cv2.rectangle(dbg,(tl,y0),(tr,y1),(0,200,0),2)
    return (T,Tm),sl
