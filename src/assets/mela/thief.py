import cv2,numpy as np,sys,re
sys.path.insert(0,'/home/claude/mela'); from seg import mask
im=cv2.imread('/mnt/user-data/uploads/c1a58470-image.png'); fg=mask(im)
num,lb,st,_=cv2.connectedComponentsWithStats(fg.astype(np.uint8))
C=sorted([i for i in range(1,num) if st[i][4]>3000],key=lambda i:st[i][0])
def cut(i):
    x,y,w,h,a=st[i]; m=(lb[y:y+h,x:x+w]==i); rgba=np.dstack([im[y:y+h,x:x+w],m.astype(np.uint8)*255]); return rgba
F,S,B=[cut(i) for i in C]
np.save('t_f.npy',F);np.save('t_b.npy',B);np.save('t_sl.npy',S);np.save('t_sr.npy',S[:,::-1].copy())
print(F.shape,S.shape,B.shape)
src=open('/home/claude/akki/build.py').read()
src=src.replace("np.load('f.npy')","np.load('t_f.npy')").replace("np.load('b.npy')","np.load('t_b.npy')").replace("np.load('sl.npy')","np.load('t_sl.npy')").replace("np.load('sr.npy')","np.load('t_sr.npy')")
src=src.replace('/home/claude/game/data/akki.webp','/home/claude/game/data/chor.webp').replace('/home/claude/game/data/akki.json','/home/claude/game/data/chor.json').replace("np.save('mesh.npy'","np.save('t_mesh.npy'")
open('tbuild.py','w').write(src)
