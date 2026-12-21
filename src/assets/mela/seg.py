import cv2,numpy as np,sys
def mask(img,thr=232):
    b=img.astype(int); wh=(b.min(2)>thr)&((b.max(2)-b.min(2))<22)
    h,w=wh.shape; ff=np.zeros((h+2,w+2),np.uint8); m=wh.astype(np.uint8)*255
    bg=np.zeros((h,w),bool)
    # flood from border through white
    lab,n=cv2.connectedComponents(m)[0],None
    num,lb=cv2.connectedComponents(m)
    border=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))
    for k in border:
        if k==0: continue
        bg|=lb==k
    fg=~bg
    fg=cv2.morphologyEx(fg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
    return fg
if __name__=='__main__':
    im=cv2.imread(sys.argv[1]); fg=mask(im)
    num,lb,st,_=cv2.connectedComponentsWithStats(fg.astype(np.uint8))
    for i in range(1,num):
        x,y,w,h,a=st[i]
        if a>3000: print(i,x,y,w,h,a)
