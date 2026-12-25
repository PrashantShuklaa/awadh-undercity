"""Geerate, the smoke demon: the last boss of Attack on Christmas. Eight arms on one body, no legs: robe and rags end in smoke
(the smoke itself is drawn by christmas/Game/geerate.js).
    python3 src/assets/christmas/geerate.py                                        full model (needs kit.py beside it)
    LOD=.42 HAIR=.55 TEX=1024 OUT=geerate_lod.glb python3 src/assets/christmas/geerate.py       for phones"""
import os
from kit import *
rng=np.random.default_rng(11);A=np.array;C=hexc
HL=A([0,2.70,.13])                                   # middle of the face
BN=[('pelvis',-1,A([0,1.45,0.])),('spine',0,A([0,1.72,-.02])),('chest',1,A([0,2.0,-.03])),('neck',2,A([0,2.40,.02])),('head',3,A([0,2.60,.05])),('jaw',4,HL+A([0,-.03,-.03]))]
# ---- four pairs of arms: shoulder, angle upwards, forward turn, size
PAIR=[((.23,2.33,-.05),40,-8,1.0),((.27,2.17,.02),13,6,1.06),((.25,1.98,.02),-15,10,1.02),((.20,1.80,.0),-42,12,.94)]
El=A([.60,0,0]);Wr=A([1.16,0,0]);hd=A([1.,0,0]);hz=A([0,0,1.]);hx=A([0,1.,0]);K1=Wr+hd*.165;K2=K1+hd*.115+hx*.02;Th=Wr+hd*.05+hz*.045
R_=[rot(0,-f,a) for _,a,f,_ in PAIR]
def arm_at(i,q,p): p=np.asarray(p,float);v=(p*PAIR[i][3])@R_[i].T+A(PAIR[i][0]);return v*A([q,1,1])
ARM={}
for i in range(4):
    for sd,q in(('L',1),('R',-1)):
        n=len(BN);k=sd+str(i);f=lambda p:arm_at(i,q,p);BN+=[('arm'+k,2,f((0,0,0))),('fore'+k,n,f(El)),('hand'+k,n+1,f(Wr)),('finA'+k,n+2,f(K1)),('finB'+k,n+3,f(K2)),('thumb'+k,n+2,f(Th))];ARM[(i,q)]=n
for i in(0,2):
    for sd,q in(('L',1),('R',-1)): BN+=[('bell'+sd+str(i),ARM[(i,q)]+2,arm_at(i,q,Wr+A([-.03,-.035,0])))]
n=len(BN);BN+=[('hairB0',4,A([0,2.66,-.10])),('hairB1',n,A([0,2.22,-.24])),('hairB2',n+1,A([0,1.75,-.28]))]
for sd,q in(('L',1),('R',-1)): n=len(BN);BN+=[('hair'+sd+'0',4,A([q*.15,2.60,.02])),('hair'+sd+'1',n,A([q*.24,2.18,.10]))]
CL=[24,64,118,158,-158,-118,-64,-24]                 # rags round the waist, degrees from the front
def clp(a,u):                                         # a rag hangs out and down: u 0..1
    a=math.radians(a);r=.17+.10*u+.30*u*u;return A([math.sin(a)*r*1.1,1.56-1.28*u+.05*math.sin(a*3),math.cos(a)*r*.95])
for i,a in enumerate(CL):
    n=len(BN);BN+=[('rag%da'%i,0,clp(a,0)),('rag%db'%i,n,clp(a,.36)),('rag%dc'%i,n+1,clp(a,.70))]
n=len(BN);BN+=[('tail0',0,A([0,1.22,0])),('tail1',n,A([0,.88,0])),('tail2',n+1,A([0,.54,0])),('tail3',n+2,A([0,.22,0]))]
IX={b[0]:i for i,b in enumerate(BN)};NB=len(BN);print(NB,'bones')
ASH,SKIN,DARK,BLOOD,RED,BRASS=C('#8f8176'),C('#62534b'),C('#181413'),C('#4e0e0d'),C('#7c1219'),C('#a8803c')
one=lambda v,b:top4(np.eye(NB)[np.full(len(v),IX[b] if isinstance(b,str) else b)])
def join(L_):
    n=0;V=[];T=[];a=[];b=[]
    for v,t,i,w in L_: V.append(v);T.append(t+n);n+=len(v);a.append(i);b.append(w)
    return np.concatenate(V),np.concatenate(T),np.concatenate(a),np.concatenate(b)
parts=[]
# ---------------- trunk: starved, ribs and collar bones, breast bone, sunken belly
B=Shape();B.cone((0,1.40,0),(0,1.62,-.01),.150,.118,.06).cone((0,1.62,-.01),(0,1.86,-.02),.118,.165,.08).cone((0,1.86,-.02),(0,2.18,-.05),.175,.185,.09).cone((0,2.18,-.05),(0,2.44,.02),.13,.078,.09).cone((0,2.42,.02),(0,2.60,.06),.075,.085,.05)
def side(s,q):
    s.ell((q*.125,2.08,.0),(.125,.20,.135),None,.07).cone((q*.03,2.30,.09),(q*.25,2.35,-.02),.022,.020,.03).cone((q*.10,2.40,-.04),(q*.24,2.33,-.06),.06,.06,.06)
    for i,(p,a,f,z) in enumerate(PAIR): s.ell((q*p[0]*.92,p[1],p[2]),(.10,.082,.09),None,.055)
    for i in range(6): y=2.16-.062*i;w=.155-.012*i;s.line([(q*.028,y-.02,.135-.006*i),(q*w*.62,y-.005,.128-.004*i),(q*w*1.02,y+.03,.055),(q*w*1.04,y+.06,-.06)],[.0105,.0125,.0125,.010],.018)
    s.cone((q*.03,2.44,.085),(q*.055,2.60,.06),.016,.018,.03)
