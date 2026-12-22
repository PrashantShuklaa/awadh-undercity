import sys; sys.argv=[sys.argv[0]]
exec(open('/home/claude/bl/landmarks.py').read().split("if __name__=='__main__':")[0])
import os, random, inspect
from dtext import dtext, stand
# Bara Imambara complex: the hall, the two triple arched gates, forecourt with the round lawn, garden court, cloisters, baoli gate,
# and (second file) the big road outside with the Naubat Khana, Teele Wali Masjid and the chauraha where Sitapur Road and the city road part.
# x along the road toward the chauraha, y from the hall (0,0) toward the road (y=263)
PL=WH   # smooth lime stucco; grime comes from the landmark shader
OX,OZ=-1714,-1727; H_=-math.atan2(.309,.951)
W=lambda x,y:(OX+x*.951+y*.309,OZ+x*.309-y*.951)
C1,C2,TR,DKB,BK='#e9d3a2','#dcc08a','#f6e6c0','#6f665a','#2c231b'
src=open('/home/claude/bl/mb.py').read(); i=src.index("def bay("); j=src.index("\ndef ",i+5) if "\ndef " in src[i+5:] else len(src)
exec(src[i:j].replace("def bay(","def thru(").replace("c=(x,y+depth,z+sill+oh*.4); m.add(b+[c],[(i+1,i,k) for i in range(k-1)]+[(0,k-1,k)],back,gl,blay)","pass"))
def bud(m,x,y,z,s=1.,col=DKB): m.lathe(x,y,z,[(.16*s,0),(.36*s,.26*s),(.3*s,.5*s),(.001,.85*s)],col,5,0,PL)
def flip(m,fn,D):  # same thing on the back face of a wall D thick
    fn(); m.push((0,D,0),math.pi); fn(); m.pop()
def parapet(m,x0,x1,y,z,h=2.5,sp=1.35,big=0,col=C2,s=1.):
    """open arcade parapet with a bud on every pier"""
    n=max(1,round((x1-x0)/sp)); w=(x1-x0)/n
    for i in range(n):
        x=x0+(i+.5)*w; B=big and i%big==big//2; hh=h+(.7 if B else 0)
        def f(): thru(m,0,z,w,hh,w*.6,hh*.78,'round',col,BK,.42,-.21,.12,0,PL,WD,None,2)
        m.push((x,y,0)); f(); m.push((0,0,0),math.pi); f(); m.pop(); m.box(0,0,z+hh,w,.56,.14,DKB,0,PL)
        if B: m.lathe(0,0,z+hh+.14,[(w*.52,0),(w*.5,.35),(w*.3,.7),(.001,.95)],DKB,8,0,PL,.04)
        bud(m,-w*.25,0,z+hh+.14+(.5 if B else 0),s*.62 if B else s*.8); (None if B else bud(m,w*.25,0,z+hh+.14,s*.8)); m.pop()
def frieze(m,x0,x1,y,z,h=.8,sp=.85):
    n=round((x1-x0)/sp); w=(x1-x0)/n
    for i in range(n):
        x=x0+(i+.5)*w; a=w*.36; m.add([(x-a,y,z),(x+a,y,z),(x+a,y,z+h*.55),(x,y,z+h*.95),(x-a,y,z+h*.55)],[(0,1,2,3,4)],'#c9ab78',0,PL)
def turret(m,x,y,z,r,h,col=C2):   # slim corner turret with a little kiosk
    m.lathe(x,y,0,[(r*1.25,0),(r*1.25,.9),(r,1.1),(r,z)],col,8,0,PL)
    for q in np.arange(3.5,z,3.5): m.lathe(x,y,q,[(r,0),(r*1.22,.12),(r*1.22,.3),(r,.42)],TR,8,0,PL)
    m.lathe(x,y,z,[(r,0),(r*1.5,.7),(r*1.6,.85),(r*1.6,1.0),(r*.8,1.0),(r*.74,h-2.6),(r*1.3,h-2.2),(r*1.35,h-2),(.001,h-2)],col,8,0,PL)
    for k in range(6): a=k*math.pi/3; m.cyl(x+r*.95*math.cos(a),y+r*.95*math.sin(a),z+h-2,.1,.09,1.5,col,4,0,PL)
    m.lathe(x,y,z+h-.5,[(r*1.5,0),(r*1.45,.14),(r*1.05,.2),(r*1.12,.5),(r*.8,.95),(r*.3,1.25),(.05,1.4),(.09,1.6),(.001,2.1)],DKB,10,0,PL,.03)
def jharokha(m,x,z,w,h,y=0):
    m.box(x,y-.3,z-.3,w+.35,.95,.22,TR,0,PL); m.lathe(x,y-.1,z-1.0,[(.001,0),(w*.28,.35),(w*.55,.72)],C2,8,0,PL)
    m.push((x,y-.62,0)); bay(m,0,z-.08,w,h,w*.62,h*.74,'round',C1,BK,.3,0,.35,0,PL,WD,TR,3); m.pop()
    for s in (-1,1): m.box(x+s*w/2,y-.31,z-.08,.1,.62,h,C2,0,PL)
    m.box(x,y-.3,z+h-.08,w+.4,.95,.14,TR,0,PL); m.lathe(x,y-.3,z+h+.06,[(w*.56,0),(w*.52,.3),(w*.3,.62),(.001,.85)],DKB,8,0,PL,.03)
