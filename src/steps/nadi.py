import sys; sys.argv=[sys.argv[0]]
exec(open('/home/claude/bl/landmarks.py').read().split("if __name__=='__main__':")[0])
import os, random
from dtext import dtext, stand
# Gomti side of Husainabad after the user's Street View pictures: the red New Pakka Pul, the river road, Kudiya Ghat with its
# domes in the water, old wooden boats, the pink Kudiya Ghat gate at the tiraha, kiosks, orange temple, museum.
STN='#d9cdb6'; REDB,REDD,CRM='#b8352c','#8f2620','#ecd9a6'; IRN='#26272a'
OX,OZ=-1650,-2180
P=lambda x,z:(x-OX,-(z-OZ))
SOL=[]
def sol(pts,h,**k): SOL.append([[round(c,2) for p in pts for c in p],h])      # world points
def solm(m,x0,x1,y0,y1,h):   # rectangle in the model's current frame -> world
    q=[]
    for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1)): v=m.X@np.array([x,y,0,1]); q.append((v[0]+OX,OZ-v[1]))
    sol(q,h)
E_=[(e[2],e[3],[(e[6][k],e[6][k+1]) for k in range(0,len(e[6]),2)]) for e in json.load(open('/home/claude/game/data/city.json'))['edges']]
def pd(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1))); return math.hypot(a[0]+dx*t-p[0],a[1]+dy*t-p[1])
E_=[e for e in E_ if any(-2100<x<-1300 and -2650<z<-1950 for x,z in e[2])]
def free(x,z,mg): return all(pd((x,z),a,b)>w/2+mg for w,n,Q in E_ for a,b in zip(Q,Q[1:]))
# ---------------------------------------------------------------- the bridge (own frame: x along it from the south bank, y left)
BO=(-1760,-2166); BD=(.589,-.808)
def bridge(m):
    S0,S1=33,254; W_=7.4; n=int((S1-S0)/3.25)
    m.box((S0+S1)/2,0,-.62,S1-S0,2*W_+1.6,.68,'#ffffff',0,21)
    for i in range(int((S1-S0)/7)): m.box(S0+3+i*7,0,.061,3,.14,.01,'#ece8da',0,ST)
    for s in (-1,1):
        m.box((S0+S1)/2,s*5.95,.061,S1-S0,.13,.01,'#ece8da',0,ST)
        m.box((S0+S1)/2,s*(W_+.95),-.95,S1-S0,.5,1.05,REDD,0,PL); m.box((S0+S1)/2,s*(W_+1.05),-.35,S1-S0,.75,.16,CRM,0,PL)
        # jersey wall in black and white
        k=round((S1-S0)/1.7)
        for i in range(k):
            a,b=S0+i*(S1-S0)/k,S0+(i+1)*(S1-S0)/k; c='#e9e5da' if i%2 else '#1f1f21'; V=[]
            for x in (a,b):
                for (y,z) in ((-.34,.05),(-.32,.2),(-.12,.45),(-.1,.88),(.12,.88),(.16,.05)): V.append((x,s*(6.75+y) if s>0 else -(6.75+y),z))
            f=[(q,q+1,q+7,q+6) for q in range(5)]; m.add(V,f if s<0 else [t[::-1] for t in f],c,.03,ST)
        # railing: square posts with cream bell caps and three red rails
        for i in range(n+1):
            x=S0+i*(S1-S0)/n; y=s*(W_+.75); m.box(x,y,.05,.42,.42,1.22,REDB,0,PL); m.lathe(x,y,1.27,[(.36,0),(.36,.09),(.25,.13),(.24,.3),(.17,.45),(.001,.53)],CRM,10,0,PL)
        for z in (.3,.66,1.0): m.box((S0+S1)/2,s*(W_+.75),z,S1-S0,.17,.19,REDB,0,PL)
        m.tube((S0,s*(W_+.42),.8),(S1,s*(W_+.42),.8),.07,'#4a4b4d',6,.3,WH)
        # little red pavilions on brackets
        for x in (S0+1.8,S0+56,S0+110,S0+164,S1-1.8):
            y=s*(W_+2.0); m.box(x,y,-.7,3.4,2.8,.76,REDD,0,PL)
            for dx in (-1.3,1.3):
                for dy in (-1.0,1.0): m.box(x+dx,y+dy,.05,.36,.36,2.75,REDB,0,PL)
            m.box(x,y,2.8,4.0,3.3,.22,REDB,0,PL); m.box(x,y,3.02,3.3,2.6,.35,REDD,0,PL); m.box(x,y,3.37,3.6,2.9,.12,CRM,0,PL); m.lathe(x,y,3.49,[(.95,0),(1.0,.2),(.8,.55),(.4,.8),(.12,.92),(.001,1.25)],CRM,12,0,PL)
            for dy in (-1.2,1.2): m.box(x,y+dy,.55,2.4,.14,.16,REDB,0,PL); m.box(x,y+dy,.95,2.4,.14,.16,REDB,0,PL)
    # piers and concrete arches underneath
    pr=[S0+4+i*(S1-S0-8)/8 for i in range(9)]
    for x in pr:
        m.box(x,0,-4.2,2.2,2*W_+.6,3.5,'#a39c8d',0,ST)
        for s in (-1,1): m.lathe(x,s*(W_+.3),-4.2,[(1.1,0),(1.1,3.0),(.6,3.4),(.001,3.5)],'#a39c8d',8,0,ST)
    for a,b in zip(pr,pr[1:]):
        for y in (-W_,-2.6,2.6,W_):
            A=[(a+1.1+(b-a-2.2)*t,-3.3+2.45*math.sin(math.pi*t)**.62) for t in np.linspace(0,1,11)]
            for (x0,z0),(x1,z1) in zip(A,A[1:]):
                m.add([(x0,y-.35,z0),(x1,y-.35,z1),(x1,y+.35,z1),(x0,y+.35,z0),(x0,y-.35,z0+.5),(x1,y-.35,z1+.5),(x1,y+.35,z1+.5),(x0,y+.35,z0+.5)],[(0,1,5,4),(2,3,7,6),(3,2,1,0),(4,5,6,7)],'#b9b1a1',0,ST)
            for i in (2,3,7,8): x0,z0=A[i]; m.box(x0,y,z0+.4,.35,.5,max(.05,-.6-z0-.4),'#b9b1a1',0,ST)
