# real recordings -> engine loops (i/on/off at rpm labels) in the game's eng_<bike>.json format
import numpy as np,scipy.signal as S,subprocess,json,base64,os,sys
FS=24000; R='/home/claude/sfx/bike/raw/px_%d.mp3'; D='/home/claude/game/data/'
def L(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(FS),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(b,np.float32).astype(float)
sos=lambda t,f,o=2:S.butter(o,f,t,fs=FS,output='sos')
hp=lambda x,f,o=2:S.sosfilt(sos('hp',f,o),x); lp=lambda x,f,o=2:S.sosfilt(sos('lp',f,o),x)
BK={ # recordings picked by Ricky, cylinders (firing pulses per 2 turns), rpm labels like the old sets
 'raja':  dict(src=[60980,32385],cyl=1,idle=1300,on=[2200,3300,4700,6200,7800],off=[2200,3600,5400,7600]),
 'toofan':dict(src=[27892,409407,33341,429799],cyl=1,idle=1500,on=[2600,3900,5500,7300,9400],off=[2600,4300,6500,9200]),
 'nawab': dict(src=[32391,409408,137243],cyl=1,idle=950,on=[1500,2200,3100,4200,5400],off=[1500,2500,3800,5300]),
 'bijli': dict(src=[187906],cyl=1,idle=1400,on=[2600,4200,6200,8500,10800],off=[2600,4800,7500,10600]),
 'ng':    dict(src=[559425],cyl=2,idle=1600,on=[3000,5000,7500,10000,12500],off=[3000,5500,8500,12000]),
 'sb':    dict(src=[31529,81722,559409,567209],cyl=4,idle=1500,on=[3000,5000,7500,9800,12000],off=[3000,5500,8500,11500]),
}
def track(x,fmin,fmax,win=.4,hop=.1):
    e=lp(np.abs(hp(x,40,2)),min(900,fmax*2.5),2); ds=4; e=e[::ds]; fs=FS/ds; W=int(win*fs); H=int(hop*fs); out=[]
    rms=np.sqrt(np.convolve(x**2,np.ones(int(win*FS))/int(win*FS),'same'))[::int(hop*FS)]
    for k,a in enumerate(range(0,len(e)-W,H)):
        s=e[a:a+W]-e[a:a+W].mean(); c=np.correlate(s,s,'full')[W-1:]; c/=c[0]+1e-12
        lo=int(fs/fmax); hi=min(W-2,int(fs/fmin)); 
        if hi<=lo+2: out.append((a/fs,0,0,0)); continue
        i=lo+int(np.argmax(c[lo:hi])); 
        # prefer the shortest lag that is nearly as strong (avoid octave down)
        for m in (2,3):
            j=int(round(i/m)); 
            if j>=lo and c[max(lo,j-2):j+3].max()>.85*c[i]: i=max(lo,j-2)+int(np.argmax(c[max(lo,j-2):j+3]))
        p=i
        if 1<=p<len(c)-1: y0,y1,y2=c[p-1],c[p],c[p+1]; p=p+.5*(y0-y2)/(y0-2*y1+y2+1e-12)
        out.append((a/fs+win/2,fs/p,c[i],rms[min(k*int(hop*fs*ds/FS*FS/ds/ (FS/ds) *fs) if False else min(len(rms)-1,int((a/fs+win/2)/hop)),0)] if False else rms[min(len(rms)-1,int((a/fs+win/2)/hop))]))
    return np.array(out)
def runs(T,need=.6,tol=.035,cmin=.35,rmin=0):
    # steady stretches: pitch within tol, clear periodicity, loud enough
    R=[];i=0
    while i<len(T):
        j=i
        while j+1<len(T) and T[j+1,1]>0 and T[i,1]>0 and abs(np.log(T[j+1,1]/T[j,1]))<tol and T[j+1,2]>cmin and T[j+1,3]>rmin: j+=1
        if T[i,1]>0 and T[i,2]>cmin and (T[j,0]-T[i,0])>=need-.4: R.append((T[i,0]-.2,T[j,0]+.2,float(np.median(T[i:j+1,1])),float(np.median(T[i:j+1,2]))))
        i=j+1
    return R
def rate(x,r): # r>1 plays faster/higher
    n=int(round(1000/r)); return S.resample_poly(x,n,1000)
def mkloop(x,f,secs,xf=.08):
    P=FS/f; n=max(1,int(round(secs/ (P/FS))))*P; n=int(round(n)); F=int(xf*FS)
    if len(x)<n+F: n=int((len(x)-F)//P*P); 
    if n<int(.25*FS): return None
    best=None
    for a in range(0,max(1,len(x)-n-F),int(P/3)+1):
        c=np.corrcoef(x[a:a+F],x[a+n:a+n+F])[0,1]
        if best is None or c>best[0]: best=(c,a)
    c,a=best; y=x[a:a+n].copy(); t=np.linspace(0,np.pi/2,F); A,B=np.sin(t),np.cos(t); y[:F]=x[a:a+F]*A+x[a+n:a+n+F]*B; return y,c
def ulaw(x): x=np.clip(x,-1,1); y=np.sign(x)*np.log1p(255*np.abs(x))/np.log(256); return ((y*127)+128).round().astype(np.uint8)
def build(k):
    b=BK[k]; c=b['cyl']; fr=lambda rpm:rpm*c/120.
    fmin,fmax=fr(b['idle'])*.55,fr(max(b['on']))*1.25
    pool=[]
    for s in b['src']:
        x=hp(L(R%s),25,2); T=track(x,fmin,fmax); rm=np.percentile(T[:,3],40) if len(T) else 0
        for a,e,f,q in runs(T,rmin=rm*.8): pool.append(dict(s=s,a=max(0,a),e=min(len(x)/FS,e),f=f,q=q,x=x))
    if not pool: print(k,'NO RUNS'); return None
    print(k,'runs',len(pool),' '.join('%d:%.1f-%.1f@%.0fHz(rpm%.0f)'%(p['s'],p['a'],p['e'],p['f'],p['f']*120/c) for p in sorted(pool,key=lambda p:p['f'])))
    O={}; used=[]
    NL={}
    def native(p,secs):
        key=(id(p),secs)
        if key not in NL:
            seg=p['x'][int(p['a']*FS):int(p['e']*FS)]; NL[key]=mkloop(seg,p['f'],secs)
        return NL[key]
    def pick(rpm,secs):
        ft=fr(rpm); cand=sorted(pool,key=lambda p:(abs(np.log(p['f']/ft))+.25*max(0,secs*.8-(p['e']-p['a']))-.15*p['q']))
        for p in cand[:6]:
            r=ft/p['f']; m=native(p,secs*min(1.6,max(.7,r)))
            if m and m[1]>-.2: return rate(m[0],r),p,r,m[1]
        for p in cand:
            m=native(p,min(secs,(p['e']-p['a'])*.7))
            if m: return rate(m[0],ft/p['f']),p,ft/p['f'],m[1]
        return None
    for kind,lst,secs,db in(('i',[b['idle']],2.4,-19),('on',b['on'],1.2,-16.5),('off',b['off'],.9,-20.5)):
        for rpm in lst:
            got=pick(rpm,secs)
            if not got: print(k,kind,rpm,'skip'); continue
            y,p,r,cc=got
            if kind=='off': y=lp(y,1700,2)*.9
            y=hp(y,30,2); y=y/np.sqrt((y**2).mean()+1e-12)*10**(db/20); y=np.tanh(y/.95)*.95
            O[kind+str(rpm)]=y; used.append('%s%d<-%d@%.2fx c%.2f'%(kind,rpm,p['s'],r,cc))
    print(k,'  '.join(used))
    J={n:dict(d=base64.b64encode(ulaw(y).tobytes()).decode(),l=[0,round(len(y)/FS,5)]) for n,y in O.items()}
    return dict(r=FS,s=J)
if __name__=='__main__':
    os.makedirs('/home/claude/sfx/eng/out',exist_ok=True)
    for k in (sys.argv[1:] or BK):
        J=build(k)
        if J: json.dump(J,open('/home/claude/sfx/eng/out/eng_%s.json'%k,'w'),separators=(',',':'))