B.both(side);B.cone((0,2.27,.115),(0,1.98,.135),.016,.012,.03)
def bodyf(P): return B(P)+.0035*(fbm(P,24,3)-.5)*2-.0018*sm(.84,.97,ridge(P,(20,34,20),2,3.))
def bodypaint(P,n):
    q=fbm(P,(50,20,50),4);c=mix(np.tile(ASH,(len(P),1)),SKIN,q);w=sm(.45,.7,fbm(P,(9,5,9),4,4.));c=mix(c,C('#4a3b35'),w*.75);y=P[:,1];rb=np.sin((y-1.80)*2*math.pi/.062)*sm(1.82,1.9,y)*sm(2.24,2.16,y)*sm(-.02,.04,P[:,2]);c*=(.70+.42*q+.16*rb)[:,None]
    st=np.exp(-((np.abs(P[:,0])-.055-.03*np.sin(y*30))/.010)**2)*sm(2.3,2.2,y)*sm(-.0,.05,P[:,2]);c=mix(c,BLOOD*1.3,st*.7);c=mix(c,DARK*.8,sm(1.70,1.52,y)*.95);c=mix(c,DARK,sm(.0,-.12,P[:,2])*.55);return c,.72+.12*q,lambda p:.0018*fbm(p,(120,50,120),3)+.0009*sm(.8,1,ridge(p,(60,140,60),2))
bs=[(IX['pelvis'],(0,1.35,0),(0,1.56,0),1.1),(IX['spine'],(0,1.62,0),(0,1.86,-.02),1.1),(IX['chest'],(0,1.95,-.03),(0,2.28,-.03),1.6),(IX['neck'],(0,2.42,.02),(0,2.52,.04),.8),(IX['head'],(0,2.62,.07),(0,2.72,.08),1.)]
v,t=mesh(bodyf,(-.45,1.27,-.32),(.45,2.70,.30),.0085,9000);ji,jw=skin(v,bs,.06);parts.append(Part('body',v,t,ji,jw,bodypaint,bodyf,1.25));print('body',len(t))
# ---------------- one arm, used eight times: long dry muscles, veins, cloth bands
Am=Shape();Am.cone((-.02,0,0),(.10,.0,0),.080,.062,.05).cone((.08,.010,.012),(.36,.014,.016),.050,.040,.022).cone((.12,-.018,-.022),(.42,-.014,-.016),.040,.028,.022).cone((.05,0,0),(.58,0,-.002),.036,.027,.02).ell((.60,.002,-.020),(.036,.034,.038),None,.022).ell((.61,0,.012),(.032,.036,.026),None,.02).cone((.61,.004,.004),(.74,.014,.012),.030,.041,.024).cone((.73,.013,.011),(.98,.005,.004),.040,.024,.03).cone((.64,-.018,-.014),(.90,-.012,-.006),.029,.020,.018).cone((.90,0,0),(1.17,0,0),.025,.031,.03)
for z,o in((.018,.012),(-.014,.014),(.002,-.018)): Am.cone((.80,o,z),(1.14,o*1.5,z*1.3),.008,.0075,.014)
def armf(P): return Am(P)+.0018*(fbm(P,40,3)-.5)*2-.0022*sm(.80,.97,ridge(P,(7,40,40),2,3.))
WRAP=[(.935,.975),(.985,1.02),(1.03,1.065),(1.075,1.105)]
def armpaint(P,n):
    q=fbm(P,(22,70,70),4);c=mix(np.tile(ASH,(len(P),1)),SKIN,q);x=P[:,0];c=mix(c,C('#4a3b35'),sm(.45,.72,fbm(P,(7,12,12),4,2.))*.7);c=mix(c,DARK*1.5,sm(.16,.0,x)*.7);ve=sm(.88,.98,ridge(P,(9,26,26),2,7.));c=mix(c,C('#5a4350'),ve*.45);c=mix(c,BLOOD*1.2,sm(.62,.80,fbm(P,11,4,9.))*.55);c*=(.62+.62*q)[:,None];return c,.68+.12*q,lambda p:.0018*fbm(p,(50,130,130),3)+.0012*sm(.86,.99,ridge(p,(9,26,26),2,7.))