AX=(-9.4,0,9.4); GW,GD,GH=35,9,17
def gate(m):
    """triple arched gate, faces -y and +y, middle at the origin"""
    def face():
        y=-GD/2
        for x in AX:
            thru(m,x,0,6.3,10.6,5.1,8.7,'cusp',C1,BK,GD/2,y,0,0,PL,WD,TR,11)
            m.lathe(x,y-.05,8.95,[(.3,0),(.45,.25),(.2,.6),(.001,.95)],TR,6,0,PL)
            for s in (-1,1): m.box(x+s*3.02,y-.12,0,.24,.26,10.6,TR,0,PL)
        for (x,w) in ((-4.7,3.1),(4.7,3.1),(-15.03,4.94),(15.03,4.94)):
            z=0
            for (h,ow,oh,k,s) in ((3.7,1.15,2.3,'round',.5),(3.5,1.05,2.0,'round',.6),(3.4,1.0,2.0,'cusp',.6)):
                bay(m,x,z,w,h,ow,oh,k,C1,BK if z else '#5a4632',.5,y,s,0,PL,WD,TR,4); z+=h
                m.box(x,y-.06,z-.12,w,.16,.12,TR,0,PL)
            for s in (-1,1):
                for i in range(13): m.box(x+s*(w/2-.42),y-.03,.6+i*.76,.24,.1,.4,'#8a6e48',0,PL)
        m.box(0,y-.12,10.6,GW,.3,.22,TR,0,PL); frieze(m,-GW/2+.5,GW/2-.5,y-.02,10.95); m.add([(-GW/2,y,10.8),(GW/2,y,10.8),(GW/2,y,11.9),(-GW/2,y,11.9)],[(0,1,2,3)],C2,0,PL); m.box(0,y-.12,11.8,GW,.3,.16,TR,0,PL)
        P=[]
        for c in (-9.95,0,9.95): P+=[(c+k*2.1,2.1,1) for k in (-1,0,1)]
        for x in (-15.2,-5.0,5.0,15.2): P.append((x,3.75 if abs(x)<9 else 4.3,0))
        for (x,w,o) in P:
            if o: bay(m,x,11.96,w,4.2,1.35,3.2,'round',C1,BK,.7,y,.45,0,PL,WD,TR,4)
            else: m.add([(x-w/2,y,11.96),(x+w/2,y,11.96),(x+w/2,y,16.16),(x-w/2,y,16.16)],[(0,1,2,3)],C1,0,PL); jharokha(m,x,12.6,1.7,2.4,y)
        m.box(0,y-.1,16.1,GW,.3,.2,TR,0,PL); frieze(m,-GW/2+.5,GW/2-.5,y-.03,16.32,.62,.7); m.add([(-GW/2,y,16.16),(GW/2,y,16.16),(GW/2,y,GH),(-GW/2,y,GH)],[(0,1,2,3)],C2,0,PL)
        m.box(0,y-.45,GH-.05,GW+1.2,1.1,.24,DKB,0,PL)
        for i in range(24): m.box(-GW/2+.7+i*(GW-1.4)/23,y-.42,GH-.4,.18,.7,.36,TR,0,PL)
    face(); m.push((0,0,0),math.pi); face(); m.pop()
    for s in (-1,1):   # short sides
        m.push((s*GW/2,0,0),s*math.pi/2); wall(m,(-GD/2,0),(GD/2,0),0,[(10.8,.4,.6,'cusp',1),(6.1,.34,.6,'round',1)],C1,PL,bw=4.5,trim=TR,back=BK); m.pop()
    m.box(0,0,GH-.1,GW,GD,.12,'#cdbb95',0,PL)
    for s in (-1,1): parapet(m,-GW/2+.8,GW/2-.8,s*(GD/2-.35),GH+.12,2.7,1.38,8)
    for s in (-1,1): m.push((s*(GW/2-.35),0,0),math.pi/2); parapet(m,-GD/2+.8,GD/2-.8,0,GH+.12,2.7,1.5); m.pop()
    for sx in (-1,1):
        for sy in (-1,1): turret(m,sx*GW/2,sy*GD/2,GH+.2,.72,8.2)
    # inside walls of the three passages, lamps
    for x in AX: m.box(x,0,8.9,5.1,GD-1,.1,'#cbb184',0,PL)
def tower(m,x,y):  # half octagon bay with two rows of arches, a balcony and a ribbed cap
    m.push((x,y,0)); R=2.35
    for (z,h) in ((0,4.1),(4.5,3.4)):
        for k in range(5):
            a=math.pi+(k+.5)*math.pi/5; w=2*R*math.tan(math.pi/10)*1.02; m.push((R*math.cos(a),R*math.sin(a),0),a+math.pi/2); bay(m,0,z,w,h,w*.5,h*.62,'round',C1,BK,.3,0,.7,0,PL,WD,None,3); m.pop()
    m.lathe(0,0,4.0,[(R*1.02,0),(R*1.3,.3),(R*1.34,.42),(R*1.34,.55),(R*1.0,.55)],DKB,16,0,PL); m.lathe(0,0,7.85,[(R*1.02,0),(R*1.35,.2),(R*1.3,.35),(R*1.08,.42),(R*1.05,.8),(R*.75,1.45),(R*.32,1.85),(.1,2.0),(.18,2.25),(.001,2.8)],DKB,18,0,PL,.03); m.pop()
