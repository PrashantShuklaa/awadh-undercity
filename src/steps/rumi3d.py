import sys; sys.argv=[sys.argv[0],'rumi']
_s=open('/home/claude/imp2/build2.py').read(); exec(_s[:_s.index("if 'rumi' in W_:")])
from shapely.geometry import Polygon, box as sbox
from shapely.prepared import prep
# ---------- depth map from the elevation photo: openings sink in, bright carving stands proud ----------
A=cv2.imread('/home/claude/game/data/photo.webp',cv2.IMREAD_UNCHANGED)[:1024]
Lm=cv2.cvtColor(A[...,:3],cv2.COLOR_BGR2LAB)[...,0].astype(np.float32); al=A[...,3]>128
Lb=cv2.GaussianBlur(Lm,(0,0),2.5); thr=np.percentile(Lb[al],14)
mk=((Lb<thr)&al).astype(np.uint8); mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(mk); O=np.zeros_like(Lm)
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar>160 and h>24 and h>w*.9 and y>480 and (x+w<700 or x>1350): O[lab==i]=1
OPN=[]
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar>160 and h>24 and h>w*.9 and y>480 and x+w<700:
        cm=cv2.dilate((lab==i).astype(np.uint8),np.ones((3,3),np.uint8)); cs,_=cv2.findContours(cm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
        c=cv2.approxPolyDP(c,1.0,True)[:,0,:].astype(float)
        if len(c)>=4: OPN.append(Polygon([(a*1774/2048,b*887/1024) for a,b in c]).buffer(0))
O=cv2.dilate(O,np.ones((3,3),np.uint8)); O=cv2.GaussianBlur(O,(0,0),1.2)
R=(cv2.GaussianBlur(Lm,(0,0),1.0)-cv2.GaussianBlur(Lm,(0,0),7))/255.
DM=np.clip(O*1.05-np.clip(R*.55,-.12,.12)*(1-O),-.12,1.1).astype(np.float32)
DR=np.clip(-(R*.55),-.12,.12).astype(np.float32)
def Dr(px,py):
    x=min(2046.,max(0.,px*2048/1774)); y=min(1022.,max(0.,py*1024/887)); return float(DR[int(y),int(x)])
def Dp(px,py):
    x=min(2046.,max(0.,px*2048/1774)); y=min(1022.,max(0.,py*1024/887)); i,j=int(x),int(y); fx,fy=x-i,y-j
    return float(DM[j,i]*(1-fx)*(1-fy)+DM[j,i+1]*fx*(1-fy)+DM[j+1,i]*(1-fx)*fy+DM[j+1,i+1]*fx*fy)
sx,sz=.05,.045; X=lambda p:(p-886)*sx; Z=lambda p:(838-p)*sz; yp=-6.5; uvp=lambda p:RU(*p)
HP=sbox(561,31,1211,461.5)
def gridsheet(g,pg,fn,step=6,lay=50,col=W3,gl=.08,uv=None,flip=False):
    """polygon in photo px, cut into a fine grid; every corner pushed by fn(px,py)->xyz (depth applied inside fn)"""
    x0,y0,x1,y1=pg.bounds; P=prep(pg); V=[];F=[];U=[]
    for a in np.arange(x0-x0%step,x1,step):
        for b in np.arange(y0-y0%step,y1,step):
            c=sbox(a,b,a+step,b+step)
            if not P.intersects(c): continue
            for part0 in ((c,) if P.contains(c) and not (c.intersects(HP) and not HP.contains(c)) else (pg.intersection(c).intersection(HP),pg.intersection(c).difference(HP))):
                for q in (part0.geoms if hasattr(part0,'geoms') else [part0]):
                    if q.geom_type!='Polygon' or q.area<.3: continue
                    if q is c or (abs(q.area-step*step)<1e-6 and len(q.exterior.coords)==5): vv=[(a,b),(a+step,b),(a+step,b+step),(a,b+step)]; tt=[(0,3,2,1)]
                    else: vv,t=tess(q); tt=[f[::-1] for f in t]
                    tt=[f[::-1] for f in tt] if flip else tt; k=len(V); V+=[fn(*p) for p in vv]; F+=[[k+i for i in f] for f in tt]; U+=[[(uv or uvp)(vv[i]) for i in f] for f in tt]
    g.add(V,F,U,[col]*len(F),[gl]*len(F),[lay]*len(F))
def dquads(g,fn,uv,x0,x1,y0,y1,step,flip=False,lay=50):
    nx=max(1,round((x1-x0)/step)); ny=max(1,round((y1-y0)/step)); quads(g,fn,uv,x0,x1,y0,y1,nx,ny,lay=lay,flip=flip)
def plaster_mesh(g,m): # an M mesh, plastered
    for f in m.f: pass
    plas(g,m.v,m.f,1.,5.)
half=[(732,838),(732,545),(740,530),(738,505),(748,488),(741,475),(741,455),(757,444),(755,425),(757,408),(780,405),(783,385),(800,376),(816,379),(819,358),(835,343),(850,345),(858,358),(862,340),(875,325),(886,314)]
sym=lambda h:h+[(1772-x,y) for x,y in h[-2::-1]]
def sm(h,n=5): return [h[0]]+[(float(p[0]),float(p[2])) for p in V.curve([(x,0,y) for x,y in h[1:]],n)]
OP=sym(half); B2=sym(sm([(690,838),(690,480),(698,405),(735,345),(800,300),(886,256)])); B1=sym(sm([(656,838),(656,470),(664,400),(700,335),(770,275),(886,212)])); EX=sym(sm([(618,838),(618,390),(640,345),(690,290),(760,235),(820,203),(886,178)]))
p_=lambda h:Polygon(h).buffer(0)
exec(open('/home/claude/imp2/rumi_parts.py').read())
TH=1.7; ZA=24.5; ZT=17.5; YB=6.5; DC,DR_=-2.0,7.0; ZB=20.0; XA=9.2; XB=13.4; AD=4.2
# =============== one face of the gate (front); the back is the same face turned round ===============
gF=G(); mF=PM(gF)
for pg,y in ((p_(EX).difference(sbox(836,0,936,190)).difference(p_(B1)),yp),(p_(B1).difference(p_(B2)),yp+.35),(p_(B2).difference(p_(OP)),yp+.8)):
    gridsheet(gF,pg,step=9,fn=lambda a,b,y=y:(X(a),y+Dp(a,b),Z(b)))
def wall(h,y0,y1,inn=True):
    n=len(h); v=[(X(a),y0,Z(b)) for a,b in h]+[(X(a),y1,Z(b)) for a,b in h]; f=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; plas(gF,v,f if inn else [q[::-1] for q in f],.95,5.)
for h,a,b in ((B1,yp,yp+.35),(B2,yp+.35,yp+.8),(OP,yp+.8,yp+2.0)): wall(h,a,b)
wall(EX,yp-.02,yp+TH,False)
vv_,t_=tess(p_(EX).difference(p_(OP)).difference(sbox(0,Z(0)*0+838-ZB/sz+.5,1774,900)) if 0 else p_(EX).difference(p_(OP)))
mF.add([(X(a),yp+TH,Z(b)) for a,b in vv_],t_,PLC)
# the half dome, real depth, its niches carved by the depth map
Rr=8.05; plan=lambda x:yp+2.0+AD*math.sqrt(max(0,1-(x/Rr)**2))
def dome(px,py):
    x=X(px); z=Z(py); z0=Z(452); zt=Z(300); d=Dp(px,py)*.6
    if py>=452: return (x,plan(x)+d,z)
    k=max(0,1-(x/Rr)**2-((z-z0)/(zt-z0))**2); return (x,yp+2.0+AD*math.sqrt(k)+d*math.sqrt(k),z)
quads(gF,dome,RU,727,1045,310,592,48,40,lay=51,test=False)
xm=lambda px:float(np.interp(px,[727,843,929,1045],[-7.95,-4.2,4.2,7.95]))
quads(gF,lambda a,b:(xm(a),plan(xm(a))+Dp(a,b)*.5,Z(b)),RU,727,1045,592,838,60,24)
# passage through the middle, its walls and vault
for s in (-1,1): mF.add([(s*4.25,plan(4.2),0),(s*4.25,YB,0),(s*4.25,YB,9.2),(s*4.25,plan(4.2),9.2)],[(0,1,2,3)[::-s]],PLC)
mF.add([(-4.3,plan(4.2)-.3,9.0),(4.3,plan(4.2)-.3,9.0),(4.3,YB,9.0),(-4.3,YB,9.0)],[(0,1,2,3)],hexc('#8d7a5e'))
# body behind the screen: side walls with arches, the terrace, the half-octagon pavilion with two arcaded storeys
for s_ in (-1,1):
    p0,p1=(s_*XB,yp+TH),(s_*XB,YB); facade(gF,p0,p1,0,ZT,(s_,0),holes=arcade(YB-yp-TH,1.2,4.2,2,2.2)+arcade(YB-yp-TH,10.5,3.4,3,1.4),dep=.7)
# back face: three great arches below, a gallery of small arches above
bk=[archp(XB-8.6,0,3.6,7.4),archp(XB+8.6,0,3.6,7.4)]+[archp(XB-.0+0,0,0,0)] if 0 else None
L_=2*XB; holes=[archp(XB-8.6,0,3.4,7.2),archp(XB+8.6,0,3.4,7.2)]+arcade(L_,10.6,3.6,11,1.45,.9)
facade(gF,(XB,YB),(-XB,YB),0,ZT,(0,1),holes=holes,opens=[archp(XB,0,8.5,9.0)],dep=.85,odep=.02)
facade(gF,(XB,YB+.02),(-XB,YB+.02),0,ZT,(0,-1),holes=[],opens=[archp(XB,0,8.5,9.0)],odep=.01) if 0 else None
# terrace roof round the pavilion
tr=sbox(-XB,yp+TH,XB,YB); oc=[(DR_*math.cos(a),DC+DR_*math.sin(a)) for a in np.linspace(0,math.pi,5)]
pv=Polygon([(DR_,yp+TH)]+oc+[(-DR_,yp+TH)]).buffer(0)
vv,tt=tess(tr.difference(pv)); plas(gF,[(x,y,ZT) for x,y in vv],tt,.8,6.)
mm=M(); ring([(XB-.2,YB-.2),(-XB+.2,YB-.2)],ZT,mm,closed=False); ring([(XB-.2,yp+TH+.1),(XB-.2,YB-.2)],ZT,mm,closed=False); ring([(-XB+.2,yp+TH+.1),(-XB+.2,YB-.2)],ZT,mm,closed=False)
# pavilion: four faces of the half octagon and its two straight sides, two storeys of arches each
ZP=ZA; PP=[(DR_,yp+TH)]+oc+[(-DR_,yp+TH)]
for k in range(len(PP)-1):
    a,b=PP[k],PP[k+1]; Lf=math.dist(a,b); nx_,ny_=(b[1]-a[1])/Lf,-(b[0]-a[0])/Lf
    if (a[0]+b[0])/2*nx_+((a[1]+b[1])/2-DC)*ny_<0: nx_,ny_=-nx_,-ny_
    na=max(1,int(Lf/1.4)); facade(gF,a,b,ZT,ZP,(nx_,ny_),holes=arcade(Lf,ZT+.5,2.6,na,1.0,.35)+arcade(Lf,ZT+3.7,2.3,na,.95,.35),dep=.6,back=.22)
    obox(mm,a,b,ZT+3.25,ZT+3.5,.5); obox(mm,a,b,ZP-.3,ZP,.55)
vv,tt=tess(pv); plas(gF,[(x,y,ZP) for x,y in vv],tt,.82,6.)
ring(PP,ZP,mm,closed=False)
mF.add(mm.v,mm.f,PLC)
# chhatri on the apex: drum, eight pillars, cusped openings, deep eave, ribbed dome and finial
cx,cy=0,-4.6; zb=Z(190); m=M()
m.cyl(cx,cy,ZA,2.05,2.05,zb-ZA,'#ffffff',8,0,0,False,math.pi/8)
m.cyl(cx,cy,zb,2.45,2.45,.35,'#ffffff',8,0,0,False,math.pi/8); z1=zb+.35
for k in range(8):
    a=k*math.pi/4+math.pi/8; px,py=cx+2.05*math.cos(a),cy+2.05*math.sin(a)
    m.cyl(px,py,z1,.2,.17,2.35,'#ffffff',6); m.cyl(px,py,z1,.28,.28,.3,'#ffffff',6); m.cyl(px,py,z1+2.1,.27,.27,.25,'#ffffff',6)
z2=z1+2.35; m.cyl(cx,cy,z2,2.3,2.3,.55,'#ffffff',8,0,0,False,math.pi/8)
m.lathe(cx,cy,z2+.55,[(2.3,0),(2.6,-.02),(2.62,.1),(2.3,.3)],'#ffffff',16,0,0,0,False)
m.cyl(cx,cy,z2+.9,2.0,2.0,.35,'#ffffff',16)
prof=[(1.85,0),(1.95,.35),(1.9,.8),(1.65,1.25),(1.25,1.65),(.8,1.95),(.35,2.12),(.15,2.2),(.001,2.22)]
m.lathe(cx,cy,z2+1.25,prof,'#ffffff',24,0,0,0)
zt=z2+3.47; m.lathe(cx,cy,zt,[(.22,0),(.3,.2),(.12,.42),(.22,.62),(.08,.85),(.15,1.0),(.03,1.3),(.001,1.4)],'#ffffff',10)
mF.add(m.v,m.f,PLC)
ch=M()  # the eight cusped arch panels between the pillars, each a plaster card with a pointed opening
for k in range(8):
    a0=k*math.pi/4+math.pi/8; a1=a0+math.pi/4; p0=(cx+2.0*math.cos(a0),cy+2.0*math.sin(a0)); p1=(cx+2.0*math.cos(a1),cy+2.0*math.sin(a1))
    w=math.dist(p0,p1); A_=arch(w*.78,1.55,'cusp',7); n_=len(A_); t_=lambda u:((p0[0]+(p1[0]-p0[0])*(u/w+.5)),(p0[1]+(p1[1]-p0[1])*(u/w+.5)))
    top=[(-w/2+w*i/(n_-1),2.35) for i in range(n_)]
    v=[(*t_(ax),z1+az) for ax,az in A_]+[(*t_(x_),z1+z_) for x_,z_ in top]
    ch.add(v,[(i,i+1,n_+i+1,n_+i) for i in range(n_-1)],'#ffffff'); ch.add(v,[(n_+i,n_+i+1,i+1,i) for i in range(n_-1)],'#ffffff')
mF.add(ch.v,ch.f,PLC)
# buds standing out round the great arch, and the minarets, all solid
mm=M(); ex=[(X(a),Z(b)) for a,b in EX if b<400]; acc=0
pts=[]
for k in range(len(ex)-1):
    (x0_,z0_),(x1_,z1_)=ex[k],ex[k+1]; Ls=math.hypot(x1_-x0_,z1_-z0_); t=0
    while acc+Ls>=1.05*(len(pts)+1)-acc*0 and False: break
    pts.append((x0_,z0_,x1_,z1_,Ls))
tot=sum(p[4] for p in pts); nb_=int(tot/1.15); cum=0; ci=0
for i_ in range(nb_+1):
    dist=i_*tot/nb_
    while ci<len(pts)-1 and cum+pts[ci][4]<dist: cum+=pts[ci][4]; ci+=1
    x0_,z0_,x1_,z1_,Ls=pts[ci]; t=(dist-cum)/Ls; x_=x0_+(x1_-x0_)*t; z_=z0_+(z1_-z0_)*t
    if abs(x_)<2.4: continue
    tx,tz=(x1_-x0_)/Ls,(z1_-z0_)/Ls; nx_,nz_=-tz,tx
    if nz_<0 or (nx_*x_<0 and abs(x_)>1): nx_,nz_=-nx_,-nz_
    bud(mm,x_+nx_*.05,yp+.85,z_+nz_*.05,1.5,math.atan2(nx_,nz_))
for xm_ in (X(603),X(1169)): minaret(mm,xm_,yp+.9,31.5,.8)
for xm_ in (XB+.0,-XB): minaret(mm,xm_,YB-.6,ZT+7.5,.55)
mF.add(mm.v,mm.f,PLC)
# ---------------- whole gate: this face, and the same face turned round to the back ----------------
nq=0
for i in range(len(gF.f)):
    if gF.l[i] in (50,51):
        q=[(u*P2/2048*1774,v*P2/1024*887) for u,v in gF.uv[i]]
        if all(561<=a<=1211 and 31<=b<=462 for a,b in q): gF.uv[i]=[((a-560)/652*1216/2048,(1244+(b-30)/440*804)/2048) for a,b in q]; gF.l[i]+=20; nq+=1
print('close-up faces',nq,'front verts',len(gF.v))
g=G(); g.add(gF.v,gF.f,gF.uv,gF.c,gF.g,gF.l); m=PM(g)
# ---------------- wings: both long faces carved from the depth map ----------------
for s in (-1,1):
    mx=(lambda a:a) if s<0 else (lambda a:1772-a); uu=lambda a,b:RU(mx(a),b)
    xw=lambda a:s*-X(a) if s>0 else X(a)
    for side in (-1,1):
        fl=(s>0)!=(side>0)
        uv2=lambda p:uu(*p)
        holes=[o for o in OPN]
        for (b0,b1,off) in ((466,592,.25),(592,838,0)):
            pg=sbox(160,b0,600,b1)
            for o in holes: pg=pg.difference(o)
            gridsheet(g,pg,lambda a,b,off=off:(xw(a),side*(3.0-off-Dr(a,b)),Z(b)),step=10,uv=uv2,flip=fl)
        for o in holes:
            off=.25 if o.centroid.y<592 else 0; dep=.95; cc=list(o.exterior.coords)
            yy0=side*(3.0-off); yy1=side*(3.0-off-dep)
            v=[(xw(a),yy0,Z(b)) for a,b in cc]+[(xw(a),yy1,Z(b)) for a,b in cc]; nn=len(cc)
            f=[(i,i+1,nn+i+1,nn+i) for i in range(nn-1)]; plas(g,v,f+[q[::-1] for q in f],.55,3.)
            vv_,t_=tess(o); t_=[q[::-1] for q in t_]; t_=[q[::-1] for q in t_] if fl else t_
            g.add([(xw(a),yy1,Z(b)) for a,b in vv_],t_,[[uu(*vv_[i]) for i in q] for q in t_],[W3]*len(t_),[.05]*len(t_),[50]*len(t_))
        for b0,b1,o in ((586,604,.42),(708,728,.36),(826,838,.22)):
            quads(g,lambda a,b:(xw(a),side*(3.0+o),Z(b)),uu,165,590,b0,b1,8,1,flip=fl); x0,x1=sorted((xw(165),xw(590)))
            m.add([(x0,side*3,Z(b0)),(x1,side*3,Z(b0)),(x1,side*(3+o),Z(b0)),(x0,side*(3+o),Z(b0))],[(0,1,2,3)[::-side]],hexc('#7d6c52'))
            m.add([(x0,side*3,Z(b1)),(x1,side*3,Z(b1)),(x1,side*(3+o),Z(b1)),(x0,side*(3+o),Z(b1))],[(0,1,2,3)[::side]],hexc('#6b5b45'))
        def cyl(cx,r,y0,b0,b1,nx,ny):
            def f(a,b):
                d=(a-cx)*sx; t=max(-1,min(1,d/r)); dd=Dp(mx(a),b)*.6; return (xw(cx)+(xw(a)-xw(cx))*(1-dd/r*.3),y0+side*(r-dd)*math.sqrt(1-t*t),Z(b))
            xs=[cx+(r/sx)*math.sin(t) for t in np.linspace(-math.pi/2,math.pi/2,nx+1)]
            V_=[f(a,b) for b in np.linspace(b0,b1,ny+1) for a in xs]; T=[uu(a,b) for b in np.linspace(b0,b1,ny+1) for a in xs]; F=[]
            for j in range(ny):
                for i in range(nx):
                    q=[j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1]; a_=alpha[int(min(T[q[0]][1],T[q[1]][1])*2048):int(max(T[q[0]][1],T[q[1]][1])*2048)+1,int(min(T[q[0]][0],T[q[2]][0])*2048):int(max(T[q[0]][0],T[q[2]][0])*2048)+1]
                    if a_.size and a_.max()<128: continue
                    F.append(q[::-1] if fl else q)
            g.add(V_,F,[[T[k] for k in q] for q in F],[W3]*len(F),[.08]*len(F),[50]*len(F))
        cyl(97,78*sx,0,418,838,22,60); cyl(97,86*sx,0,596,618,22,1); cyl(97,88*sx,0,712,838,22,3)
    m.add([(xw(165),-3,Z(588)),(xw(600),-3,Z(588)),(xw(600),3,Z(588)),(xw(165),3,Z(588))],[(0,1,2,3)[::-s]],hexc('#a08b6b'))
    x0,x1=sorted((xw(165),xw(605))); m.add([(x0,-2.75,Z(470)),(x1,-2.75,Z(470)),(x1,2.75,Z(470)),(x0,2.75,Z(470))],[(0,1,2,3)],hexc('#b9a37f'))
    t=np.linspace(0,2*math.pi,25)[:-1]; m.add([(xw(97)+3.8*math.cos(a),3.8*math.sin(a),Z(430)) for a in t],[tuple(range(24))],hexc('#a08b6b'))
    mm=M(); ring([(xw(97)+3.7*math.cos(a),3.7*math.sin(a)) for a in np.linspace(0,2*math.pi,9)[:-1]],Z(430),mm)
    xa_,xb_=sorted((xw(130),xw(604))); ring([(xa_,-2.6),(xb_,-2.6)],Z(470),mm,closed=False); ring([(xa_,2.6),(xb_,2.6)],Z(470),mm,closed=False)
    m.add(mm.v,mm.f,PLC)
import collections; print("LAY",collections.Counter(g.l), len(gF.f), len(g.f))
c_,s_=math.cos(math.radians(197)),math.sin(math.radians(197)); g.g=[max(x,.26) for x in g.g]; g.xf(lambda p:(p[0]*c_-p[1]*s_,p[0]*s_+p[1]*c_,p[2])); g.put('rumi',True,40,400,.62); e=out['rumi']; o=json.load(open('/home/claude/game/data/lm_rumi.json')); e['x'],e['z']=o['x'],o['z']
json.dump(e,open('/tmp/lm_rumi_new.json','w')); print('KB',os.path.getsize('/tmp/lm_rumi_new.json')//1024)