v,t=mesh(armf,(-.12,-.12,-.13),(1.21,.10,.11),.0056,3000)
o=np.zeros((len(v),6));x=v[:,0];a=sm(.52,.68,x);b=sm(1.10,1.18,x);o[:,0]=1-a;o[:,1]=a*(1-b);o[:,2]=a*b
arm=[('arm',v,t,o,armpaint,armf,1.05)];print('arm',len(t))
# hand: bony, very long fingers (same way as the hands of Krampus)
H=Shape();H.cone(Wr-hd*.06,Wr,.036,.038,.02).cone(Wr,Wr+hd*.05,.038,.042,.02)
zo=(-.054,-.019,.017,.050);ln=(.215,.265,.27,.23);claws=[]
for i in range(4):
    base=Wr+hd*.045+hz*zo[i]*.55;kn=K1+hz*zo[i]*1.12+hx*(.012-.05*abs(zo[i]))+hd*(.012 if i in(1,2) else -.006);H.cone(base,kn,.025,.020,.02)
    sp=hz*zo[i]*1.7;L_=ln[i];p1=kn+hd*L_*.44+sp*.30+hx*.022;p2=p1+hd*L_*.33+sp*.14-hx*.035;p3=p2+hd*L_*.20-hx*.052
    H.ell(tuple(kn+hx*.006),(.023,.021,.023),None,.012).cone(kn,p1,.0170,.0130,.008).ell(tuple(p1),(.0190,.018,.0190),None,.010).cone(p1,p2,.0130,.0112,.007).ell(tuple(p2),(.0158,.015,.0158),None,.009).cone(p2,p3,.0115,.0105,.007);claws.append((p3,(p3-p2)/np.linalg.norm(p3-p2),1.))
    H.cone(Wr+hx*.034+hz*zo[i]*.3,kn+hx*.017,.006,.005,.012)
t1=Th+hz*.045+hd*.055-hx*.012;t2=t1+hd*.080+hz*.03-hx*.03;t3=t2+hd*.05+hz*.004-hx*.035;H.cone(Wr+hd*.035+hz*.01,Th+hz*.02,.034,.028,.02).cone(Th+hz*.02,t1,.027,.018,.014).ell(tuple(t1),(.020,.019,.020),None,.01).cone(t1,t2,.0155,.013,.008).ell(tuple(t2),(.017,.016,.017),None,.009).cone(t2,t3,.0125,.011,.007);claws.append((t3,(t3-t2)/np.linalg.norm(t3-t2),.95))
def handf(P): return H(P)+.0016*(fbm(P,70,3)-.5)*2-.0011*sm(.86,.97,ridge(P,(14,38,38),2,3.))
def handpaint(P,n):
    k=(P-Wr)@hd;q=fbm(P,(26,90,90),4);c=mix(np.tile(ASH*.95,(len(P),1)),SKIN*.85,q);f=sm(.05,.34,k);c=mix(c,C('#54403a'),f*.7);c=mix(c,C('#241615'),sm(.30,.46,k)*.8);b=sm(.52,.70,fbm(P,17,4,5.))*sm(-.12,.12,k);c=mix(c,BLOOD,b*.6);c*=(.66+.58*q)[:,None]
    kn=np.minimum.reduce([np.linalg.norm(P-c_[0],axis=1) for c_ in claws]);c=mix(c,C('#120b0a'),sm(.035,.008,kn)*.85);return c,.62-.15*b+.1*q,lambda p:.0013*fbm(p,120,3)+.0006*sm(.75,1,ridge(p,(240,60,60),2))+.0007*fbm(p,420,2)
def handskin(P):
    k=(P-Wr)@hd;o=np.zeros((len(P),6));a=sm(-.045,.03,k);kA=sm(.140,.190,k);kB=sm(.262,.30,k);T_=np.minimum.reduce([segd(P,Th+hz*.02,t1),segd(P,t1,t2),segd(P,t2,t3+hd*.09)]);F_=np.minimum.reduce([segd(P,Wr+hd*.04+hz*z*.5,K1+hz*z*1.12) for z in zo]+[segd(P,K1+hz*z*1.12,K1+hd*.35+hz*z*1.7-hx*.05) for z in zo]);th=sm(.012,-.012,T_-F_)*sm(.03,.075,k)
    o[:,1]=1-a;o[:,2]=a*(1-kA)*(1-th);o[:,3]=a*kA*(1-kB)*(1-th);o[:,4]=a*kB*(1-th);o[:,5]=a*th;return o
v,t=mesh(handf,Wr+A([-.10,-.16,-.22]),Wr+A([.52,.12,.24]),.0044,2700);arm.append(('hand',v,t,handskin(v),handpaint,handf,1.75));print('hand',len(t))
def clawpaint(P,n): q=fbm(P,(40,160,160),3);c=mix(np.tile(C('#17110f'),(len(P),1)),C('#5a4a40'),sm(.3,.8,q)*.5);return c*(.65+.6*q)[:,None],.28+.2*q,lambda p:.0012*fbm(p,(60,260,260),2)
cv=[];co=[]
for i,(p,d,s) in enumerate(claws):
    L_=.125*s;r=.0125;v,t=tube([p-d*r*.8]+[p+d*L_*u-hx*L_*.40*u*u for u in(.18,.4,.62,.82,1)],[r,r*1.02,r*.86,r*.62,r*.34,r*.05],6);o=np.zeros((len(v),6));o[:,4 if i<4 else 5]=1;cv.append((v,t,o))
def join3(L_):
    n=0;V=[];T=[];O=[]
    for v,t,o in L_: V.append(v);T.append(t+n);n+=len(v);O.append(o)
    return np.concatenate(V),np.concatenate(T),np.concatenate(O)
