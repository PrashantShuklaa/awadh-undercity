import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/mela'); from seg import mask
im=cv2.imread('/mnt/user-data/uploads/ef684f49-image.png'); fg=mask(im)
num,lb,st,_=cv2.connectedComponentsWithStats(fg.astype(np.uint8))
C=sorted([i for i in range(1,num) if st[i][4]>3000],key=lambda i:st[i][0])
def cut(i):
    x,y,w,h,a=st[i]; m=(lb[y:y+h,x:x+w]==i); return np.dstack([im[y:y+h,x:x+w],m.astype(np.uint8)*255])
F,S,B,Q=[cut(i) for i in C]
np.save('f.npy',F);np.save('b.npy',B);np.save('sl.npy',S);np.save('sr.npy',S[:,::-1].copy())
print(F.shape,S.shape,B.shape)
src=open('/home/claude/akki/build.py').read()
src=src.replace('/home/claude/game/data/akki.webp','/home/claude/doom/doom.webp').replace('/home/claude/game/data/akki.json','/home/claude/doom/doom_raw.json')
src=src.replace("AW,AH=1536,1280","AW,AH=1712,1280").replace("('r',SR,1280)","('r',SR,1376)")
open('build.py','w').write(src)
