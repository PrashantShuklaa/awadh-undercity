import cv2,numpy as np,json,base64
from scipy.ndimage import distance_transform_edt as edt, grey_dilation, gaussian_filter
F=np.load('t_f.npy'); B=np.load('t_b.npy'); SL=np.load('t_sl.npy'); SR=np.load('t_sr.npy')
import cv2
mf=F[...,3]>0; mb=B[...,3]>0; ER=lambda m:cv2.erode(m.astype(np.uint8),np.ones((5,5),np.uint8))>0; Hf,Wf=mf.shape
HT=1.74; px=HT/Hf  # metres per pixel
# body half-depth at each height, from the two side views (median of both)
def depth(S,H):
    m=S[...,3]>0; w=m.sum(1).astype(float); return np.interp(np.linspace(0,len(w)-1,H),np.arange(len(w)),w)
hd=gaussian_filter(np.minimum(depth(SL,Hf),depth(SR,Hf))*.5,6)
d=edt(mf); R=grey_dilation(d,size=(9,61)); R=np.maximum(R,1)
z=np.sqrt(np.clip(R*R-(R-np.minimum(d,R))**2,0,None))
z=z*np.minimum(1,hd[:,None]/R)
z=gaussian_filter(z,2)*mf
ST=7
ys=np.arange(0,Hf,ST); xs=np.arange(0,Wf,ST)
gy,gx=np.meshgrid(ys,xs,indexing='ij')
inside=mf[gy,gx]
idx=-np.ones(gy.shape,int); n=inside.sum(); idx[inside]=np.arange(n)
P=[];UV=[];I=[]
X=(gx[inside]-Wf/2)*px; Y=(Hf-gy[inside])*px; Z=z[gy[inside],gx[inside]]*px
# atlas: front at left, back (mirrored) at right
Hb,Wb=mb.shape; AW,AH=1712,1280; sc=min(512/max(Wf,Wb),AH/max(Hf,Hb))
fA=cv2.resize(F[...,:3],(int(Wf*sc),int(Hf*sc)),interpolation=cv2.INTER_AREA); bA=cv2.resize(B[...,:3],(int(Wf*sc),int(Hf*sc)),interpolation=cv2.INTER_AREA)
# back picture: stretch to the front's box and mirror (we look at it from behind)
bA=cv2.flip(bA,1)
# fill the background around the figure with the nearest figure colour so edges do not show grey
def bleed(img,m):
    m=cv2.resize(m.astype(np.uint8),(img.shape[1],img.shape[0]),interpolation=cv2.INTER_NEAREST)>0
    _,ind=edt(~m,return_indices=True); return img[ind[0],ind[1]]
fA=bleed(fA,ER(mf)); bA=bleed(bA,ER(cv2.flip(cv2.resize(mb.astype(np.uint8),(Wf,Hf)),1)))
A=np.full((AH,AW,3),40,np.uint8); A[:fA.shape[0],:fA.shape[1]]=fA; A[:bA.shape[0],512:512+bA.shape[1]]=bA
SX={}
for k,S,x0 in(('l',SL,1024),('r',SR,1376)):
    m=S[...,3]>0; img=cv2.resize(S[...,:3],(int(S.shape[1]*Hf/S.shape[0]*sc),int(Hf*sc)),interpolation=cv2.INTER_AREA); mm=cv2.resize(m.astype(np.uint8),(img.shape[1],img.shape[0]),interpolation=cv2.INTER_NEAREST)>0
    img=bleed(img,ER(mm)); A[:img.shape[0],x0:x0+img.shape[1]]=img
    rows=np.zeros((Hf,2)); mr=cv2.resize(m.astype(np.uint8),(int(S.shape[1]*Hf/S.shape[0]),Hf),interpolation=cv2.INTER_NEAREST)>0
    for yy in range(Hf):
        c=np.where(mr[yy])[0]; rows[yy]=(c[0],c[-1]+1) if len(c) else (np.nan,np.nan)
    ok=~np.isnan(rows[:,0]); 
    for q in range(2): rows[:,q]=np.interp(np.arange(Hf),np.where(ok)[0],rows[ok,q])
    SX[k]=(rows*sc+x0)/AW