v,t,o=join3(cv);arm.append(('claw',v,t,o,clawpaint,None,1.7))
# red cloth bands and brass rings at the wrist, one end hangs loose
W_=[]
for j,(a,b) in enumerate(WRAP):
    m=14;pv=[]
    ring=[(a,.0),(a,.008),((a+b)/2,.012),(b,.008),(b,.0)];V=[];T=[]
    for u,(xx,h) in enumerate(ring):
        for k in range(m): g=2*math.pi*k/m;rr=.031+h+.003*math.sin(3*g+j*2);V.append((xx+.012*math.sin(g+j),math.sin(g)*rr,math.cos(g)*rr))
    for u in range(4):
        for k in range(m): p=u*m+k;q=u*m+(k+1)%m;T+=[(p,p+m,q),(q,p+m,q+m)]
    V=A(V,np.float32);T=A(T,np.int32);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);cc=V[T].mean(1)*[0,1,1];T=T if (fn*cc).sum()>0 else T[:,::-1];o=np.zeros((len(V),6));o[:,1]=.7;o[:,2]=.3;W_.append((V,T,o))
v,t,o=join3(W_)
def bandpaint(P,n): q=fbm(P,(160,50,50),4);c=mix(np.tile(RED,(len(P),1)),RED*.25,sm(.3,.75,q));br=(P[:,0]>1.07);c=np.where(br[:,None],BRASS*(.45+.8*q)[:,None],c*(.7+.6*q)[:,None]);return c,np.where(br,.38,.85),lambda p:.002*fbm(p,(220,40,40),3)
arm.append(('band',v,t,o,bandpaint,None,1.3))
apart=[]
for nm,v,t,o,pt,fl,dn in arm:
    p=Part(nm+'A',v.astype(np.float32),t,*top4(o),pt,fl,dn);p.arm=1;parts.append(p);apart.append(p)
# ---------------- head: long skull mask, brow crest, hollow eyes, wide torn grin, beard point
yu=lambda x:-.108+(np.abs(x)/.090)**2*.064
yl=lambda x:-.185+(np.abs(x)/.090)**1.9*.142
M=Shape();M.ell((0,.085,-.06),(.112,.140,.140),None,.05).cone((0,.04,.02),(0,-.10,.045),.095,.080,.06).cone((0,-.10,.045),(0,-.262,.080),.070,.022,.05).ell((0,.115,.030),(.095,.085,.085),None,.05)
def hs(s,q):
    s.cone((q*.014,.004,.136),(q*.104,.092,.066),.0205,.018,.018).cone((q*.062,-.036,.094),(q*.118,-.002,.026),.026,.020,.028).cone((q*.085,-.045,.050),(q*.028,-.225,.080),.024,.018,.035)
    s.cone((q*.115,.050,-.020),(q*.215,.135,-.085),.026,.003,.02).cone((q*.055,.150,.030),(q*.085,.185,.020),.042,.050,.03)
    s.cone((q*.040,.110,.105),(q*.060,.235,.085),.020,.004,.02).cone((q*.082,.100,.075),(q*.125,.205,.045),.017,.003,.02)    # crest
M.both(hs);M.cone((0,.055,.120),(0,-.040,.140),.011,.011,.016).cone((0,-.265,.085),(0,-.300,.115),.020,.010,.03).cone((0,.100,.112),(0,.285,.090),.024,.004,.025)
def cuts(s,q): s.ell((q*.053,.012,.126),(.043,.0205,.060),rot(0,q*18,q*36),.006,1);s.cone((q*.0065,-.040,.166),(q*.012,-.062,.138),.0050,.0085,.005,1)
M.both(cuts)
def lipd(p): x=p[:,0];a=np.maximum(yl(x)-p[:,1],p[:,1]-yu(x));return np.maximum(a*.75,np.abs(x)-.090)
def headl(p):
    d=M(p);m=lipd(p);z=.028-p[:,2];cut=np.maximum(m,z);k=.010;h=np.maximum(k-np.abs(d+cut),0)/k;d=np.maximum(d,-cut)+h*h*k*.25
    lip=.0045*np.exp(-(m/.010)**2)*(p[:,2]>.02);wr=-.0030*sm(.80,.97,ridge(p,(30,8,20),3,2.))*sm(.30,.6,fbm(p,14,2,4.));return d-lip-wr+.0018*(fbm(p,44,3)-.5)*2