BSOL=[]
def bsol():
    f=lambda x,y:(BO[0]+x*BD[0]+y*-.808,BO[1]+x*BD[1]+y*-.589); L=[]
    for s in (-1,1):
        for i in range(12): a,b=33+i*18.42,33+(i+1)*18.42; L.append([[round(c,2) for p in ((a,s*6.42),(b,s*6.42),(b,s*8.4),(a,s*8.4)) for c in f(*p)],1.3])
    return L
# ---------------------------------------------------------------- river side
def lerp2(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def walk(Q,step):
    out=[]; 
    for a,b in zip(Q,Q[1:]):
        L=math.dist(a,b); n=max(1,round(L/step)); out+=[lerp2(a,b,i/n) for i in range(n)]
    return out+[Q[-1]]
SOU=[(-1873,-2185),(-1845,-2179),(-1770,-2150),(-1725,-2131),(-1694,-2123),(-1652,-2119),(-1607,-2123),(-1543,-2131),(-1491,-2123),(-1477,-2114),(-1453,-2090),(-1412,-2041)]
NOR=[(-1873,-2195),(-1810,-2175),(-1767,-2157),(-1742,-2145),(-1708,-2134),(-1642,-2128),(-1609,-2131),(-1565,-2138),(-1525,-2140),(-1502,-2134),(-1476,-2123),(-1459,-2110),(-1425,-2072),(-1408,-2058)]
def near_on(p,Q):
    best=None
    for a,b in zip(Q,Q[1:]):
        dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy))); q=(a[0]+dx*t,a[1]+dy*t); d=math.dist(p,q)
        if best is None or d<best[0]: best=(d,q,math.atan2(-(b[1]-a[1]),b[0]-a[0]))
    return best
def off(Q,d):  # offset polyline to its left (+) in world x,z seen from above with north up
    out=[]
    for i,p in enumerate(Q):
        a=Q[max(0,i-1)]; b=Q[min(len(Q)-1,i+1)]; dx,dz=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dz) or 1; out.append((p[0]+dz/L*d,p[1]-dx/L*d))
    return out
def zigzag(m,L):   # folding barrier, x from 0 to L
    n=max(1,round(L/.6)); s=L/n
    for i in range(n):
        c1,c2=('#c23a2c','#1f2f63') if i%4 else ('#f39a1e','#1f2f63')
        m.tube((i*s,0,.75),((i+1)*s,0,1.3 if i%2==0 else .75),.03,c1,4,.2,WH) if 0 else None
        zz=(.72,1.28) if i%2==0 else (1.28,.72); m.tube((i*s,0,zz[0]),((i+1)*s,0,zz[1]),.032,c1,4,.2,WH); zz=(.72,.2) if i%2==0 else (.2,.72); m.tube((i*s,0,zz[0]),((i+1)*s,0,zz[1]),.032,c2,4,.2,WH)
        if i%7==0: x=i*s; m.box(x,0,0,.1,.1,1.45,'#8f2620',.1,WH); m.box(x,0,0,.5,.6,.06,'#8f2620',.1,WH)
def chhatri8(m,r,h,c='#e3b79a',c2='#f1d3b8'):   # eight pillared dome on a plinth, for the ghat
    m.lathe(0,0,-4.2,[(r*1.75,0),(r*1.75,4.3),(r*1.5,4.35),(r*1.5,4.9),(.001,4.9)],c,8,0,PL,0,False)
    for k in range(8):
        a=k*math.pi/4+math.pi/8; x,y=r*1.12*math.cos(a),r*1.12*math.sin(a); m.lathe(x,y,.7,[(.24,0),(.24,.25),(.15,.35),(.13,h-.5),(.24,h-.2),(.24,h)],c2,8,0,PL)
        b=a+math.pi/4; q=(r*1.12*math.cos(b),r*1.12*math.sin(b)); L=math.dist((x,y),q); m.push((x,y,0),math.atan2(q[1]-y,q[0]-x)); A=arch(L-.3,.85,'cusp',4)
        V=[(L/2+u,-.1,.7+h-.75+v) for u,v in A]+[(L/2+u,-.1,.7+h+.25) for u,v in A]; kk=len(A); m.add(V,[(i,i+1,kk+i+1,kk+i) for i in range(kk-1)]+[(kk+i,kk+i+1,i+1,i) for i in range(kk-1)],c2,0,PL)
        m.box(L/2,0,.95,L-.3,.1,.1,c2,0,PL) if k%2 else None; m.pop()
    m.lathe(0,0,.7+h+.2,[(r*1.2,0),(r*1.62,-.12),(r*1.66,0),(r*1.25,.2),(r*1.2,.55),(r*1.1,.6)],c2,16,0,PL)
    m.lathe(0,0,.7+h+.8,[(r*1.02,0),(r*1.14,r*.3),(r*1.12,r*.6),(r*.92,r*.98),(r*.55,r*1.3),(r*.2,r*1.5),(.001,r*1.56)],c,20,0,PL,.02); m.lathe(0,0,.7+h+.8+r*1.5,[(.12,0),(.2,.15),(.07,.35),(.12,.5),(.001,.95)],'#d9a441',8,.5,WH)