def wing(m,x0,x1,D=6,tw=True,H=10.4):
    """long two storey wall between gate and corner, both faces dressed"""
    L=x1-x0; un=[('w',2.7),('b',4.6),('w',2.7),('t',5.0),('w',2.7),('d',4.4)]; T_=sum(u[1] for u in un); n=max(1,round(L/T_)); k_=L/(n*T_)
    def face(sg):
        y=-D/2; x=x0 if sg>0 else -x1
        for i in range(n*6):
            t,w=un[i%6]; w*=k_; c=x+w/2; x+=w
            if t=='w' or t=='t' and not tw: bay(m,c,0,w,4.3,1.15,2.5,'round',C1,BK,.4,y,.7,0,PL,WD,None,2); bay(m,c,4.3,w,4.1,1.15,2.3,'round',C1,BK,.4,y,.8,0,PL,WD,TR,2)
            elif t=='t': m.add([(c-w/2,y,0),(c+w/2,y,0),(c+w/2,y,8.4),(c-w/2,y,8.4)],[(0,1,2,3)],C1,0,PL); tower(m,c,y+.4)
            elif t=='b': bay(m,c,0,w,8.4,3.5,6.9,'round',C1,C2,.45,y,.3,0,PL,PL,TR,5); m.push((c,y+.4,0)); bay(m,0,.4,1.7,2.9,1.1,2.1,'round',C2,BK,.25,-.05,.4,0,PL,WD,None,2); bay(m,0,4.0,1.4,1.9,.8,1.3,'round',C2,'#e9e4d6',.2,-.05,.3,0,PL,PL,None,2); m.pop()
            else: bay(m,c,0,w,8.4,3.0,5.6,'cusp',C1,'#4a3a29',.7,y,0,0,PL,WD,TR,7)
        a,b=(x0,x1) if sg>0 else (-x1,-x0)
        m.add([(a,y,8.4),(b,y,8.4),(b,y,H),(a,y,H)],[(0,1,2,3)],C2,0,PL); m.box((a+b)/2,y-.08,8.36,L,.24,.14,TR,0,PL); frieze(m,a+.3,b-.3,y-.03,8.75,1.0,1.1); m.box((a+b)/2,y-.3,H-.1,L,.8,.22,DKB,0,PL); m.box((a+b)/2,y-.05,0,L,.24,.5,'#c08e6c',0,PL)
    face(1); m.push((0,0,0),math.pi); face(-1); m.pop(); parapet(m,x0,x1,-D/2+.3,H+.1,1.9,1.6,7,s=.9); m.box((x0+x1)/2,D/2-.2,H,L,.3,.9,C2,0,PL)
    for i in range(round(L/1.6)): bud(m,x0+(i+.5)*1.6,D/2-.2,H+.85,.8)
    m.box((x0+x1)/2,0,H-.05,L,D-.4,.1,'#cdbb95',0,PL)
    for x in (x0,x1): m.add([(x,-D/2,0),(x,D/2,0),(x,D/2,H),(x,-D/2,H)],[(0,1,2,3),(3,2,1,0)],C1,0,PL)
def cloister(m,p,q,h=5.2,D=3.6):   # one storey arcade, both faces
    L=math.dist(p,q); m.push(((p[0]+q[0])/2,(p[1]+q[1])/2,0),math.atan2(q[1]-p[1],q[0]-p[0])); n=round(L/4.2); w=L/n
    def f():
        for i in range(n): bay(m,-L/2+(i+.5)*w,0,w,h,w*.62,h*.78,'cusp',C1,'#54432f',1.0,-D/2,0,0,PL,PL,TR,6)
        m.box(0,-D/2-.2,h-.05,L,.7,.2,DKB,0,PL)
        nb=round(L/1.5)
        for i in range(nb): bud(m,-L/2+(i+.5)*L/nb,-D/2+.15,h+.6,.75)
        m.box(0,-D/2+.15,h+.14,L,.34,.48,C2,0,PL)
    f(); m.add([(-L/2,D/2,0),(L/2,D/2,0),(L/2,D/2,h+.6),(-L/2,D/2,h+.6)],[(3,2,1,0)],C1,0,PL); m.box(0,D/2+.1,h-.05,L,.5,.2,DKB,0,PL)
    for i in range(n): m.box(-L/2+i*w,D/2+.1,0,.5,.3,h,TR,0,PL)
    m.box(0,0,h,L,D,.1,'#cdbb95',0,PL)
    for s in (-1,1): m.add([(s*L/2,-D/2,0),(s*L/2,D/2,0),(s*L/2,D/2,h),(s*L/2,-D/2,h)],[(0,1,2,3),(3,2,1,0)],C1,0,PL)
    m.pop()
def complex_(m):
    IY,OY=151,241
    m.push((0,IY,0)); gate(m); wing(m,GW/2+.2,66); wing(m,-66,-GW/2-.2); m.pop()
    m.push((0,OY,0)); gate(m); wing(m,GW/2+.2,80); wing(m,-66,-GW/2-.2); m.pop()
    cloister(m,(78,OY-3.2),(78,IY+3.2)); cloister(m,(-64.3,IY+3.2),(-64.3,OY-3.2)); cloister(m,(66,IY),(78,IY))
    cloister(m,(64,IY-3.2),(64,104)); cloister(m,(64,72),(64,40))
    # Shahi Baoli gate in the east side of the garden court
    m.push((66,88,0),-math.pi/2)
    for x in (-10.4,-5.2,0,5.2,10.4): bay(m,x,0,5.2,6.6,3.5 if abs(x)<9 else 2.6,5.2,'cusp',C1,BK,1.6,-4,0,0,PL,WD,TR,9); bay(m,x,6.6,5.2,3.9,2.0,2.7,'round',C1,BK,.7,-4,.6,0,PL,WD,TR,4)
    m.box(0,-4.3,10.4,26.6,.9,.24,DKB,0,PL); m.box(0,-4.2,6.5,26,.5,.18,TR,0,PL); parapet(m,-13,13,-3.7,10.6,2,1.6,8); m.box(0,0,10.4,26,8,.1,'#cdbb95',0,PL)
    m.push((0,4,0),math.pi); wall(m,(-13,0),(13,0),0,[(6.6,.4,.6,'round',1),(3.9,.36,.6,'round',.8)],C1,PL,bw=5.2,trim=TR,back=BK); m.pop()
    for s in (-1,1): m.push((s*13,0,0),s*math.pi/2); wall(m,(-4,0),(4,0),0,[(10.4,0,0,'rect',0)],C1,PL,bw=8,trim=TR,back=BK); m.pop(); turret(m,s*13,-4,10.6,.6,6.2)
    m.pop()