headf=lambda P:headl(P-HL)
def headpaint(P,n):
    p=P-HL;q=fbm(p,(80,30,80),4);g=ridge(p,(46,13,46),3,2.);ax=np.abs(p[:,0]);c=mix(np.tile(C('#9c8d7e'),(len(p),1)),C('#625049'),sm(.38,.70,fbm(p,(22,12,22),4,3.))*.85);c=mix(c,C('#33241f'),sm(.88,.99,g)*.65);c*=(.68+.55*q)[:,None];fr=p[:,2]>.0
    e=(np.stack([ax,p[:,1],p[:,2]],1)-A([.053,.012,.126]))@rot(0,18,36)/A([.043,.0205,.060]);er=np.linalg.norm(e[:,:2],axis=1)+(p[:,2]<.02)*9;c=mix(c,C('#2a0f0c'),sm(2.2,1.05,er)*.85);c=mix(c,A([.05,.003,.002]),sm(1.10,.95,er))
    # war paint: one stripe from the crest to the nose, two over the brows, drips on the cheeks
    s0=np.exp(-(p[:,0]/(.009+.012*sm(.05,.25,p[:,1])))**4)*sm(-.012,.02,p[:,1]);s1=np.exp(-((ax-.050-.10*(p[:,1]-.05))/.0085)**4)*sm(.050,.075,p[:,1]);s2=np.exp(-((ax-.066-.01*np.sin(p[:,1]*50))/.006)**2)*sm(-.02,-.035,p[:,1])*sm(-.16,-.12,p[:,1]);c=mix(c,C('#9c1418'),np.clip(s0+s1+s2*.8,0,1)*fr*sm(.25,.5,q)*.92)
    m=lipd(p);rag=fbm(p,(70,70,70),3,6.);gum=sm(.004+.017*rag,.0,m)*fr*sm(.1,.092,ax);c=mix(c,mix(np.tile(C('#3a100e'),(len(p),1)),C('#6d2a24'),rag),gum*.92);ins=sm(.001,-.004,m)*sm(.02,.03,p[:,2])*fr;c=mix(c,C('#240605'),ins*.95);c=mix(c,A([.012,.003,.003]),ins*sm(.115,.06,p[:,2]))
    bk=sm(.02,-.05,p[:,2])*sm(.12,.10,ax);c=mix(c,DARK,np.clip(bk,0,1)*.9);return c,.62-.25*gum+.1*q,lambda P_:.0012*fbm(P_-HL,(150,60,150),4)-.0016*sm(.84,.98,ridge(P_-HL,(70,20,70),3,2.))+.0004*fbm(P_-HL,420,2)
def headskin(P):
    p=P-HL;ax=np.abs(p[:,0]);o=np.zeros((len(P),NB));mid=(yu(p[:,0])+yl(p[:,0]))/2;line=np.where(ax<.086,mid,-.05);w=sm(.010,-.012,p[:,1]-line);sd=sm(.02,-.18,p[:,1]);f=sm(.074,.094,ax);w=(w*(1-f)+sd*f)*sm(-.055,.015,p[:,2]);nk=sm(.0,-.10,p[:,2])*sm(.05,-.08,p[:,1])*.6;o[:,IX['jaw']]=w;o[:,IX['head']]=(1-w)*(1-nk);o[:,IX['neck']]=(1-w)*nk;return top4(o)
v,t=mesh(headf,HL+A([-.24,-.33,-.23]),HL+A([.24,.31,.21]),.0038,10500);ji,jw=headskin(v);parts.append(Part('head',v,t,ji,jw,headpaint,headf,2.5));print('head',len(t))
rn=np.random.default_rng(5);tl=[]
def tooth(x,up):
    y=(yu(x)+.006) if up else (yl(x)-.006);z=.026+math.sqrt(max(.0,1-(x/.106)**2))*.100-(.006 if up else .012);k=1.35 if abs(abs(x)-.040)<.007 else 1.;L_=(.052 if up else .044)*k*(1-.45*abs(x)/.09)*rn.uniform(.68,1.1);r=.0066*(1-.25*abs(x)/.09)*rn.uniform(.85,1.1);d=A([-x*.4+rn.normal(0,.07),-1. if up else 1.,rn.normal(-.03,.07)]);d/=np.linalg.norm(d);p=HL+A([x,y,z]);bow=A([0,0,-.012]);v,t=tube([p-d*.008,p+d*L_*.25+bow*.2,p+d*L_*.62+bow*.5,p+d*L_],[r,r*.95,r*.55,r*.05],6);return v,t,*one(v,'head' if up else 'jaw')
for x in np.linspace(-.080,.080,17): tl.append(tooth(x+rn.normal(0,.001),True))
for x in np.linspace(-.074,.074,15): tl.append(tooth(x+rn.normal(0,.001),False))
def toothpaint(P,n): p=P-HL;x=p[:,0];k=np.minimum(np.abs(p[:,1]-(yu(x)+.004)),np.abs(p[:,1]-(yl(x)-.004)));q=fbm(p,(200,60,200),3);c=mix(np.tile(C('#cdbb9a'),(len(p),1)),C('#7c5c3c'),q*.8);c=mix(c,C('#4d120e'),sm(.018,.004,k)*.85);return c*(.8+.35*q)[:,None],np.full(len(p),.3),lambda p_:.0005*fbm(p_,(400,90,400),2)
v,t,ji,jw=join(tl);parts.append(Part('teeth',v,t,ji,jw,toothpaint,None,2.0))
# eyes: small discs of light deep in the sockets
ev=[]
for q in(1,-1):
    v,t=tube([HL+A([q*.053,.012,.082]),HL+A([q*.053,.012,.108])],[.0125,.0105],10);ev.append((v*1.,t,*one(v,'head')))
