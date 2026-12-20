import numpy as np,subprocess,json,base64,scipy.signal as S,shutil,os
FS=24000; R='/home/claude/sfx/bike/raw/px_%d.mp3'
def L(i): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R%i,'-ac','1','-ar',str(FS),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
hp=lambda x,f:S.sosfilt(S.butter(2,f,'hp',fs=FS,output='sos'),x)
def fade(y,a=.01,b=.25):
    y=y.copy();n=int(a*FS);m=int(b*FS);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);return y
def lev(y,db): return y*10**(db/20)/np.sqrt((y**2).mean()+1e-12)
def loop(x,sec,xf=.25):
    n=int(sec*FS);F=int(xf*FS);best=None
    for a in range(0,len(x)-n-F-int(.3*FS),241):
        for e in range(a+n-int(.15*FS),min(a+n+int(.15*FS),len(x)-F),73):
            c=np.corrcoef(x[a:a+F:3],x[e:e+F:3])[0,1]
            if best is None or c>best[0]:best=(c,a,e)
    c,a,e=best;y=x[a:e].copy();t=np.linspace(0,np.pi/2,F);A,B=np.sin(t),np.cos(t);g=1/np.sqrt(A*A+B*B+2*max(0,c)*A*B);y[:F]=(x[a:a+F]*A+x[e:e+F]*B)*g;print('loop fit %.2f %.2fs'%(c,len(y)/FS));return y
def pk(y,p=.9): return y*p/np.abs(y).max()
O={}
x=hp(L(188961),40); O['estart']=(pk(fade(x,.005,.35)),None)
O['e_bike']=(pk(loop(hp(L(68859),60)[int(11.4*FS):int(17.6*FS)],2.2),.8),[0,-1])
def pass_(i,a,b): x=hp(L(i),50)[int(a*FS):int(b*FS)]; return pk(fade(x,.15,.6),.9)
O['bpass0']=(pass_(94393,3.2,7.6),None); O['bpass1']=(pass_(84486,2.3,6.3),None); O['bpass2']=(pass_(32773,8.6,12.8),None)
for k,(y,l) in O.items():
    e=np.abs(y); print(k,'%.2fs'%(len(y)/FS),'peak at %.2fs'%(np.argmax(np.convolve(e,np.ones(2400),'same'))/FS))
def ulaw(x): x=np.clip(x,-1,1); y=np.sign(x)*np.log1p(255*np.abs(x))/np.log(256); return ((y*127)+128).round().astype(np.uint8)
A='/home/claude/game/data/awaaz.json'
if not os.path.exists('/home/claude/sfx/extra/awaaz_before.json'): shutil.copy(A,'/home/claude/sfx/extra/awaaz_before.json')
d=json.load(open('/home/claude/sfx/extra/awaaz_before.json'))
for k,(y,l) in O.items():
    d['s'][k]=dict(d=base64.b64encode(ulaw(y).tobytes()).decode(),**({'l':[0,round(len(y)/FS,5)]} if l else {}))
json.dump(d,open(A,'w'),separators=(',',':')); print('awaaz.json',os.path.getsize(A)//1024,'KB')
