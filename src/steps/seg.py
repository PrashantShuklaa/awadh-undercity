import cv2,numpy as np,sys
from scipy import ndimage as nd
def seg(path,thr=38):
    I=cv2.imread(path,cv2.IMREAD_COLOR); H,W=I.shape[:2]
    bg=np.median(np.r_[I[:20].reshape(-1,3),I[-20:].reshape(-1,3),I[:, :15].reshape(-1,3),I[:,-15:].reshape(-1,3)],0)
    d=np.abs(I.astype(int)-bg).sum(2); m=nd.binary_opening(d>thr,iterations=1)
    lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1)); order=np.argsort(-sz)
    big=[1+k for k in order[:4]]; cx=[nd.center_of_mass(lab==k)[1] for k in big]
    big=[b for _,b in sorted(zip(cx,big))]
    parts=[lab==b for b in big]
    # attach smaller blobs (>150 px) to the nearest big one
    dist=[nd.distance_transform_edt(~p) for p in parts]
    for k in order[4:]:
        if sz[k]<150: break
        blob=lab==1+k; j=int(np.argmin([dd[blob].min() for dd in dist]))
        if dist[j][blob].min()<40: parts[j]|=blob
    out=[]
    for p in parts:
        p=nd.binary_fill_holes(p); ys=np.where(p.any(1))[0]; xs=np.where(p.any(0))[0]
        y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1
        out.append(np.dstack([I[y0:y1,x0:x1],(p[y0:y1,x0:x1]*255).astype(np.uint8)]))
    return out
if __name__=='__main__':
    V=seg(sys.argv[1]); print([v.shape for v in V])
