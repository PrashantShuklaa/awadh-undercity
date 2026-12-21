import cv2,numpy as np,json,sys
sys.path.insert(0,'/home/claude/mela'); from seg import mask
from scipy.ndimage import distance_transform_edt as edt
U='/mnt/user-data/uploads/'
IM={}
def load(k):
    if k not in IM: im=cv2.imread(U+k+'-image.png'); IM[k]=(im,mask(im))
    return IM[k]
def comp(k,x0,y0):
    im,fg=load(k); num,lb,st,_=cv2.connectedComponentsWithStats(fg.astype(np.uint8))
    for i in range(1,num):
        x,y,w,h,a=st[i]
        if abs(x-x0)<4 and abs(y-y0)<4: m=lb[y:y+h,x:x+w]==i; return im[y:y+h,x:x+w],m
    raise Exception((k,x0,y0))
def rect(k,x,y,w,h):
    im,fg=load(k); return im[y:y+h,x:x+w],fg[y:y+h,x:x+w]
L=[('st0',comp('0db1493d',20,19),560),('st1',comp('0db1493d',753,24),560),('st2',comp('0db1493d',13,507),560),('st3',comp('0db1493d',766,523),560),
   ('ct0',comp('9b721b0f',82,16),420),('ct1',comp('9b721b0f',14,529),300),('ct2',comp('dbf34c37',1064,18),320),('ct3',comp('dbf34c37',18,21),330),('ct4',comp('dbf34c37',557,18),300),
   ('gate',comp('1721fb73',0,2),720),('crtop',comp('c1909027',547,562),320),('crband',rect('c1909027',40,487,720,24),720),
   ('horse',rect('c1909027',205,290,205,205),190),('eleph',rect('c1909027',448,330,205,165),190),('horse2',rect('c1909027',28,295,88,180),80),
   ('cabin',comp('ad7c3ab7',69,789),150),('peacock',rect('2608581a',848,150,72,150),90)]
AW=2048; x=y=rowh=0; out={}; A=np.zeros((2048,AW,4),np.uint8)
for name,(im,m),tw in L:
    h0,w0=m.shape; s=tw/w0; w=int(w0*s); h=int(h0*s)
    img=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); mm=cv2.resize(m.astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)
    if name=='crband': mm[:]=255
    # bleed colour into the empty part so edges have no white halo
    hard=mm>127
    if hard.any() and (~hard).any():
        _,ind=edt(~hard,return_indices=True); img=img[ind[0],ind[1]]
    if x+w+2>AW: x=0; y+=rowh+2; rowh=0
    A[y:y+h,x:x+w,:3]=img; A[y:y+h,x:x+w,3]=mm
    out[name]=[x/AW,y/2048,w/AW,h/2048,w0/h0]; x+=w+2; rowh=max(rowh,h)
H=y+rowh; H2=1<<int(np.ceil(np.log2(H))); A=A[:H2]
for k in out: out[k][1]*=2048/H2; out[k][3]*=2048/H2
cv2.imwrite('/home/claude/game/data/mela.webp',A,[cv2.IMWRITE_WEBP_QUALITY,86]); json.dump({k:[round(v,5) for v in r] for k,r in out.items()},open('/home/claude/game/data/mela.json','w'))
print(A.shape, out)
