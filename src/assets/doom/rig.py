import numpy as np,json,base64
M=np.load('mesh.npy',allow_pickle=True).item(); P=M['pos'].copy(); T=M['T']
F=np.load('f.npy'); H,W=F.shape[:2]; px=1.74/H
xp=P[:,0]/px-10; yp=(1.74-P[:,1])/px; zp=P[:,2]/px
Ly=[0,92,150,200,385,470,760,950,1002]; Gy=[182,153,142,128,90,74,38,8,0]
Y=np.interp(yp,Ly,Gy)
sx=np.interp(Y,[60,90],[.20,.26]); X=xp*sx; Z=zp*.26
G=np.c_[X,Y,Z]
J={0:(0,82,0),1:(0,94,0),2:(0,144,4),3:(42,130,0),4:(43,96,0),5:(-42,130,0),6:(-43,96,0),7:(13,74,0),8:(13,38,1),9:(13,7,0),10:(-13,74,0),11:(-13,38,1),12:(-13,7,0)}
S={0:((0,70,0),(0,94,0)),1:((0,94,0),(0,138,0)),2:((0,146,0),(0,182,0)),3:((36,128,0),(43,96,0)),4:((43,96,0),(44,52,0)),7:((13,74,0),(13,38,1)),8:((13,38,1),(13,7,0)),9:((13,6,0),(13,1,10))}
for a,b in((5,3),(6,4),(10,7),(11,8),(12,9)):
    p,q=S[b]; S[a]=((-p[0],)+p[1:],(-q[0],)+q[1:])
def dseg(G,a,b):
    a,b=np.array(a,float),np.array(b,float); t=np.clip(((G-a)@(b-a))/((b-a)@(b-a)),0,1); return np.linalg.norm(G-a-t[:,None]*(b-a),axis=1)
K=sorted(S); D=np.stack([dseg(G,*S[k]) for k in K],1)
D[:,K.index(1)]=np.minimum(D[:,K.index(1)],dseg(G,(-33,124,0),(33,124,0)))
D[:,K.index(0)]=np.minimum(D[:,K.index(0)],dseg(G,(-30,80,0),(30,80,0)))
# arm only inside its own column; cloak beyond hands and below hips belongs to the body
import cv2
Fi=F[...,:3].astype(np.int16); gr=Fi[...,1]-np.maximum(Fi[...,0],Fi[...,2]); am=((gr<12)&(F[...,3]>0)).astype(np.float32)
am=cv2.GaussianBlur(am,(0,0),5); gxi=np.clip((P[:,0]/px+W/2).round().astype(int),0,W-1); gyi=np.clip(yp.round().astype(int),0,H-1); AM=am[gyi,gxi]
for k in(3,4,5,6):
    c=K.index(k); sd=1 if k in(3,4) else -1
    D[:,c]+=np.clip(np.abs(X-sd*44)-6,0,None)*6+np.clip(np.abs(Z)-9,0,None)*4
    gxa=P[:,0]/px+W/2; box={3:(335,395,205,360),4:(348,428,345,545),5:(35,100,205,360),6:(6,82,345,545)}[k]
    ok=(gxa>=box[0])&(gxa<=box[1])&(yp>=box[2])&(yp<=box[3]); D[~ok,c]=1e3
for k in(7,8,10,11):
    c=K.index(k); D[:,c]*=1.25
Wt=np.exp(-(D/9.)**2)+1e-9
o=np.argsort(-Wt,1)[:,:2]; w=np.take_along_axis(Wt,o,1); w=w/w.sum(1,keepdims=True)
B=np.array(K)[o]
print('bone use',np.bincount(B[:,0],minlength=13))
b64=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode()
raw=json.load(open('doom_raw.json'))
json.dump(dict(p=b64(G,'<f4'),uv=raw['uv'],s=raw['s'],i=raw['i'],b=b64(B,'u1'),w=b64(w[:,0],'<f4'),n=len(G)),open('/home/claude/game/data/doom.json','w'))
print(G.min(0),G.max(0),'armw',[(w[B==k]).round(2).min() if (B==k).any() else 0 for k in (3,4)])
