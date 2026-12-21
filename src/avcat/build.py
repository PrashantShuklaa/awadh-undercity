import cv2,numpy as np,json;from cut import *
from tops import runs
def prep(c,m,W,H):
    x0,y0,x1,y1=bbox(m);cc=c[y0:y1,x0:x1];mm=m[y0:y1,x0:x1]
    a=cv2.GaussianBlur((mm*255).astype(np.uint8),(3,3),0)
    rgba=np.dstack([cc,a]);rgba=cv2.resize(rgba,(W,H),interpolation=cv2.INTER_AREA)
    # bleed colour into the transparent edge so filtering does not pull in white
    col=rgba[...,:3].copy();al=rgba[...,3]
    inv=(al<128).astype(np.uint8)
    col=cv2.inpaint(col,inv,3,cv2.INPAINT_TELEA)
    return np.dstack([col,al]),mm
def centers(mm,lo,hi,fb):
    h,w=mm.shape;L=[];R=[];cx=w/2
    for y in range(int(lo*h),int(hi*h)):
        rs=runs(mm[y])
        if len(rs)>=2:
            a,b=rs[0];c,d=rs[-1]
            if b<cx and (b-a)<.35*w:L.append((a+b)/2/w)
            if c>cx and (d-c)<.35*w:R.append((c+d)/2/w)
    l=float(np.median(L)) if len(L)>5 else fb[0];r=float(np.median(R)) if len(R)>5 else fb[1]
    return l,r,len(L),len(R)
out={'top':[],'pant':[]}
TOPS=['Chikankari kurta-shirt','Block print shirt','Check flannel','Haathi print shirt','Asmani formal','Dhaari wali shirt','Khadi kurta','Denim shirt','Filmy silk shirt','Pathani','Kaali t-shirt','Peeli t-shirt','Nehru jacket','Leather jacket','Kadhai wali denim jacket']
SLV=[0,0,0,1,0,0,1,0,0,0,1,1,2,0,0]
PANTS=['Kaala lower','Grey lower','Navy dhaari lower','Cargo jogger','Maroon lower','Pyjama','Block print','Camo cargo','Cartoon safar','Cartoon music','Jeans','Chinos']
TW,TH=192,256;PW,PH=160,320
im=cv2.imread('tops.png');C=cells(im,5,3);tiles=[]
for i,c in enumerate(C):
    m=mask(c);vs=split2(c,m);rec={'n':TOPS[i],'s':SLV[i],'v':[]}
    for k,(cc,mm) in enumerate(vs):
        t,mb=prep(cc,mm,TW,TH);l,r,nl,nr=centers(mb,.45,.85,(.09,.91));l=l if .05<l<.16 else .09;r=r if .84<r<.95 else .91;rec['v'].append([round(l,3),round(r,3)]);tiles.append(t)
    out['top'].append(rec);print('top',i,rec['v'])
im=cv2.imread('pants.png');C=cells(im,4,3);ptiles=[]
for i,c in enumerate(C):
    m=mask(c);vs=split2(c,m);rec={'n':PANTS[i],'v':[]}
    for k,(cc,mm) in enumerate(vs):
        t,mb=prep(cc,mm,PW,PH);l,r,nl,nr=centers(mb,.55,.95,(.25,.75));l=l if .15<l<.32 else .25;r=r if .68<r<.85 else .75;rec['v'].append([round(l,3),round(r,3)]);ptiles.append(t)
    out['pant'].append(rec);print('pant',i,rec['v'])
# atlas: tops 6 cols x 5 rows of 192x256, pants 8 cols x 3 rows of 160x320 below
AW=1280;A=np.zeros((5*TH+3*PH,AW,4),np.uint8)
for j,t in enumerate(tiles):
    r,cc=divmod(j,6);A[r*TH:(r+1)*TH,cc*TW:(cc+1)*TW]=t
oy=5*TH
for j,t in enumerate(ptiles):
    r,cc=divmod(j,8);A[oy+r*PH:oy+(r+1)*PH,cc*PW:(cc+1)*PW]=t
AH=A.shape[0];out['A']=[AW,AH,TW,TH,PW,PH,oy]
cv2.imwrite('/home/claude/game/data/avcloth.webp',A,[cv2.IMWRITE_WEBP_QUALITY,88])
json.dump(out,open('cloth.json','w'))
cv2.imwrite('/tmp/atlas_prev.jpg',cv2.resize(np.where(A[...,3:]>0,A[...,:3],200),(640,int(640*AH/AW))))
import os;print(os.path.getsize('/home/claude/game/data/avcloth.webp'))