EYE=join(ev)
# ---------------- horns: out to the side, back, and the tips curl up and forward
hp=spline([HL+A(q) for q in((.060,.150,.030),(.125,.225,.010),(.235,.270,-.050),(.355,.280,-.100),(.460,.330,-.095),(.520,.430,-.040),(.505,.540,.030),(.430,.600,.070))],50);hu=np.linspace(0,1,50);hr=.060*(1-hu)**.60*(1-.10*hu)+.0025
v,t=tube(hp,hr*(1+.06*np.maximum(0,np.sin(hu*50*2*math.pi/4.2))*(1-hu*.7)),14);ji,jw=one(v,'head')
def hornu(P): return np.argmin(np.linalg.norm(P[:,None]-hp[None],axis=2),1)/49. if len(P)<=4000 else np.concatenate([hornu(P[i:i+4000]) for i in range(0,len(P),4000)])
def hornpaint(P,n):
    u=hornu(P);q=fbm(P,(60,60,60),4);rr=.5+.5*np.sin(u*49*2*math.pi/4.2+2*fbm(P,14,2));c=mix(np.tile(C('#2b221d'),(len(P),1)),C('#8a7560'),sm(.42,.8,q)*.8);c*=(.45+.75*rr*(1-u*.5)+.25*q)[:,None];c=mix(c,C('#0d0a09'),sm(.72,1,u)*.7);return c,.45+.3*q,lambda p:.0035*(fbm(p,(60,90,60),3))+.003*sm(.8,1,ridge(p,(40,60,40),2))
parts.append(Part('hornL',v,t,ji,jw,hornpaint,None,1.25,True))
# ---------------- brass: beads, chains and bells
Bz=[]
def ballm(p,r,b,n=8,m=6):
    if LOD<1: n,m=max(4,n-2),max(3,m-2)
    v,t=tube([A(p)+A([0,-math.cos(math.pi*i/m)*r,0]) for i in range(m+1)],[max(.0008,math.sin(math.pi*i/m)*r) for i in range(m+1)],n,cap=False);Bz.append((v,t,*one(v,b)))
def bell(p,s,b):
    p=A(p);pr=[(0,.012),(-.012,.030),(-.040,.040),(-.085,.047),(-.115,.062),(-.128,.066),(-.128,.058),(-.09,.030)];v,t=tube([p+A([0,y*s,0]) for y,_ in pr],[r*s for _,r in pr],12 if LOD>=1 else 8);Bz.append((v,t,*one(v,b)));ballm(p+A([0,-.135*s,0]),.020*s,b,6,4);ballm(p+A([0,.012*s,0]),.014*s,b,6,4)
def beads(pts,r,b,n):
    for p in spline(pts,n): ballm(p,r*rn.uniform(.85,1.2),b,6,4)
beads([(-.15,2.36,.02),(-.10,2.22,.15),(0,2.13,.185),(.10,2.22,.15),(.15,2.36,.02)],.0135,'chest',21)
beads([(-.19,2.34,.0),(-.15,2.10,.155),(0,1.93,.185),(.15,2.10,.155),(.19,2.34,.0)],.0165,'chest',25)
beads([(-.17,2.33,.02),(-.14,1.96,.16),(0,1.74,.165),(.14,1.96,.16),(.17,2.33,.02)],.012,'spine',27)
for x,y,z,s,b in((0,2.105,.200,.75,'chest'),(0,1.905,.205,1.05,'chest'),(0,1.715,.185,1.25,'spine'),(-.085,1.985,.195,.62,'chest'),(.085,1.985,.195,.62,'chest')): bell((x,y,z),s,b)
for i in range(18): a=2*math.pi*i/18;ballm((math.sin(a)*.158,1.56+.012*math.cos(a*2),math.cos(a)*.150),.019,'pelvis',7,5)
for a,s in((0,1.5),(32,1.0),(-32,1.0),(70,.85),(-70,.85)):
    a=math.radians(a);x,z=math.sin(a)*.172,math.cos(a)*.166
    for k in range(3): ballm((x*(1+.05*k),1.53-.030*k,z*(1+.05*k)),.009,'pelvis',5,3)
    bell((x*1.14,1.43,z*1.14),s,'pelvis')
for i in(0,2):
    for sd,q in(('L',1),('R',-1)):
        b='bell'+sd+str(i);p=BN[IX[b]][2]
        for k in range(9): ballm(p+A([0,-.032*k-.01,0]),.0085,b,5,3)
        bell(p+A([0,-.31,0]),1.15,b)
def brasspaint(P,n): q=fbm(P,(60,60,60),4);c=mix(np.tile(BRASS,(len(P),1)),C('#3a2712'),sm(.35,.7,q)*.8);c=mix(c,C('#4d6a58'),sm(.66,.8,fbm(P,40,3,4.))*.3);return c*(.6+.8*q)[:,None],.36+.3*q,lambda p:.0012*fbm(p,160,3)
v,t,ji,jw=join(Bz);parts.append(Part('brass',v,t,ji,jw,brasspaint,None,1.2));print('brass',len(t))
# ---------------- robe: black folds from the waist, thins out below (the shader turns the end into smoke)
def robef(P):
    x,y,z=P[:,0],P[:,1],P[:,2];u=np.clip((1.60-y)/1.5,0,1);r=.150+.15*u+.17*u*u;an=np.arctan2(x,z);f=.030*u+.006;w=f*np.sin(an*9+4*fbm(np.stack([np.cos(an),np.sin(an),y*1.6],1),1.6,2))+f*.55*np.sin(an*17+y*5);d=(np.hypot(x/1.08,z)-r-w)*.62
    tp=y-1.60;bt=(.10+.42*fbm(np.stack([np.cos(an)*3,np.sin(an)*3,y*0],1),1.7,2))-y;return np.maximum(np.maximum(d,tp),bt*.6)