def boat(m,L,col,trim,canopy=False,seed=0):   # old wooden country boat, high at both ends
    n=12; V=[]
    for i in range(n+1):
        t=i/n*2-1; w=L*.13*(1-abs(t)**2.6)+.05; z=.35+1.25*abs(t)**3.2; b=-.35+1.0*abs(t)**4; V+=[(t*L/2,-w,z),(t*L/2,-w*.62,b),(t*L/2,w*.62,b),(t*L/2,w,z),(t*L/2,-w*.86,z-.02),(t*L/2,-w*.5,b+.18),(t*L/2,w*.5,b+.18),(t*L/2,w*.86,z-.02)]
    F=[];G=[]
    for i in range(n):
        o,p=i*8,(i+1)*8
        F+=[(o+1,p+1,p,o),(o+3,p+3,p+2,o+2),(o+2,p+2,p+1,o+1)]; G+=[(o+4,p+4,p+5,o+5),(o+5,p+5,p+6,o+6),(o+6,p+6,p+7,o+7)]
    m.add(V,F,col,0,WD); m.add(V,G,'#b08a5e',0,WD); m.add(V,[(o:=i*8,o+8,o+12,o+4) for i in range(n)]+[(i*8+7,i*8+15,i*8+11,i*8+3) for i in range(n)],trim,0,WD)
    for x in (-L*.24,-L*.06,L*.12,L*.28): m.box(x,0,.18,.32,L*.2,.07,'#8a6137',0,WD)
    m.tube((-L*.3,L*.04,.35),(L*.36,-L*.03,.62),.035,'#a98a55',5,0,WD); m.tube((L*.1,L*.11,.3),(L*.02,L*.36,-.25),.03,'#a98a55',4,0,WD)
    if canopy:
        for x in (-L*.16,L*.1):
            for y in (-L*.095,L*.095): m.tube((x,y,.3),(x,y,1.75),.035,'#7a5a34',5,0,WD)
        A=[(L*.105*math.cos(a),1.7+.5*math.sin(a)) for a in np.linspace(math.pi,0,8)]; v=[(-L*.2,y,z) for y,z in A]+[(L*.14,y,z) for y,z in A]; m.add(v,[(i,i+1,i+9,i+8) for i in range(7)]+[(i+8,i+9,i+1,i) for i in range(7)],['#c9a25a','#b5463a','#3d7a8c'][seed%3],0,WD)
