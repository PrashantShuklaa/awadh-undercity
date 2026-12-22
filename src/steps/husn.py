import sys; sys.argv=[sys.argv[0]]
exec(open('/home/claude/bl/landmarks.py').read().split("if __name__=='__main__':")[0])
# Husainabad Trust Road between Rumi Darwaza and Ghanta Ghar, from the street: striped divider, red sandstone wall, guard
# chhatri, twin lamps, folding fence, the yellow corner house, blank hoarding, yellow barricades, bollards, balloon seller.
# u = metres from Rumi toward the clock, v = metres to the north side of the road
D=(-.892,-.4519); N=(.4519,-.892); OX,OZ=-1771,-2014
W=lambda u,v:(OX+u*D[0]+v*N[0],OZ+u*D[1]+v*N[1])
UV=lambda x,z:((x-OX)*D[0]+(z-OZ)*D[1],(x-OX)*N[0]+(z-OZ)*N[1])
MU=[(0,4),(83,10.7),(159.5,7.2),(269,7.1),(332,3.2),(452,-.6),(542,.9),(700,1)]
def mid(u):
    if u<=0: return 4
    for (a,b),(c,d) in zip(MU,MU[1:]):
        if u<=c: return b+(d-b)*(u-a)/(c-a)
    return 1
hw=lambda u: 9.6 if u<268 else max(3.8,9.6-(u-268)*.35)
E=[(e[2],e[3],[UV(e[6][k],e[6][k+1]) for k in range(0,len(e[6]),2)]) for e in json.load(open('/home/claude/game/data/city.json'))['edges']]
E=[e for e in E if any(-60<u<720 and abs(v)<160 for u,v in e[2])]
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1))); return math.hypot(a[0]+dx*t-p[0],a[1]+dy*t-p[1])
def free(u,v,m): return all(dist((u,v),a,b)>w/2+m for w,n,P in E for a,b in zip(P,P[1:]))
SOL=[]   # solid outlines for the bike, world x,z + height
def solid(pts,h): SOL.append([[round(c,2) for p in pts for c in W(*p)],h])
RED,REDC,STN,IRN='#e0936f','#efc2a0','#d9cdb6','#26272a'
def P3(u,v): return (-u,v)   # model x runs toward Rumi, y to the north
def bx(m,u,v,z,w,d,h,col,gl=0,lay=0): m.box(-u,v,z,w,d,h,col,gl,lay)
def strip(m,u0,u1,side,off,step,fn):
    """walk along the road edge, call fn for every free piece, return joined runs"""
    runs=[];cur=None;u=u0
    while u<u1:
        a=(u,mid(u)+side*(hw(u)+off(u))); b=(u+step,mid(u+step)+side*(hw(u+step)+off(u+step))); c=((a[0]+b[0])/2,(a[1]+b[1])/2)
        if free(*c,1.6) and free(*a,1.2) and free(*b,1.2):
            fn(a,b); cur=(cur or [a])+[b]
        elif cur: runs.append(cur);cur=None
        u+=step
    if cur: runs.append(cur)
    return runs
def runsolid(R,h,t=.35):
    for r in R:
        for k in range(0,len(r)-1,6):
            q=r[k:k+7]; solid([(u,v-t) for u,v in q]+[(u,v+t) for u,v in q[::-1]],h)
def bar(m,x,y,z0,z1,r,col):
    v=[(x+r*math.cos(a),y+r*math.sin(a),z) for z in (z0,z1) for a in (0.5,2.6,4.7)]; m.add(v,[(k,(k+1)%3,3+(k+1)%3,3+k) for k in range(3)],col,.3,WH)
def bx4(m,x,y,z,w,d,h,col,lay,top=True,gl=0):
    a,b=w/2,d/2; v=[(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z),(x-a,y-b,z+h),(x+a,y-b,z+h),(x+a,y+b,z+h),(x-a,y+b,z+h)]
    m.add(v,[(0,1,5,4),(2,3,7,6)]+([(4,5,6,7)] if top else []),col,gl,lay)