def hall(m):
    """Bara Imambara: three receding tiers on a broad terrace, front toward +y (the garden)"""
    m.box(0,0,0,112,70,1.6,'#e6d2a8',0,PL); m.box(0,0,1.6,112,70,.04,'#c9a78f',0,PV)
    for k in range(6): m.box(0,35+k*.5+.25,0,112,.5,1.6-.27*(k+1)+.02,'#dcc7a0',0,PL)
    m.push((0,-3,1.6),math.pi)   # -y is now the front
    def tier(w,d,z,rows,bw,p,sp):
        H=z; F=rect(w,d)
        for i in range(4): wall(m,F[i],F[(i+1)%4],z,rows,C1,PL,bw=bw,trim=TR,back='#75634b')
        H+=sum(r[0] for r in rows); m.box(0,0,H-.06,w,d,.1,'#cbb78f',0,PL); m.box(0,-d/2-.3,H-.12,w+1.4,.9,.24,DKB,0,PL)
        for s in (-1,1): m.box(s*(w/2+.3),0,H-.12,.9,d,.24,DKB,0,PL)
        parapet(m,-w/2+.6,w/2-.6,-d/2+.35,H+.1,p,sp,6,s=1.15)
        for s in (-1,1): m.push((s*(w/2-.35),0,0),math.pi/2); parapet(m,-d/2+.6,d/2-.6,0,H+.1,p,sp*1.25); m.pop()
        m.box(0,d/2-.3,H,w,.4,p*.6,C2,0,PL); return H
    h1=tier(98,46,0,[(9.4,.64,.86,'cusp',0)],8.9,1.9,2.2)
    m.push((0,2.5,0)); h2=tier(86,36,h1,[(5.6,.56,.78,'cusp',.5)],5.4,1.7,2.0); m.pop()
    m.push((0,5,0)); h3=tier(75,27,h2,[(4.6,.5,.74,'round',.5)],4.2,1.7,2.0); m.pop()
    for i in range(12):   # niches on the great piers
        x=-49+i*98/11 if 0 else 0
    for (w,d,o,z,r,h) in ((98,46,0,h1,1.3,6.5),(86,36,2.5,h2,1.05,5.6),(75,27,5,h3,1.0,5.4)):
        for sx in (-1,1):
            m.lathe(sx*w/2,-d/2+o,0,[(r*1.5,0),(r*1.5,z+.3)],C2,8,0,PL,0,False); chhatri(m,sx*w/2,-d/2+o,z+.3,r*1.25,C1,PL,h*.55,8,DKB); chhatri(m,sx*w/2,d/2+o,z+.3,r*1.1,C1,PL,h*.5,6,DKB)
    for i in range(7): chhatri(m,-28+i*9.33,5-27/2+1.6,h3+.1,.95 if i!=3 else 1.5,C1,PL,2.2 if i!=3 else 3.2,6,DKB)
    m.pop()
