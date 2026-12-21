import cv2,numpy as np,json;from cut import *;from build import prep
J=json.load(open('cloth.json'))
def fit(c,m,W,H,pad=4):
    x0,y0,x1,y1=bbox(m);cc=c[y0:y1,x0:x1];mm=(m[y0:y1,x0:x1]*255).astype(np.uint8);h,w=mm.shape;s=min((W-2*pad)/w,(H-2*pad)/h)
    cc=cv2.resize(cc,(max(1,round(w*s)),max(1,round(h*s))),interpolation=cv2.INTER_AREA);mm=cv2.resize(cv2.GaussianBlur(mm,(3,3),0),(cc.shape[1],cc.shape[0]))
    out=np.zeros((H,W,4),np.uint8);oy=(H-cc.shape[0])//2;ox=(W-cc.shape[1])//2;out[oy:oy+cc.shape[0],ox:ox+cc.shape[1]]=np.dstack([cc,mm])
    col=cv2.inpaint(out[...,:3],(out[...,3]<128).astype(np.uint8),3,cv2.INPAINT_TELEA);return np.dstack([col,out[...,3]]),(round(w*s),round(h*s))
A=np.zeros((1152,1024,4),np.uint8);hats=[];gls=[];gms=[];TH=[]
HN=['Gandhi topi','Nehru cap','Lucknowi dupalli','Rajasthani pagdi','Pagdi (neeli)','Himachali topi','Karakul topi','Bucket hat','Cricket cap','Oon ki topi','Newsboy cap','Kisan hat']
im=cv2.imread('hats.png')
for i,c in enumerate(cells(im,4,3)):
    m=mask(c,18);t,sz=fit(c,m,256,256);r,cc=divmod(i,4);A[r*256:(r+1)*256,cc*256:(cc+1)*256]=t;hats.append({'n':HN[i],'a':round(sz[1]/sz[0],3)});TH.append(t)
GN=['Aviator','Gol chashma','Kaala chaukor','Sports neela','Cat-eye gulabi','Filmy hero','Transparent','Rimless']
im=cv2.imread('gl.png')
for i,c in enumerate(cells(im,4,2)):
    m=mask(c,14);t,sz=fit(c,m,256,128,2);r,cc=divmod(i,4);A[768+r*128:768+(r+1)*128,cc*256:(cc+1)*256]=t;gls.append({'n':GN[i],'a':round(sz[1]/sz[0],3)});TH.append(t)
MN=['Laal check','Hara check','Peela-narangi','Neela check','Kaala-laal','Gulabi check','Bhagwa','Assam gamosa']
im=cv2.imread('gm.png')
for i,c in enumerate(cells(im,4,2,10)):
    m=mask(c,14);x0,y0,x1,y1=bbox(m);cc=c[y0+6:y1-40,x0+6:x1-6];t=cv2.resize(cc,(128,128),interpolation=cv2.INTER_AREA);A[1024:1152,i*128:(i+1)*128]=np.dstack([t,np.full((128,128),255,np.uint8)]);gms.append({'n':MN[i]});TH.append(np.dstack([t,np.full((128,128),255,np.uint8)]))
cv2.imwrite('/home/claude/game/data/avacc.webp',A,[cv2.IMWRITE_WEBP_QUALITY,88])
# thumbnails: tops, pants (front views from the cloth atlas), hats, glasses, gamchha
C=cv2.imread('/home/claude/game/data/avcloth.webp',cv2.IMREAD_UNCHANGED);AW,AH,TW,TH_,PW,PH,oy=J['A']
def thumb(t):
    a=t[...,3:].astype(float)/255;bg=np.full(t.shape[:2]+(3,),246.);img=(t[...,:3]*a+bg*(1-a)).astype(np.uint8);h,w=img.shape[:2];s=56/max(h,w);img=cv2.resize(img,(max(1,round(w*s)),max(1,round(h*s))),interpolation=cv2.INTER_AREA)
    out=np.full((64,64,3),246,np.uint8);y=(64-img.shape[0])//2;x=(64-img.shape[1])//2;out[y:y+img.shape[0],x:x+img.shape[1]]=img;return out
T=[]
for j in range(15):r,cc=divmod(2*j,6);T.append(thumb(C[r*TH_:(r+1)*TH_,cc*TW:(cc+1)*TW]))
for j in range(12):r,cc=divmod(2*j,8);T.append(thumb(C[oy+r*PH:oy+(r+1)*PH,cc*PW:(cc+1)*PW]))
for t in TH:T.append(thumb(t))
S=np.full((5*64,11*64,3),246,np.uint8)
for k,t in enumerate(T):r,cc=divmod(k,11);S[r*64:(r+1)*64,cc*64:(cc+1)*64]=t
cv2.imwrite('/home/claude/game/data/avthumb.webp',S,[cv2.IMWRITE_WEBP_QUALITY,85])
J['hat']=hats;J['gl']=gls;J['gm']=gms;json.dump(J,open('/home/claude/game/data/avcat.json','w'),separators=(',',':'))
import os;print([os.path.getsize('/home/claude/game/data/'+f) for f in ['avacc.webp','avthumb.webp','avcat.json','avcloth.webp']],len(T))
cv2.imwrite('/tmp/acc_prev.jpg',np.vstack([cv2.resize(np.where(A[...,3:]>0,A[...,:3],180),(512,576)),cv2.resize(S,(512,232))]))