def nadi(m):
    rn=random.Random(9); PW=lambda x,z,rz=0:m.push((*P(x,z),0),rz)
    # ---- divider of the river road: stretches of jersey wall, police stands and folding barriers ----
    M=[]
    for p in walk(NOR,2.0):
        d,q,a=near_on(p,SOU)
        if 7.9<d<17 and -1862<p[0]<-1424: M.append((((p[0]+q[0])/2,(p[1]+q[1])/2),d))
    i=0
    while i<len(M)-1:
        (a,da),(b,db)=M[i],M[i+1]; c=lerp2(a,b,.5)
        if math.dist(c,(-1763,-2154))<17 or math.dist(c,(-1608,-2127))<11 or math.dist(a,b)>4 or not all(pd(c,u,v)>w/2-.6 for w,n,Q in E_ for u,v in zip(Q,Q[1:])): i+=1; continue
        L=math.dist(a,b); ang=math.atan2(-(b[1]-a[1]),b[0]-a[0]); PW(*a,ang); k=(i//9)%4
        if k==2: zigzag(m,L); solm(m,0,L,-.15,.15,1.3)
        elif k in (0,1):
            for e in range(2): 
                col='#e9e5da' if (i+e)%2 else '#1f1f21'; x0,x1=e*L/2,(e+1)*L/2; V=[(x,y,z) for x in (x0,x1) for (y,z) in ((-.3,0),(-.28,.14),(-.12,.42),(-.1,.84),(.1,.84),(.12,.42),(.28,.14),(.3,0))]; m.add(V,[(q,q+1,q+9,q+8) for q in range(7)],col,.03,ST)
            solm(m,0,L,-.3,.3,.85)
        else:
            if i%9<8: m.push((L/2,0,0),0); stand(m,w=1.75,both=i%2==0); m.pop(); solm(m,0,L,-.25,.25,1.3)
        m.pop(); i+=1
    # ---- black and white parapets on both outer sides ----
    for Q,s in ((NOR,1),(SOU,-1)):
        W=walk(off(Q,s*7.4),1.8); k=0
        for a,b in zip(W,W[1:]):
            c=lerp2(a,b,.5); k+=1
            if not(free(*a,1.4) and free(*b,1.4)) or a[0]<-1866 or a[0]>-1428 or math.dist(a,b)>4: continue
            L=math.dist(a,b); PW(*a,math.atan2(-(b[1]-a[1]),b[0]-a[0])); m.box(L/2,0,0,L+.02,.34,.8,'#e9e5da' if k%2 else '#232325',0,ST); m.box(L/2,0,.8,L+.02,.44,.09,'#cfc9ba',0,ST)
            if k%2: solm(m,0,L*2,-.22,.22,.9)
            m.pop()
    # ---- mouth of the bridge: stands, folding barrier with openings, yellow hazard signs ----
    ba=math.atan2(.808,.589)
    m.push((*P(*BO),0),ba)
    for s in (-1,1):
        m.push((22,s*9.2,0),math.pi/2); stand(m); solm(m,-1.2,1.2,-.3,.3,1.3); m.pop()
        m.push((26,s*8.6-1.6,0),math.pi/2) if 0 else None
        m.tube((30,s*8.8,0),(30,s*8.8,2.6),.05,'#777b7f',6,.3,WH); m.push((29.9,s*8.8,2.35),-math.pi/2); m.add([(0,-.03,-.45),(.45,-.03,0),(0,-.03,.45),(-.45,-.03,0)],[(0,1,2,3),(3,2,1,0)],'#f1b51c',.2,WH); m.pop()
        # black and white wing walls lead onto the bridge
        for i in range(9): m.box(16.5+i*1.9,s*(10.4-i*.36),0,1.9,.34,.85,'#e9e5da' if i%2 else '#232325',0,ST)
        solm(m,15.5,33,min(s*10.6,s*7.4),max(s*10.6,s*7.4),.9) if 0 else [solm(m,15.5+i*3.8,19.4+i*3.8,s*(10.4-i*.72)-.3,s*(10.4-i*.72)+.3,.9) for i in range(5)]
    m.pop()
    # ---- Kudiya Ghat: steps down to the water, domed chhatris standing in the river, a small temple, jetties ----
    B=[(-1752,-2204),(-1783,-2267),(-1777,-2307),(-1789,-2325)]
    for (a,b) in zip(B[1:],B[2:]):
        L=math.dist(a,b); PW(*a,math.atan2(-(b[1]-a[1]),b[0]-a[0]))
        for k in range(7): m.box(L/2,-.45-k*.9,-4.2,L+1,.9,4.2-.42*k-.02,'#c9a184' if k%2 else '#d8b498',0,ST)
        m.box(L/2,3.2,-.1,L+1,7.2,.16,'#d8b498',0,PV); m.pop()
    for (x,z,r,h) in ((-1764,-2262,2.3,3.2),(-1759,-2281,2.9,3.7),(-1762,-2301,2.3,3.2),(-1771,-2321,2.0,2.9)): PW(x,z,.2); chhatri8(m,r,h); m.pop()
    PW(-1795,-2286,0)   # temple: porch, cell, stepped spire
    m.box(0,0,0,9,7,.9,'#e0c3a2',0,ST)
    for k in range(3): m.box(5-.3+k*.4,0,0,.4,3,.7-k*.24,'#e9d3b4',0,ST)
    m.push((-1.4,0,.9)); block(m,rect(4.4,4.4),0,[(3.4,.42,.66,'cusp',.1)],'#f3ddc4',PL,bw=4.4,trim='#d9603a',back='#3a2418')
    for k,(w,z) in enumerate(((4.7,3.4),(3.9,4.1),(3.2,4.8),(2.5,5.5),(1.8,6.2),(1.15,6.9))): m.box(0,0,z,w,w,.75,'#f3ddc4' if k%2 else '#eab08a',0,PL)
    m.lathe(0,0,7.6,[(.75,0),(.85,.2),(.6,.45),(.2,.6),(.14,.8),(.25,.95),(.05,1.2),(.001,1.7)],'#d9a441',12,.5,WH); m.tube((0,0,8.8),(0,0,11),.03,'#8a6a3a',4,0,WD); m.add([(0,.02,10.9),(1.2,.02,10.55),(0,.02,10.2)],[(0,1,2),(2,1,0)],'#f07a1a',.1,WH); m.pop()
    for y in (-1.5,1.5): m.cyl(3.2,y,.9,.2,.18,2.5,'#d9603a',8,0,PL)
    m.box(1.9,0,3.4,3.4,4,.2,'#f3ddc4',0,PL); m.pop(); sol([(-1799.5,-2282.5),(-1790.5,-2282.5),(-1790.5,-2289.5),(-1799.5,-2289.5)],4)
    for (x,z,a,L) in ((-1776,-2272,-.05,14),(-1776,-2296,.12,12)):
        PW(x,z,a); m.box(L/2,0,-2.6,L,1.7,.14,'#9a7b52',0,WD)
        for i in range(4):
            for y in (-.75,.75): m.tube((1+i*(L-2)/3,y,-4),(1+i*(L-2)/3,y,-1.7),.09,'#6f5636',5,0,WD)
        m.pop()
    # old country boats, moored and still
    BT=[(-1757,-2271,.3,9.5,1),(-1752,-2292,-.5,8.5,0),(-1766,-2313,1.2,9,1),(-1744,-2262,1.0,8,0),(-1738,-2283,.1,10.5,1),(-1748,-2309,-.2,8,0),(-1731,-2303,.7,9,0),(-1718,-2272,2.2,8.5,1),(-1704,-2330,.4,9.5,0),(-1640,-2240,.9,9,1),(-1622,-2262,-.4,8.5,0),(-1660,-2222,2.0,8,0)]
    for i,(x,z,a,L,c) in enumerate(BT): m.push((*P(x,z),-3.12),a); boat(m,L,['#5b4027','#6d4c2c','#4a5a5e','#7a3b2a'][i%4],['#d9b56a','#c2452f','#e7ddc6','#3f7f8f'][i%4],c,i); m.pop()
    # floating weed near the bank and the lone tree out in the water
    for i in range(46):
        t=rn.random(); a=lerp2((-1750,-2208),(-1779,-2262),t); x,z=a[0]+3+rn.random()**2*22,a[1]+rn.random()*8; r=.8+1.9*rn.random(); X_,Y_=P(x,z); w1,w2=rn.random()*6,rn.random()*6; m.add([(X_+r*(1+.22*math.sin(2*a+w1)+.12*math.sin(3*a+w2))*1.35*math.cos(a),Y_+r*(1+.22*math.sin(2*a+w1)+.12*math.sin(3*a+w2))*math.sin(a),-3.12+.015*(i%5)) for a in np.arange(14)*math.pi/7],[tuple(range(14))],'#e6f5b0',0,GR)
    x,z=P(-1722,-2322); m.tube((x,z,-4),(x+.4,z,1.2),.28,'#6b553c',7,0,WD)
    for k in range(15): a=k*2.4; r=2.6*math.sqrt(k/15); q=1.3+1.1*rn.random(); m.lathe(x+r*math.cos(a),z+r*math.sin(a),.2+2.6*(1-(r/3)**2)*rn.random(),[(.001,0),(q*.8,q*.3),(q,q*.8),(q*.6,q*1.35),(.001,q*1.55)],'#eef7c8',7,0,GR)
    # ---- tiraha at Kudiya Ghat: round planter, mast, pink gate with chhatris ----
    cx,cz=-1882,-2190; PW(cx,cz,0); R=4.5; n=22
    for i in range(n): a=(i+.5)*2*math.pi/n; m.push((R*math.cos(a),R*math.sin(a),0),a+math.pi/2); m.box(0,0,0,2*R*math.pi/n*1.03,.4,.95,'#e9e5da' if i%2 else '#1f1f21',0,ST); m.pop()
    m.add([(R*.97*math.cos(a),R*.97*math.sin(a),.85) for a in np.arange(20)*math.pi/10],[tuple(range(20))],'#ffffff',0,GR)
    for i in range(24): a=i*2.4; r=3.5*math.sqrt(i/24); q=.55+.4*rn.random(); m.lathe(r*math.cos(a),r*math.sin(a),.8,[(q*.6,0),(q,q*.7),(q*.8,q*1.4),(.001,q*1.8)],'#ffffff',7,0,GR)
    m.lathe(0,0,.8,[(.3,0),(.2,1),(.13,15)],'#a9adb0',8,.3,WH); m.lathe(0,0,15.6,[(1.0,0),(1.0,.3),(.2,.5)],'#a9adb0',10,.3,WH)
    m.pop(); sol([(cx+R*1.03*math.cos(a),cz+R*1.03*math.sin(a)) for a in np.arange(14)*math.pi/7],1.2)
    PW(-1861,-2217,math.atan2(-( -2190+2217),(-1884+1861))+math.pi/2)   # front (-y) looks to the planter
    pk,pk2='#ecc3b4','#f6dccd'
    for s in (-1,1):
        m.box(s*5.4,0,0,3,3.6,8.6,pk,0,PL); m.box(s*5.4,-1.85,.6,2.2,.12,3.6,pk2,0,PL); m.box(s*5.4,-1.85,4.8,2.2,.12,2.6,pk2,0,PL)
        m.push((s*9.4,0,0)); block(m,rect(4.2,3.8),0,[(3.5,.4,.72,'cusp',0),(2.9,.45,.5,'rect',.8)],pk,PL,bw=4.2,trim=pk2,back='#8c6557'); m.box(0,0,6.3,5,4.6,.2,pk2,0,PL); chhatri(m,0,0,6.5,1.25,pk2,PL,2.2,8,'#c98f7c'); m.pop()
        solm(m,min(s*3.9,s*11.6),max(s*3.9,s*11.6),-1.95,1.95,8)
    A=arch(7.8,2.6,'seg',7); 
    for y,fl in ((-1.8,0),(1.8,1)):
        V=[(u,y,4.4+v) for u,v in A]+[(u,y,8.6) for u,v in A]; k=len(A); f=[(i,i+1,k+i+1,k+i) for i in range(k-1)]; m.add(V,f if not fl else [q[::-1] for q in f],pk,0,PL)
    V=[(u,y,4.4+v) for y in (-1.8,1.8) for u,v in A]; k=len(A); m.add(V,[(i,k+i,k+i+1,i+1) for i in range(k-1)],pk2,0,PL)
    m.box(0,0,8.6,14.4,4.4,.3,pk2,0,PL); merlons(m,-7,7,-2.0,8.9,pk2,PL,.9,.8,.2); merlons(m,-7,7,1.8,8.9,pk2,PL,.9,.8,.2)
    for x in (-2.4,-.8,.8,2.4):
        for y in (-1,1): m.cyl(x,y,8.9,.16,.14,1.7,pk2,8,0,PL)
    A=[(3.5*math.cos(a),.1+1.35*math.sin(a)) for a in np.linspace(math.pi,0,10)]; V=[(u,y,10.5+v) for y in (-1.7,1.7) for u,v in A]; m.add(V,[(i,i+1,i+11,i+10) for i in range(9)]+[(i+10,i+11,i+1,i) for i in range(9)],'#c98f7c',0,PL)
    m.box(0,-1.95,7.1,6.4,.16,1.15,'#1f7f86',.1,WH); dtext(m,'कुड़िया घाट',0,7.68,.8,'#fff3cf',-2.05); m.box(0,-2.02,7.12,6.2,.03,.05,'#f1d9a0',.1,WH); m.box(0,-2.02,8.16,6.2,.03,.05,'#f1d9a0',.1,WH); m.pop()
    # signs on the tiraha
    def board(x,z,a,rows,w=5.2):
        PW(x,z,a)
        for s in (-w*.36,w*.36): m.tube((s,.1,0),(s,.1,4.4),.08,'#8c9196',6,.3,WH)
        m.box(0,0,2.8,w,.12,1.75,'#0f7a45',.15,WH); m.box(0,-.065,2.88,w-.16,.02,.05,'#ffffff',.2,WH); m.box(0,-.065,4.42,w-.16,.02,.05,'#ffffff',.2,WH)
        for i,(t,sz) in enumerate(rows): dtext(m,t,0,4.08-i*.72,sz,'#ffffff',-.08)
        m.pop(); solm_=None
    board(-1899,-2196,-math.pi/2-.2,[('प्रेरणा स्थल ↑',.52),('घंटा घर ←',.46)]) if 0 else board(-1899.5,-2203,1.25,[('PRERNA STHAL',.5),('Kudiya Ghat',.42)]); board(-1893,-2171,2.9,[('RUMI DARWAZA',.5),('Bara Imambara',.42)]); board(-1744,-2163.5,-math.pi/2-.75,[('NAYA PAKKA PUL',.46),('Prerna Sthal',.42)],5.4)
    # ---- museum: long leaning concrete frame that runs down to a brick block ----
    PW(-1988,-2229,math.atan2(-(-2251+2205),18)); cc,cd='#b3aea3','#948f85'   # x runs from the high end (south) to the low end (north)
    H=lambda x:12.5-(x+27)*.155
    for y in (-6,6):
        for x0 in range(-27,27,6):
            x1=x0+6; m.add([(x0,y-.5,H(x0)-1.1),(x1,y-.5,H(x1)-1.1),(x1,y+.5,H(x1)-1.1),(x0,y+.5,H(x0)-1.1),(x0,y-.5,H(x0)),(x1,y-.5,H(x1)),(x1,y+.5,H(x1)),(x0,y+.5,H(x0))],[(0,1,5,4),(2,3,7,6),(4,5,6,7),(3,2,1,0)],cc,0,ST); m.tube((x0,y,2.6),(x0+(0 if x0>-20 else 5),y,H(x0+(0 if x0>-20 else 5))-.6),.42,cc,4,0,ST)
        m.box(0,y,0,54,1.0,2.8,cd,0,ST)
        for x0 in (-27,-21,-15): m.tube((x0+6,y,2.6),(x0,y,H(x0)-.7),.35,cc,4,0,ST)
    m.box(2,0,0,44,9,4.2,'#6d7a82',.2,ST); 
    for x in range(-18,24,6): m.box(x,0,4.2,.5,12,.4,cc,0,ST)
    m.box(34,0,0,16,14,7.2,'#c77a5c',0,BR); m.box(34,0,7.2,16.6,14.6,.4,cc,0,ST); m.pop()
    c,s=18/49.4,-46/49.4; q=[(-1988+u*c-v*s,-2229+u*s+v*c) for u,v in ((-28,-7),(43,-7),(43,7),(-28,7))]; sol(q,12)
    # ---- narrow sett road in front of Kudiya Ghat: footpaths with red kerbs, a row of small shops, paan shop on the corner ----
    KC=[(-1887,-2181),(-1902.5,-2138),(-1916.5,-2100)]; L1=math.dist(KC[0],KC[1])
    def KW(t,o):   # t along from the tiraha toward Husainabad road, o to the east
        a,b,t0=(KC[0],KC[1],0) if t<L1 else (KC[1],KC[2],L1); L=math.dist(a,b); ux,uz=(b[0]-a[0])/L,(b[1]-a[1])/L; return a[0]+ux*(t-t0)-uz*o*-1,a[1]+uz*(t-t0)+ux*o*-1
    def kang(t): a,b=(KC[0],KC[1]) if t<L1 else (KC[1],KC[2]); return math.atan2(-(b[1]-a[1]),b[0]-a[0])
    # sheet of setts over the old wider surface, then the raised footpaths
    T0,T1=6.5,76.5; ts=[T0+i*(T1-T0)/28 for i in range(29)]
    def strip(o0,o1,z,col,lay,t0=0,t1=28):
        for i in range(t0,t1):
            q=[P(*KW(ts[i],o0)),P(*KW(ts[i+1],o0)),P(*KW(ts[i+1],o1)),P(*KW(ts[i],o1))]; A=sum(q[k][0]*q[(k+1)%4][1]-q[(k+1)%4][0]*q[k][1] for k in range(4)); m.add([(x,y,z) for x,y in q],[(0,1,2,3) if A>0 else (3,2,1,0)],col,0,lay)
    strip(-4.7,4.7,.024,'#ffffff',21)
    for s in (-1,1):
        strip(s*4.6,s*8.6,.15,'#e6c4ac',PV)
        for i in range(56):
            t=T0+(i+.5)*(T1-T0)/56
            for o,h in ((4.55,.2),(8.6,.17)): PW(*KW(t,s*o),kang(t)); m.box(0,0,-.05,(T1-T0)/56+.03,.3,h+.03,'#a8463a' if i%2 or o>5 else '#c9604c',0,ST); m.pop()
        for t in (T0,T1): PW(*KW(t,s*6.6),kang(t)); m.box(0,0,-.05,.3,4.2,.22,'#a8463a',0,ST); m.pop()
    def shop(t,s,w,col,awn,name,kind,d=2.4,h=2.5):
        o=s*(8.9+d/2); PW(*KW(t,o),kang(t)+(0 if s>0 else math.pi))   # model -y is the west side when walking south... settle by test below
        v=m.X@np.array([0,-1,0,0]); c,p=KW(t,o),KW(t,0); 
        if v[0]*(p[0]-c[0])-v[1]*(p[1]-c[1])<0: m.push((0,0,0),math.pi)
        else: m.push((0,0,0),0)
        m.box(0,.05,0,w,d,.3,'#7a7168',0,ST); m.box(0,d/2-.06,.3,w,.12,h-.3,col,0,RF)
        for x in (-w/2+.05,w/2-.05): m.box(x,.1,.3,.1,d-.2,h-.3,col,0,RF)
        m.box(0,0,h,w+.25,d+.2,.1,'#8b9196',0,RF); m.box(0,-d/2+.12,.3,w-.1,.35,.75,col,0,RF); m.box(0,-d/2+.05,1.05,w,.6,.07,'#8a5e35',0,WD)
        m.add([(-w/2-.1,-d/2,h-.02),(w/2+.1,-d/2,h-.02),(w/2+.1,-d/2-1.15,h-.42),(-w/2-.1,-d/2-1.15,h-.42)],[(0,1,2,3),(3,2,1,0)],awn,0,WH)
        n=round(w/.3)
        for i in range(n): m.box(-w/2-.1+(i+.5)*(w+.2)/n,-d/2-1.15,h-.62,(w+.2)/n,.02,.2,awn if i%2 else '#f6efe0',0,WH)
        for x in (-w/2,w/2): m.tube((x,-d/2-1.1,0),(x,-d/2-1.1,h-.42),.03,'#6b6f73',5,.2,WH)
        m.box(0,-d/2-.02,h+.1,w+.1,.1,.72,{'pan':'#0f7a45','chai':'#b3201d','gen':'#1f4f8f','juice':'#d9731c','ph':'#7a2f6b'}.get(kind,'#1f4f8f'),.1,WH); dtext(m,name,0,h+.45,min(.46,w*.17),'#fff3cf',-d/2-.09)
        C5=['#e23b30','#f6c51d','#2f8fe0','#38b257','#ee7a1f','#8a55d6']
        if kind in('pan','gen'):
            for x in [(-w/2+.18+i*(w-.36)/(11 if kind=='pan' else 7)) for i in range(12 if kind=='pan' else 8)]:
                for e in range(7): m.box(x,-d/2-.12,h-.2-e*.135,.1,.03,.12,C5[(int(x*7)+(e//7)*2)%6],.45,WH)
            for i in range(9): m.lathe(-w*.42+i*w*.105,-d/2+.22,1.12,[(.07,0),(.08,.17),(.06,.2),(.065,.25),(.001,.26)],C5[(i*2)%6],7,.5,WH)
        if kind=='pan':   # red cloth, brass pots, a tray of green leaves
            m.box(0,-d/2-.02,1.12,1.3,.42,.03,'#c4221c',0,PL); 
            for i in range(10): a=i*.63; m.lathe(-.2+.16*math.cos(a),-d/2-.02+.1*math.sin(a),1.15+.008*i,[(.001,0),(.1,.01),(.001,.02)],'#3f9a35',6,.2,GR)
            for x in (.2,.36,.52): m.lathe(x,-d/2-.02,1.15,[(.06,0),(.08,.07),(.05,.12),(.06,.14),(.001,.14)],'#d9a441',8,.6,WH)
            m.box(w*.3,d*.1,1.6,.7,.5,.9,'#d8dee2',.3,WH)
        if kind=='chai': m.lathe(-.4,-d/2+.05,1.12,[(.2,0),(.26,.1),(.24,.26),(.1,.32),(.03,.36),(.001,.4)],'#c9ccd0',12,.6,WH); m.box(.4,-d/2+.05,1.12,.6,.4,.3,'#e9e2d0',.3,WH)
        if kind=='juice':
            for i in range(14): m.lathe(-w*.4+(i%7)*w*.13,-d/2-.1+(i//7)*.2,1.12,[(.001,0),(.08,.04),(.09,.09),(.001,.17)],['#ee7a1f','#e23b30','#f6c51d'][i%3],7,.3,WH)
        if kind=='ph':
            for i in range(16): x=-w*.42+(i%8)*w*.12; m.tube((x,-d/2-.1,h-.3),(x,-d/2-.1,h-1.0-.1*(i%2)),.05,['#f08a1c','#f6c51d','#ffffff','#d9402c'][i%4],6,.1,WH)
        solm(m,-w/2,w/2,-d/2-.15,d/2,2.6); m.pop(); m.pop()
    E1=[(12,3.2,'#3f7f8a','#d2452f','चाय नाश्ता','chai'),(17,3.6,'#8d9a9c','#2f77b5','जनरल स्टोर','gen'),(22,3.0,'#a34a34','#e0ad2c','जूस कॉर्नर','juice'),(27.5,3.8,'#5b7f4a','#d2452f','समोसा चाट','chai'),(33,3.2,'#7d6a52','#2f8f5b','फूल माला','ph'),(38.5,3.4,'#4c6f8f','#d9731c','किराना','gen'),(51,3.4,'#8a5a3c','#2f77b5','चश्मा घर','gen'),(56.5,3.2,'#6a8a7a','#d2452f','चाय नाश्ता','chai'),(62,3.4,'#a07a3a','#2f8f5b','बिरयानी','chai')]
    for t,w,c,a,n_,k in E1: shop(t,1,w,c,a,n_,k)
    shop(73,1,4.2,'#2f6f5b','#c4221c','पान भंडार','pan',2.8,2.7)          # the corner shop
    for t,w,c,a,n_,k in ((14,3.2,'#8d9a9c','#e0ad2c','फूल माला','ph'),(19.5,3.4,'#a34a34','#2f77b5','किराना','gen'),(60,3.4,'#4c6f8f','#d2452f','जूस कॉर्नर','juice'),(66,3.2,'#7d6a52','#2f8f5b','चाय नाश्ता','chai')): shop(t,-1,w,c,a,n_,k)
    # green sheet fence behind the shops, iron railing on the tree side
    for i in range(18):
        t=8+i*3.05
        if 42<t<47: continue
        PW(*KW(t+1.5,12.4),kang(t+1.5)); m.box(0,0,0,3.07,.08,2.4,'#3c8f74',0,RF); m.box(-1.5,0,0,.1,.14,2.6,'#2f6f5b',0,WD); solm(m,-1.5,1.5,-.2,.2,2.4); m.pop()
    for i in range(14):
        t=23.5+i*2.4
        if not free(*KW(t+1.2,-9.0),1.5): continue
        PW(*KW(t+1.2,-9.0),kang(t+1.2)); m.box(-1.2,0,.1,.09,.09,1.35,IRN,.3,WH)
        for z in (.45,1.25): m.box(0,0,z,2.4,.05,.05,IRN,.3,WH)
        for k in range(8): m.box(-1.05+k*.3,0,.2,.03,.03,1.1,IRN,.3,WH)
        solm(m,-1.2,1.2,-.12,.12,1.4); m.pop()
    # two light barriers in the middle, lamps on both kerbs come from the game
    PW(*KW(36,0),kang(36)); zigzag(m,3.0); solm(m,0,3,-.15,.15,1.3); m.pop()
    PW(*KW(58,0),kang(58)); stand(m); solm(m,-1.2,1.2,-.3,.3,1.3); m.pop()
    # ---- small orange temple under the tree on the way to Rumi ----
    HU=lambda u_,v_:(-1771-u_*.892+v_*.4519,-2014-u_*.4519-v_*.892); hd=math.atan2(.4519*-1,.892)   # model angle of the road toward Rumi
    PW(*HU(124,24.4),hd); og,oy='#f0761c','#f8b24a'     # x toward Rumi, -y to the road
    m.box(0,0,0,5.2,4.6,.45,'#e9dcc6',0,ST); m.box(0,-2.5,0,2.4,.5,.24,'#e9dcc6',0,ST)
    for x in (-2.1,2.1):
        for y in (-1.8,1.8): m.box(x,y,.45,.42,.42,2.6,og,0,PL)
    m.box(0,1.8,.45,4.2,.2,2.6,oy,0,PL); m.box(-2.1,0,.45,.18,3.4,2.6,og,0,PL); m.box(2.1,0,.45,.18,3.4,2.6,og,0,PL)
    m.box(0,1.0,.45,1.5,.9,.8,'#fbf6ea',0,ST); m.box(0,1.62,1.3,1.5,.08,1.4,'#c8361f',0,PL); m.box(0,1.56,1.42,1.15,.05,1.1,'#f8d36a',.3,WH)
    for x in (-1.9,-1.65,-1.4,1.4,1.65,1.9): m.tube((x,-1.8,.45),(x,-1.8,2.6),.03,'#c8361f',4,.2,WH)
    m.box(0,0,3.05,5.4,4.9,.2,oy,0,PL); m.add([(-2.7,-2.45,3.25),(2.7,-2.45,3.25),(2.7,2.45,3.25),(-2.7,2.45,3.25),(0,0,5.4)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],og,0,PL)
    m.lathe(0,0,5.3,[(.22,0),(.3,.15),(.1,.35),(.001,.7)],'#d9a441',8,.5,WH); m.tube((1.9,1.6,3.2),(1.9,1.6,8.6),.04,'#8a6a3a',5,0,WD); m.add([(1.9,1.6,8.5),(1.9,.2,8.0),(1.9,1.6,7.5)],[(0,1,2),(2,1,0)],'#d3281b',.1,WH)
    m.tube((0,-1.9,2.75),(0,-1.9,3.0),.015,'#8a6a3a',4,0,WD); m.lathe(0,-1.9,2.4,[(.16,0),(.12,.16),(.05,.32),(.001,.36)],'#d9a441',8,.6,WH)
    for x in (-3.4,3.3): m.lathe(x,-1.6,0,[(.26,0),(.34,.45),(.36,.5),(.001,.5)],'#b9583a',9,0,ST); m.lathe(x,-1.6,.5,[(.2,0),(.5,.4),(.4,.9),(.001,1.2)],'#ffffff',8,0,GR)
    solm(m,-2.6,2.6,-2.4,2.4,5); m.pop()
    # maroon wall board and police stands near the yellow house, one at the temple
    PW(*HU(147,22),hd+math.pi if 0 else hd); m.box(0,0,0,6.2,.7,2.3,'#a8382f',0,PL); m.box(0,0,2.3,6.5,.95,.2,'#c96a55',0,PL); m.box(0,-.38,.75,4,.06,1.1,'#231d1a',.2,ST); solm(m,-3.1,3.1,-.4,.4,2.3); m.pop()
    for (u_,v_,r) in ((157,14.2,.12),(153.6,14.6,-.1),(180.5,20.2,1.4),(118,-4.6,0),(141,19.8,.2)):
        if free(*HU(u_,v_),.5): PW(*HU(u_,v_),hd+r); stand(m); solm(m,-1.2,1.2,-.3,.3,1.3); m.pop()
def out(key,fn,x,z,h,extra,floor=.42):
    reset(); m=M(); m.push((0,0,0),0); fn(m); o=m.obj(key); e=export(o,True,floor,45 if key=='nadi' else 50); e['x'],e['z'],e['h']=x,z,h; e.update(extra())
    p='/home/claude/game/data/lm_%s.json'%key; json.dump(e,open(p,'w')); print(key,e['n'],e['t'],len(e.get('sol',[])),os.path.getsize(p)//1024,'KB')
out('pulb',bridge,*BO,math.atan2(.808,.589),lambda:dict(sol=bsol(),lg=1,mat=1))
out('nadi',nadi,OX,OZ,0,lambda:dict(sol=SOL,mat=1))
for p,h in SOL:
    Q=[(p[i],p[i+1]) for i in range(0,len(p),2)]; c=[lerp2(Q[i-1],Q[i],t) for i in range(len(Q)) for t in np.arange(0,1,.1)]
    if h>1 and not all(free(*q,.1) for q in c): print('ON ROAD',h,[(round(a),round(b)) for a,b in Q[:3]])
