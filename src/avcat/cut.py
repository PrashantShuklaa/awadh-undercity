import cv2,numpy as np
def cells(im,nc,nr,ins=6):
    H,W=im.shape[:2];out=[]
    for r in range(nr):
        for c in range(nc):
            y0,y1=round(r*H/nr)+ins,round((r+1)*H/nr)-ins;x0,x1=round(c*W/nc)+ins,round((c+1)*W/nc)-ins
            out.append(im[y0:y1,x0:x1].copy())
    return out
def mask(c,th=24):
    b=cv2.GaussianBlur(c,(3,3),0).astype(np.int16)
    d=(255-b).max(2)
    m=(d>th).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>800: keep[lb==i]=1
    # fill holes
    h,w=keep.shape;ff=np.zeros((h+2,w+2),np.uint8);ff[1:-1,1:-1]=keep;f2=np.zeros((h+4,w+4),np.uint8);cv2.floodFill(ff,f2,(0,0),2);holes=(ff[1:-1,1:-1]==0)
    keep[holes]=1
    return keep
def split2(c,m):
    cs=m.sum(0);w=len(cs);mid=w//2
    z=np.where(cs[w//4:3*w//4]==0)[0]+w//4
    s=z[np.argmin(abs(z-mid))] if len(z) else mid
    return (c[:,:s],m[:,:s]),(c[:,s:],m[:,s:])
def bbox(m):
    ys,xs=np.where(m>0);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