@lm('husn',OX,OZ,-90)
def husn(m):
    m.pop(); m.push((0,0,0),0)
    # ---- black and white concrete divider ----
    for (a,b) in ((82,146),(177,264)):
        n=round((b-a)/1.5); 
        for i in range(n):
            u0,u1=a+(b-a)*i/n,a+(b-a)*(i+1)/n; c='#efece4' if i%2 else '#1d1d1f'; V=[]
            for u in (u0+.02,u1-.02):
                y=mid(u)
                for (dy,z) in ((-.3,0),(-.3,.14),(-.13,.42),(-.1,.86),(.1,.86),(.13,.42),(.3,.14),(.3,0)): V.append((-u,y+dy,z))
            m.add(V,[(k,k+1,k+9,k+8) for k in range(7)]+[tuple(range(7,-1,-1)),tuple(range(8,16))],c,.05,ST)
        for k in range(0,n,10):
            q=[a+(b-a)*min(n,k+e)/n for e in range(0,11,5)]; solid([(u,mid(u)-.32) for u in q]+[(u,mid(u)+.32) for u in q[::-1]],.86)
    # sheet of setts under the carriageways so that no gap shows between them
    for i in range(12):
        u0,u1=30+i*21,51+i*21; m.add([(-u0,mid(u0)-9,-.045),(-u1,mid(u1)-9,-.045),(-u1,mid(u1)+9,-.045),(-u0,mid(u0)+9,-.045)],[(3,2,1,0)],'#ffffff',0,21)
    # ---- red sandstone wall with piers and an iron railing on top (north), low one with railing (south) ----
    def wallpiece(h,rail):
        def f(a,b):
            L=math.dist(a,b); m.push((-a[0],a[1],0),math.atan2(b[1]-a[1],-(b[0]-a[0])))
            bx4(m,L/2,0,0,L,.36,.35,'#c97a5a',ST); bx4(m,L/2,0,.35,L,.26,h-.35,RED,BR if h>1 else ST,False); bx4(m,L/2,0,h,L,.42,.12,REDC,ST)
            if h>1: bx4(m,L/2,0,.6,L*.72,.38,h-.95,REDC,ST)
            m.box(0,0,0,.5,.5,h+.2+rail,RED,0,ST); m.box(0,0,h+.2+rail,.62,.62,.12,REDC,0,ST); m.lathe(0,0,h+.32+rail,[(.2,0),(.25,.14),(.001,.4)],REDC,6,0,ST)
            bx4(m,L/2,0,h+rail,L,.05,.05,IRN,WH,True,.3); bx4(m,L/2,0,h+.28,L,.04,.04,IRN,WH,True,.3)
            for i in range(8): bar(m,(i+.5)*L/8,0,h+.12,h+rail,.025,IRN)
            m.pop()
        return f
    def ends(R,h,rail):
        for r in R:
            u,v=r[-1]; m.box(-u,v,0,.5,.5,h+.2+rail,RED,0,ST); m.box(-u,v,h+.2+rail,.62,.62,.12,REDC,0,ST); m.lathe(-u,v,h+.32+rail,[(.2,0),(.25,.14),(.001,.4)],REDC,6,0,ST)
    R=strip(m,72,428,1,lambda u:6.5+max(0,min(1,(u-270)/40))*2,5,wallpiece(1.5,.7)); runsolid(R,2.2); ends(R,1.5,.7)
    R=strip(m,72,640,-1,lambda u:6.5,5,wallpiece(.7,.9)); runsolid(R,1.6); ends(R,.7,.9)
    R=strip(m,548,640,1,lambda u:8,5,wallpiece(.7,.9)); runsolid(R,1.6); ends(R,.7,.9)
    # ---- old guard chhatri at the clock tower: square, cusped jaali arches, big ribbed dome, peeling plaster ----
    def guard(u,v):
        m.push((-u,v,0),0); c,c2='#dba488','#c98a6c'
        m.box(0,0,0,4.6,4.6,.28,c2,0,BR); m.box(0,0,.28,4.1,4.1,.24,c2,0,ST)
        for k in range(4):
            m.push((0,0,0),k*math.pi/2)
            for x in (-.86,.86): bay(m,x,.52,1.72,2.7,.98,2.15,'cusp',c,'#2a211c',.34,-1.72,.12,.2,PL,WD,'#ecc4a6',10)
            for x in (-.86,.86):
                for i in range(4):
                    t=-.42+i*.28
                    for s in (-1,1): m.tube((x+t-.22*s,-1.5,.7),(x+t+.22*s,-1.5,2.3),.02,'#6b4b3a',4,0,ST)
            m.box(0,-1.78,.52,.26,.16,2.7,'#e6b698',0,PL)
            m.box(1.72,-1.72,.52,.42,.42,2.7,'#e6b698',0,PL); m.box(1.72,-1.72,.52,.52,.52,.4,c2,0,PL)
            for i in range(9): m.box(-1.7+i*.425,-1.95,3.0,.13,.4,.2,c2,0,ST)
            m.pop()
        m.box(0,0,3.22,4.7,4.7,.16,'#c08468',0,ST); m.box(0,0,3.38,3.9,3.9,.2,c,0,PL)
        merl=[(1.95*math.cos(a),1.95*math.sin(a)) for a in np.arange(20)*math.pi/10]
        m.cyl(0,0,3.58,1.75,1.75,.32,c,20,0,PL)
        for x,y in merl: m.lathe(x*.93,y*.93,3.58,[(.14,0),(.2,.12),(.1,.3),(.001,.4)],'#ecc4a6',6,0,PL)
        m.lathe(0,0,3.9,[(1.7,0),(1.92,.35),(1.95,.75),(1.72,1.25),(1.3,1.62),(.85,1.86),(.62,1.95)],'#d99f82',32,0,PL,.035)
        m.lathe(0,0,5.82,[(.95,0),(.8,.12),(.45,.42),(.2,.72),(.12,.8)],'#e6b698',16,0,PL,.05)
        m.lathe(0,0,6.6,[(.13,0),(.24,.12),(.1,.28),(.2,.42),(.08,.58),(.14,.7),(.04,.85),(.001,1.35)],'#4a443c',8,.4,WH); m.pop()
        solid([(u-2.2,v-2.2),(u+2.2,v-2.2),(u+2.2,v+2.2),(u-2.2,v+2.2)],6)
    guard(481,mid(481)+11.5)
    # ---- tall black lamps: a bent neck and a hanging bell shade ----
    def lamp(u,v,h,a,r=2.6):
        c,s=math.cos(a),math.sin(a); m.push((-u,v,0),a)
        m.lathe(0,0,0,[(.34,0),(.34,.25),(.2,.4),(.17,1.3),(.22,1.4),(.13,1.6),(.1,h*.72)],IRN,10,.35,WH)
        p=(0,0,h*.72)
        for i in range(1,9):
            t=i/8; q=(r*(t**1.7),0,h*.72+h*.28*math.sin(t*math.pi/2)); m.tube(p,q,.085-.03*t,IRN,7,.35,WH); p=q
        m.tube((p[0]-.5,0,p[2]-.03),(p[0]+.25,0,p[2]+.05),.05,IRN,6,.35,WH); m.tube((p[0]-.05,0,p[2]),(p[0]-.05,0,p[2]-.6),.03,IRN,5,.35,WH)
        m.lathe(p[0]-.05,0,p[2]-1.25,[(.001,0),(.4,.02),(.62,.05),(.6,.14),(.42,.34),(.16,.5),(.08,.66)],'#4b463a',14,.4,WH); m.lathe(p[0]-.05,0,p[2]-1.3,[(.001,-.08),(.3,0),(.36,.06)],'#fff0c8',12,.7,WH); m.pop()
    lamp(484.5,mid(484)+14.5,11,math.pi*1.08); lamp(477,mid(477)+15.5,8,0)
    for (u,v) in ((484.5,mid(484)+14.5),(477,mid(477)+15.5)): solid([(u-.3,v-.3),(u+.3,v-.3),(u+.3,v+.3),(u-.3,v+.3)],8)
    # ---- leaning rusty sign ----
    u,v=492,mid(492)+10
    m.tube((-u,v,0),(-u-.5,v,3.4),.07,'#7c4a38',6,.1,WH); m.push((-u-.5,v,3.2),0); m.box(0,0,0,1.0,.07,1.15,'#8a4b36',0,WD); m.box(0,-.045,.1,.82,.02,.95,'#b9b4a6',0,ST); m.box(0,.045,.1,.82,.02,.95,'#b9b4a6',0,ST); m.pop()
    # ---- folding fence, red and black zigzag ----
    def fence(u0,u1,v):
        n=round(abs(u1-u0)/1.05); s=(u1-u0)/n
        for i in range(n):
            a,b=u0+i*s,u0+(i+1)*s
            m.tube((-a,v,.12),(-b,v,1.25),.032,'#c23a2c',5,.2,WH); m.tube((-a,v+.05,1.25),(-b,v+.05,.12),.032,'#241f20' if i%2 else '#c23a2c',5,.2,WH)
            if i%4==0: m.tube((-a,v,0),(-a,v,1.4),.04,'#7d2a22',6,.2,WH); m.box(-a,v,0,.4,.5,.05,'#7d2a22',.2,WH)
        for z in (.68,): m.tube((-u0,v+.02,z),(-u1,v+.02,z),.018,'#241f20',4,.2,WH)
        solid([(u0,v-.15),(u1,v-.15),(u1,v+.15),(u0,v+.15)],1.3)
    vf=mid(480)+17.5; fence(474,450,vf); fence(441,430,vf); fence(488,505,vf); fence(514,536,vf)
    # ---- yellow corner house with a round battlemented tower ----
    Y,YT='#ffd873','#fff3c9'; hu,hv=197,mid(197)+27
    m.push((-hu,hv,0),0)
    block(m,rect(17,11),0,[(3.6,.5,.75,'rect',0),(3.3,.42,.62,'round',.7),(3.2,.42,.62,'round',.7)],Y,PL,bw=3.4,trim=YT,back='#33413f',par=.9)
    for z in (3.6,6.9):
        m.box(1.5,-6.3,z-.12,13,1.6,.16,YT,0,PL); 
        for i in range(20): m.box(-4.9+i*.65,-7.0,z+.04,.09,.09,.8,YT,0,PL)
        m.box(1.5,-7.0,z+.84,13,.14,.1,YT,0,PL)
    for x in (-4.6,-.6,3.4,7.6): m.cyl(x,-6.9,0,.2,.18,6.9,YT,8,0,PL)
    m.push((-9,-5,0),0)
    m.cyl(0,0,0,3.1,3.1,12.2,Y,28,0,PL)
    for z in (3.5,6.8,10.1,12.1): m.cyl(0,0,z,3.28,3.28,.22,YT,28,0,PL)
    for k in range(14): a=k*math.pi/7; m.push((3.05*math.cos(a),3.05*math.sin(a),12.3),a); m.box(0,0,0,.34,.8,.75,Y,0,PL); m.box(0,0,.75,.42,.9,.09,YT,0,PL); m.pop()
    for z in (1,4.3,7.6):
        for a in (-math.pi/2,-math.pi*.85,-math.pi*.15,math.pi*.82):
            m.push((3.1*math.cos(a),3.1*math.sin(a),z),a+math.pi/2); m.box(0,0,0,1.15,.12,1.9,YT,0,PL); m.box(0,-.05,.1,.85,.1,1.65,'#2f3b3b',.5,WD); m.box(0,-.11,.1,.05,.04,1.65,YT,0,PL); m.pop()
    m.pop(); m.pop()
    solid([(hu-8.5,hv-7.2),(hu+12.2,hv-8.2),(hu+12.2,hv+5.5),(hu-8.5,hv+5.5)],10)
    # ---- blank dark hoarding on two legs ----
    u,v=150,mid(150)+25
    m.push((-u,v,0),-.12)
    for x in (-4,4):
        m.tube((x,0,0),(x,0,13),.17,'#5b5f63',8,.3,WH); m.tube((x,1.6,0),(x,0,9),.09,'#5b5f63',6,.3,WH)
    m.box(0,-.25,6.4,12.6,.35,6.8,'#7a7e82',.3,WH); m.box(0,-.45,6.65,12.1,.06,6.3,'#23262a',.35,WH)
    for z in (8.2,9.8,11.4): m.box(0,-.49,z,12.1,.02,.04,'#34383d',.3,WH)
    for x in (-3,0,3): m.box(x,-.49,6.65,.04,.02,6.3,'#34383d',.3,WH)
    m.pop(); solid([(u-4.6,v-.4),(u+4.6,v-.4),(u+4.6,v+1.6),(u-4.6,v+1.6)],13)
    # ---- yellow police-style barricades without any name on them ----
    def barr(u,v,a=0):
        m.push((-u,v,0),a); c='#f4c21f'
        for x in (-.95,.95): m.tube((x,0,0),(x,0,1.35),.035,c,6,.2,WH); m.tube((x,-.35,.03),(x,.35,.03),.03,c,5,.2,WH)
        for z in (.3,1.32): m.tube((-.95,0,z),(.95,0,z),.03,c,6,.2,WH)
        m.box(0,0,.62,1.8,.03,.58,c,.1,WH)
        for i in range(6): x=-.75+i*.3; m.add([(x-.07,-.02,.62),(x+.07,-.02,.62),(x+.19,-.02,.8),(x+.05,-.02,.8)],[(0,1,2,3)],'#1f1d1b',.1,WH); m.add([(x-.07,.02,.62),(x+.07,.02,.62),(x+.19,.02,.8),(x+.05,.02,.8)],[(3,2,1,0)],'#1f1d1b',.1,WH)
        m.pop(); solid([(u-1,v-.25),(u+1,v-.25),(u+1,v+.25),(u-1,v+.25)],1.3)
    for (u,dv,a) in ((184,12.4,.1),(187,12.6,-.08),(190,12.3,.05),(143,-12.3,0),(140,-12.2,.1),(508,17,.3),(446,17,-.25)): barr(u,mid(u)+dv,a)
    # ---- Rumi chowk: bollards and cones along the paved edges ----
    for s in (-1,1):
        for i in range(13):
            u=22+i*3.2; v=mid(u)+s*(hw(u)+.9)
            if free(u,v,.5): m.cyl(-u,v,0,.17,.15,.8,'#3b3a38',10,.2,WH); m.lathe(-u,v,.8,[(.19,0),(.2,.08),(.12,.2),(.001,.26)],'#c9b27a',10,.4,WH)
    for (u,dv) in ((20,8),(18,5.5),(23,-8.2),(21,-5.8),(60,11.2),(63,11.4),(176,1.2),(148,1.2),(265.5,0),(80.5,0)):
        v=mid(u)+dv
        m.box(-u,v,0,.42,.42,.05,'#20201f',.1,WH); m.lathe(-u,v,.05,[(.16,0),(.115,.24)],'#f0601c',10,.2,WH); m.lathe(-u,v,.29,[(.115,0),(.075,.2)],'#f4f1ea',10,.2,WH); m.lathe(-u,v,.49,[(.075,0),(.03,.22),(.001,.23)],'#f0601c',10,.2,WH)
    # ---- balloon and toy sellers ----
    import random; rn=random.Random(5)
    def balloons(u,v):
        m.push((-u,v,0),0); m.tube((0,0,0),(0,0,2.7),.025,'#7a5a3a',5,0,WD)
        for i in range(22):
            a=rn.random()*6.28; b=rn.random(); r=.2+.55*rn.random(); z=2.1+1.5*b; x,y=r*math.cos(a),r*math.sin(a); c=['#e8342e','#f6c51d','#2f8fe0','#38b257','#ee5fa8','#ff8a1f','#8a55d6'][i%7]
            m.lathe(x,y,z,[(.001,0),(.15,.14),(.18,.3),(.001,.48)],c,6,.6,WH)
        m.pop()
    for (u,v) in ((26,mid(26)+20),(52,mid(52)-14.5),(470,mid(470)+22)): balloons(u,v)
    def toys(u,v,a):
        m.push((-u,v,0),a); m.box(0,0,.75,2,.9,.06,'#7b4a2a',0,WD)
        for x in (-.9,.9):
            for y in (-.38,.38): m.box(x,y,0,.06,.06,.78,'#6a3f24',0,WD); m.tube((x,y,.75),(x,y,2.2),.02,'#555555',4,0,WH)
        for i in range(8): m.box(-.98+i*.28,0,2.2,.28,1.3,.05,'#e23b30' if i%2 else '#fbf4e2',0,WH)
        for i in range(26):
            x,y=-.88+(i%9)*.22,-.3+(i//9)*.28; c=['#e8342e','#f6c51d','#2f8fe0','#38b257','#ee5fa8','#ff8a1f'][(i*5)%6]
            if i%3: m.lathe(x,y,.81,[(.08,0),(.1,.1),(.001,.3)],c,5,.5,WH)
            else: m.box(x,y,.81,.16,.12,.12,c,.4,WH)
        m.pop(); solid([(u-1.1,v-.6),(u+1.1,v-.6),(u+1.1,v+.6),(u-1.1,v+.6)],2)
    toys(30,mid(30)+15.5,0); toys(46,mid(46)-16.5,math.pi)
import os
reset(); x,z_,fn=LM['husn']; mm=fn(); o=mm.obj('husn'); e=export(o); e['x'],e['z'],e['h']=x,z_,-math.atan2(.4519,.892); e['sol']=SOL
for p,h in SOL:   # nothing solid may stand on a road
    P=[UV(p[i],p[i+1]) for i in range(0,len(p),2)]; c=[(P[i-1][0]*(1-t)+P[i][0]*t,P[i-1][1]*(1-t)+P[i][1]*t) for i in range(len(P)) for t in np.arange(0,1,.05)]
    if not all(free(u,v,.25) for u,v in c): print('ON ROAD',h,[(round(a),round(b)) for a,b in P[:4]])
import collections
json.dump(e,open('/home/claude/game/data/lm_husn.json','w')); print('husn',e['n'],e['t'],len(SOL),os.path.getsize('/home/claude/game/data/lm_husn.json')//1024,'KB')