def robepaint(P,n): q=fbm(P,(46,10,46),4);c=mix(np.tile(C('#1b1819'),(len(P),1)),C('#070607'),sm(.35,.7,q));c=mix(c,C('#3a3436'),sm(.80,.97,ridge(P,(30,5,30),2))*.45);c=mix(c,RED*.5,sm(.60,.74,fbm(P,(6,3,6),3,7.))*.5);return c*(.7+.7*q)[:,None],.88+.08*q,lambda p:.004*fbm(p,(120,26,120),3)
v,t=mesh(robef,(-.62,.05,-.58),(.62,1.62,.58),.0145,6500);sg=[(IX['pelvis'],(0,1.62,0),(0,1.40,0),1),(IX['tail0'],(0,1.22,0),(0,1.0,0),1),(IX['tail1'],(0,.88,0),(0,.66,0),1),(IX['tail2'],(0,.54,0),(0,.34,0),1),(IX['tail3'],(0,.22,0),(0,-.1,0),1)]
ji,jw=skin(v*[0,1,0],sg,.16);parts.append(Part('robe',v,t,ji,jw,robepaint,robef,.75));print('robe',len(t))
# ---------------- rags: long torn strips, red ones on top of black ones
RG=[[],[]]
def strip(i,da,w,L_,red,lift,sd):
    r=np.random.default_rng(sd);n=15;m=5;a0=CL[i]+da;V=[];N_=[]
    us=np.linspace(0,1,n)
    for u in us:
        c=clp(a0+6*math.sin(u*5+sd),u*L_)+A([0,.0,0]);an=math.radians(a0);ou=A([math.sin(an),0,math.cos(an)]);sdv=A([math.cos(an),0,-math.sin(an)]);ww=w*(1+.5*u-.25*u*u)
        for k in range(m): s=k/(m-1)*2-1;V.append(c+ou*(lift+.030*math.sin(s*5+u*7+sd)*(.3+u))+sdv*s*ww/2);N_.append(ou+sdv*.5*math.cos(s*5+u*7+sd)+A([0,.25,0]))
    V=A(V);N_=A(N_);N_/=np.linalg.norm(N_,axis=1,keepdims=True)
    # torn into three tails, holes on the way
    cut=[r.uniform(.45,.62),r.uniform(.5,.7)];end=[r.uniform(.80,.95),1.,r.uniform(.78,.96),r.uniform(.82,1.)];T=[]
    for j in range(n-1):
        for k in range(m-1):
            u=us[j];g=end[k]
            if u>g-.05: continue
            if k==1 and u>cut[0]+.12: continue
            if r.random()<.05 and u>.3: continue
            p=j*m+k;T+=[(p,p+m,p+1),(p+1,p+m,p+m+1)]
    T=A(T,np.int32);e=.004;F_=V+N_*e;Bk=V-N_*e;q=len(V);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);T=T if (fn*N_[T[:,0]]).sum()>0 else T[:,::-1]
    v=np.concatenate([F_,Bk]).astype(np.float32);t=np.concatenate([T,T[:,::-1]+q]).astype(np.int32);us_=np.r_[np.repeat(us,m),np.repeat(us,m)]*L_;o=np.zeros((len(v),NB));a=sm(.18,.50,us_);b=sm(.52,.86,us_);tp=sm(.10,.0,us_);o[:,IX['rag%da'%i]]=(1-a)*(1-tp);o[:,IX['pelvis']]=tp;o[:,IX['rag%db'%i]]=a*(1-b);o[:,IX['rag%dc'%i]]=a*b
    us2,iv=np.unique(t,return_inverse=True);v=v[us2];o=o[us2];RG[red].append((v,iv.reshape(-1,3).astype(np.int32),*top4(o)))
for i in range(8):
    strip(i,0,.17,1.0 if i in(0,7,3,4) else .92,1 if i in(0,2,5,7) else 0,.030,20+i);strip(i,19,.20,.95,0,.012,40+i);strip(i,-17,.13,.80,1 if i in(1,3,6) else 0,.042,60+i)
def ragpaint(red):
    def f(P,n): q=fbm(P,(50,9,50),4);k=fbm(P,(16,5,16),3,3.);a=C('#8a161d') if red else C('#262122');b=C('#30070a') if red else C('#0a0809');c=mix(np.tile(a,(len(P),1)),b,sm(.30,.72,q*.6+k*.4));c=mix(c,C('#0c0607'),sm(1.0,.45,P[:,1])*.55);return c*(.7+.6*q)[:,None],.86+.08*q,lambda p:.003*fbm(p,(170,30,170),3)
    return f
for r in(0,1): v,t,ji,jw=join(RG[r]);parts.append(Part('rag%d'%r,v,t,ji,jw,ragpaint(r),None,.8));print('rags',len(t))
unwrap(parts,TEX);print('bake');CO,RO,NO,EM=bake(parts,TEX)
# ---------------- put together: the arm eight times from the same picture
o=dict(v=[],n=[],uv=[],t=[],ji=[],jw=[]);n=0
def add(v,nn,uv,t,ji,jw):
    global n
    o['v'].append(v.astype(np.float32));o['n'].append(nn);o['uv'].append(uv);o['t'].append(t+n);o['ji'].append(ji);o['jw'].append(jw);n+=len(v)