cv2.imwrite('/home/claude/game/data/chor.webp',A,[cv2.IMWRITE_WEBP_QUALITY,84])
u=gx[inside]*sc/AW; v=gy[inside]*sc/AH
tri=[]
for j in range(len(ys)-1):
    for i in range(len(xs)-1):
        a,b,c,e=idx[j,i],idx[j,i+1],idx[j+1,i],idx[j+1,i+1]
        if a>=0 and b>=0 and c>=0 and e>=0: tri+= [(a,c,b),(b,c,e)]
        elif a>=0 and b>=0 and c>=0: tri.append((a,c,b))
        elif b>=0 and c>=0 and e>=0: tri.append((b,c,e))
        elif a>=0 and c>=0 and e>=0: tri.append((a,c,e))
        elif a>=0 and b>=0 and e>=0: tri.append((a,e,b))
tri=np.array(tri)
# front, back (z mirrored, other half of the atlas), side walls along the outline
Pf=np.c_[X,Y,Z]; Pb=np.c_[X,Y,-Z]
Uf=np.c_[u,v]; Ub=np.c_[.5+(1-gx[inside]/Wf)*Wf*sc/AW - 0*u, v]
Ub[:,0]=512/AW+(Wf-gx[inside])*sc/AW
pos=np.r_[Pf,Pb]; uv=np.r_[Uf,Ub]
# side picture coordinates: z across the side silhouette of that row; the left view sees the face to its right
zr=np.zeros(Hf); 
for yy,zz in zip(gy[inside],Z): zr[yy]=max(zr[yy],zz)
zr=np.maximum.accumulate(np.maximum(zr,1e-3))*0+np.maximum(zr,1e-3)
def suv(P,gyv):
    zm=np.maximum(zr[gyv],1e-3); t=np.clip((P[:,2]+zm)/(2*zm),0,1); out=np.zeros((len(P),2))
    L=P[:,0]<0; a,b=SX['l'][gyv,0],SX['l'][gyv,1]; out[L,0]=(a+t*(b-a))[L]
    a,b=SX['r'][gyv,0],SX['r'][gyv,1]; out[~L,0]=(b-t*(b-a))[~L]
    out[:,1]=gyv*sc/AH; return out
g2=np.r_[gy[inside],gy[inside]]; suvv=suv(pos,g2)
T=np.r_[tri,tri[:,::-1]+n]
# outline edges: used by exactly one triangle
from collections import Counter
E=Counter()
for t in tri:
    for k in range(3):
        a,b=t[k],t[(k+1)%3]; E[(min(a,b),max(a,b))]+=1
side=[]
for t in tri:
    for k in range(3):
        a,b=t[k],t[(k+1)%3]
        if E[(min(a,b),max(a,b))]==1: side+=[(a,b+n,b),(a,a+n,b+n)]
T=np.r_[T,np.array(side)]
print('verts',len(pos),'tris',len(T),'height',pos[:,1].max(),'depth',pos[:,2].max()*2)
b64=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode()
# how much the side picture shows: from the surface normal
Nn=np.zeros_like(pos)
for t in T:
    a,b,c=pos[t]; nn=np.cross(b-a,c-a); Nn[t]+=nn
Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9
w=np.clip((np.abs(Nn[:,0])-.68)/.25,0,1); w=w*w*(3-2*w)
json.dump(dict(p=b64(pos,'<f4'),uv=b64(uv,'<f4'),s=b64(np.c_[suvv,w],'<f4'),i=b64(T,'<u2'),n=len(pos)),open('/home/claude/game/data/chor.json','w'))
np.save('t_mesh.npy',dict(pos=pos,uv=uv,T=T),allow_pickle=True)