HU=[]
def sol(P,h): HU.append([[round(c,2) for p in P for c in W(*p)],h])
def rc(x0,x1,y0,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def text(m,s,x,z,size,col='#ffffff',y=0,dep=.0,align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.resolution_u=2; c.extrude=dep; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    m.add([(x+v.co.x,y-v.co.z,z+v.co.y) for v in me.vertices],[tuple(p.vertices) for p in me.polygons],col,.3,WH); o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear(); bpy.data.objects.remove(o)
RY=263
def posy(m,x,y,z,rn,k=1.):
    c=rn.choice(['#e2408a','#f0b81e','#f7f3ea','#d9402c']); m.lathe(x,y,z,[(.1*k,0),(.26*k,.12*k),(.22*k,.26*k),(.001,.32*k)],'#ffffff',6,0,GR)
    for i in range(5): a=i*1.2566+rn.random(); q=.17*k; m.lathe(x+q*math.cos(a),y+q*math.sin(a),z+(.2+.08*rn.random())*k,[(.001,0),(.08*k,.05*k),(.001,.1*k)],c,5,.05,WH)
def road(m):
    W_='#ffffff'; rn=random.Random(3)
    # one wide carriageway sheet under everything, lane dashes, edge lines, zebra crossings
    m.add([(-60,RY-11,-.03),(146,RY-11,-.03),(146,RY+11,-.03),(-60,RY+11,-.03)],[(0,1,2,3)],W_,0,21)
    def flat(x,y,w,d,col='#e9e6da',z=.012): m.add([(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z)],[(0,1,2,3)],col,0,ST)
    for s in (-1,1):
        for i in range(22): flat(-50+i*9,RY+s*5.6,3,.14)
        flat(43,RY+s*10.4,196,.14)
        # raised footpath with a red and cream kerb
        for (a,b) in (((-58,-14.5),(14.5,143)) if s<0 else ((-58,143),)):
            m.box((a+b)/2,RY+s*13.1,-.05,b-a,3.4,.17,'#e8c6b0',0,PV)
            n=round((b-a)/1.5)
            for i in range(n): m.box(a+(i+.5)*(b-a)/n,RY+s*11.25,-.05,(b-a)/n,.32,.24,'#c4513c' if i%2 else '#f1ead8',0,ST)
    for x0 in (-20,18,138):
        for i in range(20): y=RY-10+i*1.05; (flat(x0+1.5,y,3,.5) if abs(y-RY)>.5 else None)
    # planted divider with yellow and black kerb
    def median(a,b):
        n=round((b-a)/1.4)
        for i in range(n):
            x=a+(i+.5)*(b-a)/n; m.box(x,RY,-.02,(b-a)/n,1.3,.34,'#e8b51d' if i%2 else '#221f1e',.05,ST)
        m.box((a+b)/2,RY,.3,b-a-.4,.85,.08,'#8a6a4a',0,ST)
        x=a+1
        while x<b-.8: r=.3+.12*rn.random(); m.lathe(x,RY,.32,[(r*.7,0),(r*1.15,r*.6),(r,r*1.3),(.001,r*1.8)],'#ffffff',6,0,GR); (posy(m,x+.5,RY,.36,rn,.7) if rn.random()<.35 else None); x+=1.05
        for k in range(int((b-a)/30)+1): q0,q1=a+k*(b-a)/(int((b-a)/30)+1),a+(k+1)*(b-a)/(int((b-a)/30)+1); sol(rc(q0,q1,RY-.65,RY+.65),.5)
    median(-50,-23); median(23.5,134)
    # Naubat Khana: the twin of the outer gate on the other side of the road
    m.push((0,RY+22.5,0)); gate(m); wing(m,GW/2+.2,107); m.pop(); Y=RY+22.5; sol(rc(17.7,107,Y-3.4,Y+3.4),10)
    for (a,b) in ((-17.7,-12),(-6.8,-2.6),(2.6,6.8),(12,17.7)): sol(rc(a,b,Y-4.8,Y+4.8),17)
    # garden of the Imambara: red paved walk, low hedges, clipped bushes, flower beds
    m.box(0,92,-.03,6.4,109,.07,'#e6a48e',0,PV)
    for s in (-1,1):
        m.box(s*3.35,92,-.02,.3,109,.14,'#efe0c4',0,ST)
        for (a,b) in ((40,62),(65,88),(92,115),(118,143)):
            m.box(s*4.4,(a+b)/2,0,.9,b-a,.75,W_,0,GR); m.box(s*21,(a+b)/2,0,.8,b-a,.6,W_,0,GR)
            sol(rc(min(s*3.95,s*4.85),max(s*3.95,s*4.85),a,b),.75); sol(rc(s*21-.4,s*21+.4,a,b),.6)
            for y in np.arange(a+1.5,b,4.6):
                sol(rc(s*7.2-.6,s*7.2+.6,y-.6,y+.6),1.6)
                r=.75+.25*rn.random(); m.lathe(s*7.2,y,0,[(r*.6,0),(r*1.05,r*.6),(r*1.08,r*1.3),(r*.7,r*1.9),(.001,r*2.15)],W_,9,0,GR)
                m.lathe(s*(12+4*rn.random()),y,0,[(r*.7,0),(r*1.2,r*.6),(r*.9,r*1.4),(.001,r*1.8)],W_,8,0,GR)
                m.lathe(s*5.6,y+2,0,[(.16,0),(.24,.4),(.27,.45),(.001,.45)],'#b9583a',8,0,ST); posy(m,s*5.6,y+2,.45,rn)
    # round lawn of the forecourt: railing, hedge ring, paths, fountain
    CY=205.8; n=44; R=25
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; p,q=(R*math.cos(a0),CY+R*math.sin(a0)),(R*math.cos(a1),CY+R*math.sin(a1))
        m.push((*p,0),math.atan2(q[1]-p[1],q[0]-p[0])); L=math.dist(p,q); m.box(L/2,0,-.02,L,.4,.4,'#d9b48c' ,0,ST); m.box(L/2,0,.95,L,.06,.06,'#2a2b2d',.3,WH); m.box(L/2,0,.62,L,.05,.05,'#2a2b2d',.3,WH); m.box(0,0,.3,.09,.09,.85,'#2a2b2d',.3,WH); m.box(L/2,1.1,0,L*1.02,.8,.6,W_,0,GR); m.pop()
    sol([(R*1.01*math.cos(a),CY+R*1.01*math.sin(a)) for a in np.arange(20)*math.pi/10],1.0)
    m.lathe(0,CY,0,[(4.6,0),(4.6,.6),(4.9,.65),(4.9,.8),(4.3,.8),(4.3,.4)],'#e6cfa4',24,0,ST); m.add([(4.3*math.cos(a),CY+4.3*math.sin(a),.62) for a in np.arange(20)*math.pi/10],[tuple(range(20))],W_,0,31)
    m.lathe(0,CY,.3,[(.5,0),(.35,1.2),(1.9,1.7),(2.0,1.85),(.3,1.7),(.25,2.8),(1.0,3.1),(1.05,3.2),(.15,3.1),(.12,3.8),(.001,4.3)],'#efe0bd',14,.1,ST)
    for k in range(12): a=k*math.pi/6+.2; m.lathe(13*math.cos(a),CY+13*math.sin(a),0,[(.6,0),(1.1,.7),(.9,1.5),(.001,2.1)],W_,9,0,GR)
    # ---- Teele Wali Masjid on its mound, open to the chauraha ----
    MX,MY=158,327; wh,wt='#f1eee4','#fbfaf4'
    m.push((MX,MY,0),math.pi/2)      # -y (front) now looks to +x, the chauraha
    m.box(0,2,0,36,30,2.2,'#dcd3bd',0,PL); m.box(0,2,0,36.4,30.4,1.5,'#d08a6c',0,BR)
    m.push((-15,12,2.2)); m.cyl(0,0,0,2.6,2.6,3.6,'#f1eee4',12,0,PL,False); dome(m,0,0,3.6,2.5,'#d9a12f',WH,.05,24,True,1.0,.7); m.pop()
    for k in range(7): m.box(0,-13-.4-k*.42,0,11,.42,2.2-.3*(k+1)+.02,'#e9e2cf',0,ST)
    for (a,b) in ((-18,-5.8),(5.8,18)): m.box((a+b)/2,-12.9,2.2,b-a,.3,.9,wt,0,PL)
    m.push((0,6,2.2))
    for x,w,ow in ((-9.6,7,4),(0,12.2,6.2),(9.6,7,4)): bay(m,x,0,w,8.2 if ow<5 else 9.6,ow,6.2 if ow<5 else 8,'cusp',wh,'#5c6e63',1.8,-6,0,0,PL,PL,'#cfe3d4',12)
    F=[(13.1,-6),(13.1,6),(-13.1,6),(-13.1,-6)]
    for i in range(3): wall(m,F[i],F[i+1],0,[(8.2,.3,.6,'round',1.2)],wh,PL,bw=4,trim=wt,back='#4d5a52')
    m.box(0,0,8.1,26.2,12,.12,'#e9e4d6',0,PL); merlons(m,-13.1,-6.1,-5.9,8.2,wt); merlons(m,6.1,13.1,-5.9,8.2,wt); merlons(m,-6.1,6.1,-5.9,9.6,wt)
    for x,r in ((-8.6,2.9),(0,3.9),(8.6,2.9)): m.cyl(x,0,8.2,r*1.02,r*.98,1.6,wh,20,0,PL,False); dome(m,x,0,9.8,r,'#fffdf6',PL,.03,28,True,1.0)
    for x in (-13.1,13.1): minaret(m,x,-6,-2.2,1.15,31,wt,PL,3)
    m.pop(); m.pop(); sol(rc(MX-17,MX+13,MY-18,MY+18),12)
    # ---- the tiraha: red pyramid island, fenced green with a lamp column, orange boundary wall, Sitapur Road footpath with the pink arch ----
    from shapely.geometry import Polygon as SP, LineString
    G=SP([(193,315),(193,354),(203,372),(207,375),(217,377),(247,373),(252,367),(256,353),(254,342),(221,305),(202,306)]).buffer(-6.2,join_style=2)
    def kerb(m,P,h=.32,w=.45,col='#a8463a'):
        for a,b in zip(P,P[1:]):
            L=math.dist(a,b)
            if L>.05: m.push((*a,0),math.atan2(b[1]-a[1],b[0]-a[0])); m.box(L/2,0,-.02,L+w*.6,w,h,col,0,ST); m.pop()
    Pg=list(G.exterior.coords); kerb(m,Pg); 
    low=G.intersection(SP([(150,290),(300,290),(300,331),(150,331)])); up=G.intersection(SP([(150,335),(300,335),(300,420),(150,420)])).buffer(-1.6,join_style=2)
    ps=lambda g:list(g.exterior.coords)[:-1]
    m.add([(x,y,.2) for x,y in ps(low)],[tuple(range(len(ps(low))))] if SP(ps(low)).exterior.is_ccw else [tuple(range(len(ps(low))))[::-1]],'#e9c3a8',0,PV)
    px,py=208.5,321; m.push((px,py,0),.35)
    for (w,z,h) in ((11,.2,.35),(9.6,.55,.3)): m.box(0,0,z,w,w*.8,h,'#b9523f',0,ST)
    m.add([(-4.4,-3.5,.85),(4.4,-3.5,.85),(4.4,3.5,.85),(-4.4,3.5,.85),(0,0,2.7)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'#c96450',0,ST); m.pop(); sol([(px+c*5.2,py+s_*4.2) for c,s_ in ((-1,-1),(1,-1),(1,1),(-1,1))],1.2)
    U=ps(up); ccw_=SP(U).exterior.is_ccw; m.add([(x,y,.16) for x,y in U],[tuple(range(len(U))) if ccw_ else tuple(range(len(U)))[::-1]],W_,0,GR)
    def fence(m,a,b,col='#6e3a2c',h=1.35):
        L=math.dist(a,b); m.push((*a,0),math.atan2(b[1]-a[1],b[0]-a[0])); n=max(1,round(L/2.4)); w=L/n
        m.box(L/2,0,0,L,.3,.35,'#b9523f',0,ST)
        for z in (.55,h-.08): m.box(L/2,0,z,L,.05,.06,col,.2,WH)
        for i in range(n+1): m.box(i*w,0,.3,.13,.13,h-.1,col,.2,WH)
        for i in range(n*6): m.box((i+.5)*w/6,0,.35,.035,.035,h-.38,col,.2,WH)
        m.pop()
    for a,b in zip(U,U[1:]+U[:1]): fence(m,a,b)
    sol(U,1.4)
    qx,qy=up.centroid.x,up.centroid.y
    m.box(qx,qy,0,2.6,2.6,3.6,'#8f3b2f',0,PL); m.box(qx,qy,3.6,2.9,2.9,.25,'#b9523f',0,PL)
    for a,h,r_ in ((.4,12,2.8),(2.6,10,2.4),(4.6,8.4,2.2)):
        m.lathe(qx,qy,3.8,[(.12,0),(.09,h-6)],'#2b2c2e',8,.3,WH); q0=(qx,qy,h-2.2)
        for i in range(1,8): t=i/7; q=(qx+r_*t**1.6*math.cos(a),qy+r_*t**1.6*math.sin(a),h-2.2+2.2*math.sin(t*math.pi/2)); m.tube(q0,q,.07,'#2b2c2e',6,.3,WH); q0=q
        m.lathe(q0[0],q0[1],h-1.35,[(.001,0),(.5,.04),(.55,.14),(.36,.38),(.1,.6),(.03,1.35)],'#6b5c3c',12,.4,WH)
    for k in range(26):
        a=rn.random()*6.28; d=rn.random()**.5; x,y=qx+19*d*math.cos(a),qy+13*d*math.sin(a)
        from shapely.geometry import Point
        if not up.buffer(-1.5).contains(Point(x,y)) or math.hypot(x-qx,y-qy)<3: continue
        r=.5+.6*rn.random(); m.lathe(x,y,.1,[(r*.7,0),(r*1.2,r*.6),(r,r*1.3),(.001,r*1.8)],W_,8,0,GR)
    # orange boundary wall with brown piers, two runs
    def owall(m,a,b,gate=None):
        L=math.dist(a,b); n=round(L/4.2); w=L/n; m.push((*a,0),math.atan2(b[1]-a[1],b[0]-a[0])); m.box(L/2,0,0,L,.3,2.35,'#ef9c74',0,PL); m.box(L/2,0,0,L,.42,.4,'#8a5140',0,ST); m.box(L/2,0,2.35,L,.5,.16,'#9b5a46',0,ST)
        for i in range(n+1): m.box(i*w,0,0,.5,.52,2.7,'#8a5140',0,PL); m.box(i*w,0,2.7,.64,.66,.12,'#b57a62',0,PL)
        m.pop(); c,s_=(b[0]-a[0])/L,(b[1]-a[1])/L; k=max(1,round(L/20))
        for i in range(k): u0,u1=i*L/k,(i+1)*L/k; sol([(a[0]+c*u-s_*v,a[1]+s_*u+c*v) for u,v in ((u0,-.3),(u1,-.3),(u1,.3),(u0,.3))],2.7)
    for a,b in (((205,290),(219,290.5)),((219,290.5),(231,297)),((231,297),(263,334)),((104,246.5),(150,249)),((150,249),(188,254))): owall(m,a,b)
    # Sitapur Road, left side: white pier wall with iron fence, red kerbed footpath and the pink arch
    X0=185.2
    for i in range(14):
        y=350+i*2.8
        if 367<y<376: continue
        m.box(X0,y,0,.5,.5,2.3,'#f3f0e6',0,PL); m.box(X0,y,2.3,.62,.62,.12,'#d9d3c2',0,PL)
        if 364<y<376 or i==13: continue
        m.box(X0,y+1.4,0,.3,2.3,.85,'#efe9da',0,PL); m.box(X0+.17,y+1.4,.18,.04,1.7,.45,'#c98f6c',0,PL)
        for k in range(8): m.box(X0,y+.4+k*.28,.85,.035,.035,1.25,'#7a4a34',.2,WH)
        m.box(X0,y+1.4,2.0,.05,2.3,.06,'#7a4a34',.2,WH); m.box(X0,y+1.4,1.1,.05,2.3,.06,'#7a4a34',.2,WH)
    sol(rc(X0-.3,X0+.3,349.7,367),2.3); sol(rc(X0-.3,X0+.3,376,387),2.3)
    m.push((X0-1,371.5,0),math.pi/2); pc,pt='#eab59c','#f6d9c4'
    thru(m,0,0,6.6,8.2,4.8,6.6,'round',pc,BK,1.2,-1.2,0,0,PL,WD,pt,9); m.push((0,0,0),math.pi); thru(m,0,0,6.6,8.2,4.8,6.6,'round',pc,BK,1.2,-1.2,0,0,PL,WD,pt,9); m.pop()
    for s_ in (-1,1): m.box(s_*3.9,0,0,1.3,2.9,8.2,pc,0,PL); m.box(s_*3.9,-1.47,1,.8,.08,2.4,pt,0,PL); m.box(s_*3.9,-1.47,4.2,.8,.08,2.4,pt,0,PL)
    m.box(0,0,8.2,9.8,3.3,.35,pt,0,PL); m.box(0,0,8.55,9.2,2.7,.7,pc,0,PL); merlons(m,-4.6,4.6,-1.3,9.25,pt,PL,.9,.7,.2); merlons(m,-4.6,4.6,1.1,9.25,pt,PL,.9,.7,.2); m.pop()
    for s_ in (-1,1): sol(rc(X0-2.5,X0+.5,371.5+s_*3.9-.9,371.5+s_*3.9+.9),8)
    # potters' yard beside the river road: low wall, rows of cement pots
    m.push((150,398,0),.12)
    for (x,y,w,d) in ((0,-7,24,.35),(0,7,24,.35),(-12,0,.35,14)): m.box(x,y,0,w,d,1.1,'#a9998a',0,ST)
    for k in range(46):
        x,y=-10.5+rn.random()*20,-5.6+rn.random()*11; r=.3+.35*rn.random(); m.lathe(x,y,0,[(r*.6,0),(r*.95,r*.9),(r*1.12,r*1.1),(r*1.12,r*1.25),(r*.9,r*1.25),(r*.75,r*.8),(.001,r*.75)],['#cfc6b6','#b9ae9c','#d8d0c2'][k%3],9,0,ST)
        if k%4==0: m.lathe(x,y,r*1.25,[(r*.35,0),(r*.3,r*.5),(r*1.0,r*1.0),(r*1.1,r*1.2),(r*.8,r*1.15),(.001,r*.9)],'#d8d0c2',9,0,ST)
    m.box(9,2.5,0,4.5,4.5,2.5,'#9c8f80',0,RF); m.box(9,2.5,2.5,5.2,5.2,.12,'#7f8a90',0,WH); m.pop()
    # traffic police stands
    for (x,y,a) in ((172,274,.3),(176,268.4,-.2),(201,300,1.0),(189.6,345,1.5),(140,263,math.pi/2),(240,309,.9)):
        m.push((x,y,0),a); stand(m); m.pop(); c,s_=math.cos(a),math.sin(a); sol([(x+c*u-s_*v,y+s_*u+c*v) for u,v in ((-1.2,-.3),(1.2,-.3),(1.2,.3),(-1.2,.3))],1.3)
    # ---- road signs: a gantry before the chauraha and two boards on it ----
    GN,IR='#0f7a45','#8c9196'
    def panel(m,w,h,rows,x=0,z=0):
        m.box(x,0,z,w,.12,h,GN,.15,WH); 
        for (a,b,c,d) in ((x,z+.09,w-.16,.05),(x,z+h-.14,w-.16,.05)): m.box(a,-.065,b,c,.02,d,W_,.2,WH)
        for s in (-1,1): m.box(x+s*(w/2-.1),-.065,z+.09,.05,.02,h-.2,W_,.2,WH)
        for i,(t,sz) in enumerate(rows): text(m,t,x,z+h*(1-(i+.5)/len(rows)),sz,W_,-.075)
    def arrow(m,x,z,a):
        P=[(-.09,-.55),(.09,-.55),(.09,.1),(.34,.1),(0,.6),(-.34,.1),(-.09,.1)]; c,s=math.cos(a),math.sin(a); m.add([(x+u*c-v*s,-.08,z+u*s+v*c) for u,v in P],[tuple(range(7))],W_,.2,WH)
    m.push((120,RY,0),-math.pi/2)
    for x in (-13.4,13.4): m.lathe(x,0,0,[(.3,0),(.3,.4),(.2,.5),(.17,7.6)],IR,8,.3,WH); sol([(120+u,RY-x+v) for u,v in ((-.3,-.3),(.3,-.3),(.3,.3),(-.3,.3))],7)
    for z in (6.0,7.5): m.tube((-13.4,0,z),(13.4,0,z),.1,IR,6,.3,WH)
    for i in range(18): m.tube((-13.4+i*1.489,0,6 if i%2 else 7.5),(-13.4+(i+1)*1.489,0,7.5 if i%2 else 6),.05,IR,4,.3,WH)
    m.push((0,-.2,0)); panel(m,7.6,2.3,[('SITAPUR ROAD',.82),('Pakka Pul',.6)],-8.2,5.7); panel(m,7.6,2.3,[('LUCKNOW SHEHAR',.76),('Hazratganj  Charbagh',.56)],1.2,5.7); arrow(m,-11.3,6.45,.5); arrow(m,4.3,6.45,-1.1); m.pop()
    m.push((0,.2,0),math.pi); panel(m,7.6,2.3,[('BARA IMAMBARA',.78),('Rumi Darwaza',.64)],-7.4,5.7); m.pop(); m.pop()
    for (x,y,a,rows) in ((184.5,372,0,[('SITAPUR ROAD',.62),('Pakka Pul',.46)]),(262,331,-math.pi/2+.35,[('LUCKNOW SHEHAR',.56),('Hazratganj',.46)]),(207,291,-.4,[('BARA IMAMBARA',.58),('Rumi Darwaza',.48)])):
        m.push((x,y,0),a)
        for s in (-1.9,1.9): m.tube((s,.1,0),(s,.1,4.2),.08,IR,6,.3,WH)
        panel(m,5.6,1.6,rows,0,2.7); m.pop()
    # traffic lights
    for (x,y,a) in ((184,289,-math.pi/2-.4),(186,356,math.pi),(258,362,math.pi/2),(226,297,.6)):
        m.push((x,y,0),a); m.lathe(0,0,0,[(.18,0),(.18,.4),(.09,.5),(.08,5.2)],'#2b2d30',8,.3,WH); m.tube((0,0,5.1),(3.2,0,5.4),.06,'#2b2d30',6,.3,WH)
        for (u,z) in ((0,3.2),(3.1,4.5)):
            m.box(u,-.1,z,.42,.34,1.2,'#1c1e20',.2,WH)
            for i,c in enumerate(('#19e06a','#5a4a12','#5a1612')): m.lathe(0,0,0,[(.001,0)],c,3) if 0 else m.add([(u+.13*math.cos(t),-.28,z+.24+i*.36+.13*math.sin(t)) for t in np.arange(10)*math.pi/5],[tuple(range(10))],c,.6,WH)
        m.pop()
        c,s=W(x,y); HU.append([[round(v,2) for v in (c-.2,s-.2,c+.2,s-.2,c+.2,s+.2,c-.2,s+.2)],5])
def weather(m,only=None):   # two hundred years of rain: broad patches, darker under ledges and near the ground
    V=np.array(m.v)
    for i,f in enumerate(m.f):
        if m.l[i]!=WH or m.g[i]>0: continue
        c=V[f].mean(0); x,y,z=c; u=x+y
        if only and not only(x,y): continue
        n=.5+.5*math.sin(u*.55+2.1*math.sin(z*.4+u*.13))*math.sin(z*.8+1.7*math.sin(u*.31)); n2=.5+.5*math.sin(u*2.3+z*1.7)
        k=1-.26*n**2-.07*n2; hz=z-1.6 if abs(y)<30 else z
        q=max(0,1-hz/2.2); col=np.array(m.c[i])*k
        m.c[i]=tuple(col*(1-.38*q)+np.array([.36,.17,.1])*col.mean()*.55*q)
def out(key,fn,extra=None,floor=.42):
    reset(); m=M(); fn(m); weather(m,None if key!='azad' else (lambda x,y:x<112 and 272<y<300)); o=m.obj(key); e=export(o,True,floor); e['x'],e['z'],e['h']=OX,OZ,H_
    if extra: e.update(extra())
    p='/home/claude/game/data/lm_%s.json'%key; json.dump(e,open(p,'w')); print(key,e['n'],e['t'],os.path.getsize(p)//1024,'KB')
for k in (sys.argv[1:] or ENV if 0 else os.environ.get('LM_','bara,imam,azad').split(',')):
    if k=='bara': out('bara',hall,lambda:dict(lg=1,sol=[[[round(c,2) for p in q for c in W(*p)],1.6] for q in (rc(-56.3,-55.3,-35,37.8),rc(55.3,56.3,-35,37.8),rc(-56.3,56.3,-35.3,-34.3))]))
    if k=='imam': out('imam',complex_)
    if k=='azad': out('azad',road,lambda:dict(sol=HU,mat=1))