for p in parts:
    if hasattr(p,'arm'):
        for i in range(4):
            for q in(1,-1): m=A([q,1,1]);add(arm_at(i,q,p.v),(p.n@R_[i].T)*m,p.uv,p.t if q>0 else p.t[:,::-1],(p.ji+ARM[(i,q)]).astype(np.uint8),p.jw)
    else:
        for q in((1,-1) if p.mirror else (1,)): m=A([q,1,1]);add(p.v*m,p.n*m,p.uv,p.t if q>0 else p.t[:,::-1],p.ji,p.jw)
G={k:np.concatenate(x) for k,x in o.items()};print('skin mesh',len(G['v']),len(G['t']))
# ---------------- hair: a black mane down to the waist, a thin beard, rags of fur on the shoulders
hd_=[p for p in parts if p.name=='head'][0];bd=[p for p in parts if p.name=='body'][0];FU=[]
def dens(P,n): p=P-HL;ax=np.abs(p[:,0]);return sm(-.005,-.04,p[:,2]+.10*sm(.10,.16,p[:,1])*0)*sm(-.12,.02,p[:,1])*sm(.150,.135,ax)+sm(.15,.19,p[:,1])*sm(.0,-.03,p[:,2])*.8
def flow(P,n): p=P-HL;s=np.sign(p[:,0]+1e-4);b=sm(.03,-.08,p[:,2]);d=np.stack([s*(.42-.25*b)*sm(0,.05,np.abs(p[:,0])),np.full(len(p),-.75),-.45-.30*b],1);return d+n*.42
hc=lambda P,n:mix(np.tile(C('#231e1e'),(len(P),1)),C('#4a4140'),sm(.5,.75,fbm(P,40,2))*.6)
g=grow(rng,hd_,1500,dens,lambda P,n:.80+.42*sm(.05,-.1,P[:,2]-HL[2])*1.+rng.uniform(-.1,.25,len(P)),flow,hc,lambda P:np.full(len(P),.062),7,3.4,.38,.12,.6,.25);FU.append(g)
g['v'][:,2]=np.where((np.abs(g['v'][:,0])<.30)&(g['v'][:,1]<2.5)&(g['v'][:,1]>1.55)&(g['v'][:,2]<.10)&(g['v'][:,2]>-.24),-.24-.05*rng.random(len(g['v'])),g['v'][:,2]).astype(np.float32)
ss_=[(IX['head'],(0,2.80,.06),(0,2.70,.02),1.5),(IX['hairB0'],(0,2.62,-.12),(0,2.30,-.24),1.3),(IX['hairB1'],(0,2.16,-.26),(0,1.86,-.29),1.3),(IX['hairB2'],(0,1.70,-.29),(0,1.30,-.30),1.4)]
for sd,q in(('L',1),('R',-1)): ss_+=[(IX['hair'+sd+'0'],(q*.17,2.58,.03),(q*.24,2.28,.08),1.),(IX['hair'+sd+'1'],(q*.25,2.12,.10),(q*.28,1.60,.10),1.2)]
g['ji'],g['jw']=skin(g['v'].astype(float),ss_,.10)
FU.append(grow(rng,hd_,46,lambda P,n:sm(-.225,-.25,P[:,1]-HL[1]),lambda P,n:np.full(len(P),.24),lambda P,n:np.tile(A([0,-1.,.25]),(len(P),1)),hc,lambda P:np.full(len(P),.036),4,.5,.2))
FU.append(grow(rng,bd,900,lambda P,n:sm(2.12,2.30,P[:,1])*sm(2.46,2.40,P[:,1])*sm(.10,.16,np.abs(P[:,0]))+sm(-.06,-.12,P[:,2])*sm(1.7,1.9,P[:,1])*.7,lambda P,n:.20+.14*rng.random(len(P)),lambda P,n:np.stack([np.sign(P[:,0])*.35,np.full(len(P),-1.),np.zeros(len(P))-.1],1)+n*.35,hc,lambda P:np.full(len(P),.055),4,.6,.3))
gs=coat(FU);al,br=strands(512 if TEX>1024 else 256,4,3)
if __name__=='__main__':
    v,t,ji,jw=EYE;E=dict(v=v,n=vnorm(v,t),uv=np.zeros((len(v),2),np.float32),t=t,ji=ji,jw=jw)
    X=GLB();tc=X.tex(img(CO,q=86));tr=X.tex(img(np.stack([np.ones_like(RO),RO,np.zeros_like(RO)],-1),q=76));tn=X.tex(img(NO*.5+.5,q=84));tf_=X.tex(img(np.stack([br,br,br,al],-1),q=88))
    sk={'pbrMetallicRoughness':{'baseColorTexture':{'index':tc},'metallicRoughnessTexture':{'index':tr},'metallicFactor':0},'normalTexture':{'index':tn}}
    X.mt=[{'name':'geerate_skin',**sk},{'name':'geerate_hair','doubleSided':True,'alphaMode':'MASK','alphaCutoff':.42,'pbrMetallicRoughness':{'baseColorTexture':{'index':tf_},'metallicFactor':0,'roughnessFactor':.8}}]
    X.save(os.environ.get('OUT','geerate.glb'),[('geerate_body',X.prim(G,0)),('geerate_hair',X.prim(gs,1)),('geerate_eyes',X.prim(E,0))],BN,{'height':3.3,'joints':[b[0] for b in BN]},'Geerate')
