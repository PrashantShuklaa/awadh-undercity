import sys; sys.argv=[sys.argv[0]]
exec(open('/home/claude/bl/landmarks.py').read().split("if __name__=='__main__':")[0])
# Husainabad Ghanta Ghar (1881, 67 m) and the ground round it: paved square, brick-edged grass terraces, palms, lamps,
# Husainabad Talab with its ghats, the Picture Gallery (baradari) and Satkhanda
BRK='#ffdcc4'; BRD='#ffd2b6'; WS='#f1e9da'; DK='#231b18'; CU='#c07a42'; CUD='#a8652f'; STN='#d9cdb6'
def faces(m,fn):
    for k in range(4): m.push((0,0,0),k*math.pi/2); fn(m); m.pop()
def prism(m,z0,z1,w0,w1,col,lay,top=False):
    a,b=w0/2,w1/2; v=[(-a,-a,z0),(a,-a,z0),(a,a,z0),(-a,a,z0),(-b,-b,z1),(b,-b,z1),(b,b,z1),(-b,b,z1)]
    f=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]+([(4,5,6,7)] if top else []); m.add(v,f,col,0,lay)
def slab(m,z,h,w,col=WS,lay=ST): m.box(0,0,z,w,w,h,col,0,lay)
def frieze(m,z,h,w,col=WS):  # white carved band: thin slab + a row of tiny dark diamonds
    slab(m,z,h,w+.12,col)
    def f(m):
        n=int(w/.35)
        for i in range(n):
            x=-w/2+(i+.5)*w/n; c=z+h/2; d=h*.28; m.add([(x-d,-w/2-.07,c),(x,-w/2-.07,c-d),(x+d,-w/2-.07,c),(x,-w/2-.07,c+d)],[(0,1,2,3)],'#7a6e62',0,ST)
    faces(m,f)
def wallface(m,z0,z1,w,ops,col=BRK,lay=BR,depth=.45):
    """one square stage: four walls (each facing out) with real recessed openings; ops: list of (x, ow, oh, kind, sill, back)"""
    def f(m):
        xs=sorted(ops,key=lambda o:o[0]); L=-w/2; h=z1-z0; edges=[]
        for (x,ow,oh,kind,sill,back) in xs:
            bw=ow+.5; a,b=x-bw/2,x+bw/2
            if a>L+.01: m.add([(L,-w/2,z0),(a,-w/2,z0),(a,-w/2,z1),(L,-w/2,z1)],[(0,1,2,3)],col,0,lay)
            bay(m,x,z0,bw,h,ow,oh,kind,col,back,depth,-w/2,sill,0,lay,WD,WS,10); L=b
        if L<w/2-.01: m.add([(L,-w/2,z0),(w/2,-w/2,z0),(w/2,-w/2,z1),(L,-w/2,z1)],[(0,1,2,3)],col,0,lay)
    faces(m,f)
def dial(m,z,w,R=2.15):
    def f(m):
        y=-w/2-.12; t=np.linspace(0,2*math.pi,97)[:-1]; P=[(R*(1+.07*math.cos(12*a))*math.cos(a),z+R*(1+.07*math.cos(12*a))*math.sin(a)) for a in t]
        m.add([(x,y,zz) for x,zz in P]+[(x,y+.12,zz) for x,zz in P],[tuple(range(96))[::-1]]+[(i,(i+1)%96,96+(i+1)%96,96+i) for i in range(96)],'#fffaf0',.35,PL)
        m.add([(.62*R*math.cos(a),y-.02,z+.62*R*math.sin(a)) for a in t[::4]],[tuple(range(24))[::-1]],'#fffaf0',.35,PL)
        for h in range(12):
            a=h*math.pi/6; c,s=math.sin(a),math.cos(a); r0,r1=.72*R,.86*R; wd=.035
            for o in (((-wd*1.6,0),(wd*1.6,0)) if h%3 else ((-wd*3,0),(0,0),(wd*3,0))):
                m.add([(r0*c+o[0]*s-wd*s,y-.03,z+r0*s-o[0]*c+wd*c),(r0*c+o[0]*s+wd*s,y-.03,z+r0*s-o[0]*c-wd*c),(r1*c+o[0]*s+wd*s,y-.03,z+r1*s-o[0]*c-wd*c),(r1*c+o[0]*s-wd*s,y-.03,z+r1*s-o[0]*c+wd*c)],[(0,1,2,3)],DK,.2,WH)
        m.add([(.3*R*math.cos(a),y-.03,z+.3*R*math.sin(a)) for a in t[::6]],[tuple(range(16))[::-1]],'#3a2f28',.3,WH)
        for i in range(0): a=i*math.pi/4; m.add([(0,y-.04,z),(.27*R*math.cos(a-.2),y-.04,z+.27*R*math.sin(a-.2)),(.27*R*math.cos(a+.2),y-.04,z+.27*R*math.sin(a+.2))],[(0,1,2)],'#e8e0cc',.3,WH)
        for (a,l,wd) in ((2.2,.55,.09),(-.6,.8,.06)): c,s=math.sin(a),math.cos(a); m.add([(-wd*s,y-.06,z+wd*c),(wd*s,y-.06,z-wd*c),(l*R*c+wd*s*.3,y-.06,z+l*R*s-wd*c*.3),(l*R*c-wd*s*.3,y-.06,z+l*R*s+wd*c*.3)],[(0,1,2,3)],'#15110f',.4,WH)
    faces(m,f)
def lattice(m,z0,z1,w):
    def f(m):
        y=-w/2-.04; n=10; dx=w/n; rows=int((z1-z0)/(dx*.8))
        for j in range(rows):
            for i in range(n):
                x=-w/2+(i+.5+(j%2)*.5)*dx
                if x>w/2-dx*.3: continue
                c=z0+(j+.5)*(z1-z0)/rows; a=dx*.32; b=(z1-z0)/rows*.42
                m.add([(x-a,y,c),(x,y,c-b),(x+a,y,c),(x,y,c+b)],[(0,1,2,3)],DK,0,WD)
                m.add([(x-a*.55,y-.02,c),(x,y-.02,c-b*.55),(x+a*.55,y-.02,c),(x,y-.02,c+b*.55)],[(0,1,2,3)],'#e4d8c2',0,ST)
    faces(m,f)
def corbels(m,z,w,n=4,d=.35,col=STN):
    def f(m):
        for i in range(n): x=-w/2+(i+.5)*w/n; m.box(x,-w/2-d/2,z,.32,d,.35,col,0,ST); m.box(x,-w/2-d*.3,z-.25,.24,d*.6,.25,col,0,ST)
    faces(m,f)
def cdome(m,x,y,z,r,scales=True):
    m.cyl(x,y,z,r*.95,r*.95,r*.35,BRK,10,0,BR); z+=r*.35; m.cyl(x,y,z,r*1.08,r*1.08,r*.1,WS,12,0,ST); z+=r*.1
    m.lathe(x,y,z,[(r,0),(r*1.12,r*.3),(r*1.1,r*.6),(r*.85,r*.98),(r*.5,r*1.3),(r*.2,r*1.5),(r*.06,r*1.62),(.001,r*1.66)],CU,16 if r>1 else 10,.55,WH,.035 if scales else 0)
    m.lathe(x,y,z+r*1.6,[(r*.1,0),(r*.14,r*.1),(r*.05,r*.25),(r*.09,r*.35),(.001,r*.6)],CUD,6,.6,WH)
@lm('clock',-2184,-2323,60)
def clock(m):
    m.pop(); m.push((0,0,0),math.radians(-26.87))
    # ---------- the square: herringbone-paved, raised a little, stone kerb ----------
    S=74; m.box(0,0,-.2,S,S,.28,'#b29a86',0,PV); m.box(0,0,-.2,S+.6,S+.6,.24,STN,0,ST)
    for i,(a,h) in enumerate(((13.6,.3),(12.4,.3),(11.2,.3))): m.box(0,0,.08+i*.3,a,a,h,STN,0,ST)
    z=.98
    # ---------- tower ----------
    m.box(0,0,z,9.6,9.6,.5,STN,0,ST); m.box(0,0,z+.5,9.3,9.3,.35,STN,0,ST); z+=.85
    prism(m,z,10.6,9.2,7.6,BRD,BR); z=10.6
    # bracketed balcony with lattice parapet
    corbels(m,z-.9,7.6,5,.9); m.box(0,0,z,9.4,9.4,.32,STN,0,ST); z+=.32
    def bal(m):
        m.box(0,-4.55,z,9.2,.22,1.05,WS,0,ST)
        for i in range(9): x=-4.1+i*1.025; m.add([(x-.3,-4.67,z+.52),(x,-4.67,z+.25),(x+.3,-4.67,z+.52),(x,-4.67,z+.8)],[(0,1,2,3)],'#6a5a4c',0,ST)
    faces(m,bal); m.box(0,0,z+1.05,9.4,9.4,.14,STN,0,ST)
    wallface(m,z,z+5.4,7.2,[(0,2.2,4.4,'round',.5,'#2a201c')]);
    def tr(m):  # round tracery in the arch head
        y=-3.62; c=z+3.8; t=np.linspace(0,2*math.pi,25)[:-1]
        m.add([(.95*math.cos(a),y,c+.95*math.sin(a)) for a in t]+[(.78*math.cos(a),y,c+.78*math.sin(a)) for a in t],[(i,(i+1)%24,24+(i+1)%24,24+i) for i in range(24)],WS,0,ST)
        for a in (0,math.pi/2,math.pi/4,-math.pi/4): m.add([(-.85*math.cos(a)-.04*math.sin(a),y,c-.85*math.sin(a)+.04*math.cos(a)),(.85*math.cos(a)-.04*math.sin(a),y,c+.85*math.sin(a)+.04*math.cos(a)),(.85*math.cos(a)+.04*math.sin(a),y,c+.85*math.sin(a)-.04*math.cos(a)),(-.85*math.cos(a)+.04*math.sin(a),y,c-.85*math.sin(a)-.04*math.cos(a))],[(0,1,2,3)],WS,0,ST)
        m.box(0,y+.02,z+2.75,2.9,.18,.16,WS,0,ST)
    faces(m,tr); z+=5.4
    # the long plain shaft, a little tapered
    prism(m,z,38.0,7.2,6.55,BRK,BR); corbels(m,36.9,6.55,5,.3,BRK); z=38.0
    frieze(m,z,.45,6.6); z+=.45
    prism(m,z,z+3.3,6.6,6.6,BRK,BR); lattice(m,z+1.15,z+3.3,6.6)
    wallface(m,z,z+1.15,6.6,[(-6.6/2+(i+.5)*6.6/9,.32,.85,'point',.1,'#1c1614') for i in range(9)],depth=.2); z+=3.3
    frieze(m,z,.45,6.6); z+=.45
    # clock stage
    prism(m,z,z+5.4,6.6,6.6,BRK,BR); dial(m,z+2.7,6.6); z+=5.4
    frieze(m,z,.4,6.7); corbels(m,z-.3,6.6,4,.25,STN); z+=.4
    # belfry: big round arch between two slim niches, white impost band
    wallface(m,z,z+4.3,6.4,[(-2.1,.55,2.3,'round',.9,'#1e1714'),(0,1.9,3.5,'round',.4,'#181210'),(2.1,.55,2.3,'round',.9,'#1e1714')])
    def imp(m): m.box(0,-3.24,z+2.0,6.5,.1,.22,WS,0,ST)
    faces(m,imp); z+=4.3
    slab(m,z,.3,6.7,STN); z+=.3
    # gallery: five lattice-filled pointed arches, deep overhanging cornice
    wallface(m,z,z+3.2,6.0,[(-2.4+i*1.2,.7,2.5,'point',.35,'#231a16') for i in range(5)],depth=.35)
    def lat(m):
        for i in range(5):
            x=-2.4+i*1.2
            for s in (-1,1): m.add([(x-.3*s,-3.02,z+.45),(x-.24*s,-3.02,z+.45),(x+.3*s,-3.02,z+2.3),(x+.24*s,-3.02,z+2.3)],[(0,1,2,3)],'#6e4a36',0,BR)
    faces(m,lat); z+=3.2
    m.box(0,0,z,6.6,6.6,.25,WS,0,ST); m.box(0,0,z+.25,7.2,7.2,.45,STN,0,ST); m.box(0,0,z+.7,6.9,6.9,.35,BRK,0,BR); z+=1.05
    for sx in (-1,1):
        for sy in (-1,1): cdome(m,sx*2.85,sy*2.85,z,.62)
    # lantern
    wallface(m,z,z+2.8,3.3,[(0,1.15,2.0,'round',.35,'#1a1311')],depth=.4); z+=2.8
    m.box(0,0,z,3.7,3.7,.3,STN,0,ST); z+=.3
    for sx in (-1,1):
        for sy in (-1,1): cdome(m,sx*1.5,sy*1.5,z,.33,False)
    m.cyl(0,0,z,1.45,1.45,.75,BRK,12,0,BR)
    for k in range(12): a=k*math.pi/6; m.box(1.46*math.cos(a),1.46*math.sin(a),z+.15,.14,.14,.45,DK,0,WD)
    z+=.75; m.cyl(0,0,z,1.6,1.6,.12,WS,16,0,ST); z+=.12
    m.lathe(0,0,z,[(1.45,0),(1.68,.45),(1.66,.9),(1.38,1.4),(.95,1.85),(.5,2.15),(.18,2.32),(.001,2.38)],CU,22,.55,WH,.04); z+=2.3
    m.lathe(0,0,z,[(.16,0),(.22,.2),(.1,.45),(.17,.6),(.06,.8),(.06,1.6),(.001,2.3)],CUD,8,.6,WH)
    t=np.linspace(0,2*math.pi,17)
    for i in range(16): m.tube((.42*math.cos(t[i]),0,z+1.2+.42*math.sin(t[i])),(.42*math.cos(t[i+1]),0,z+1.2+.42*math.sin(t[i+1])),.035,CUD,4,.6,WH); m.tube((0,.42*math.cos(t[i]),z+1.2+.42*math.sin(t[i])),(0,.42*math.cos(t[i+1]),z+1.2+.42*math.sin(t[i+1])),.035,CUD,4,.6,WH)
    m.add([(-.5,0,z+2.2),(.45,0,z+2.35),(.1,0,z+2.6),(-.2,0,z+2.45)],[(0,1,2,3),(3,2,1,0)],'#3a332c',.3,WH)
    # ---------- round the square: paved apron from the road right up to the steps, low kerbed lawns on the other sides ----------
    m.box(12,-60.5,0,100,47,.1,'#e6cdb9',0,PV)
    for i in range(5): m.box(12,-80+i*10,.1,100,.35,.012,'#8d6a58',0,ST)
    for i in range(9): m.box(-32+i*11,-60.5,.1,.35,46,.012,'#8d6a58',0,ST)
    for (x,y,w,d) in ((0,S/2+9,S*.86,12),(S/2+13,4,9,S*.8)):
        for (cx_,cy_,w_,d_) in ((x,y-d/2,w+.4,.4),(x,y+d/2,w+.4,.4),(x-w/2,y,.4,d),(x+w/2,y,.4,d)): m.box(cx_,cy_,0,w_,d_,.34,'#c97f62',0,BR)
    # royal palms and tall lamps along the other two sides
    def palm(x,y,h):
        if x<0: x-=3.5
        m.cyl(x,y,0,.42,.3,h,'#b8b0a2',10,0,ST); m.cyl(x,y,h-2.2,.34,.32,2.2,'#7d9a4c',10,0,GR)
        for k in range(9):
            a=k*2*math.pi/9; d=(math.cos(a),math.sin(a)); P=[(x,y,h)]
            for q in range(1,6): t=q/5; P.append((x+d[0]*4.2*t,y+d[1]*4.2*t,h+1.2*t-2.6*t*t))
            for q in range(5):
                (x0,y0,z0),(x1,y1,z1)=P[q],P[q+1]; wd=.55*math.sin(math.pi*(q+.5)/5)+.1; px,py=-d[1]*wd,d[0]*wd
                m.add([(x0-px,y0-py,z0),(x1-px,y1-py,z1),(x1+px,y1+py,z1),(x0+px,y0+py,z0)],[(0,1,2,3),(3,2,1,0)],'#4f7d2c',0,GR)
    for s in (-1,1):
        for i in range(6): palm(s*(S/2+3),-S/2+6+i*(S-12)/5,rr(12.5,14.5) if 0 else 13+(i%3)*.8)
    for (x,y) in ((S/2-2,S/2-2),(-S/2+2,S/2-2),(S/2-2,-S/2+2),(-S/2+2,-S/2+2),(0,S/2-1.5),(0,-S/2+1.5),(S/2-1.5,0),(-S/2+1.5,0)):
        m.cyl(x,y,0,.22,.12,11,'#2b2b2d',8,.3,WH); m.box(x,y,11,1.4,.25,.12,'#2b2b2d',.3,WH)
        for o in (-.6,.6): m.lathe(x+o,y,10.85,[(.001,-.3),(.28,-.15),(.3,0),(.001,.05)],'#f5edd5',8,.6,WH)
    # ---------- Husainabad Talab: eight sided tank with ghats all round; Picture Gallery on its north, Satkhanda to the west ----------
    TX,TY,A,B=-84,-35,30,21.5
    def octo(a,b): c=.42; return [(-a*c,-b),(a*c,-b),(a,-b*c),(a,b*c),(a*c,b),(-a*c,b),(-a,b*c),(-a,-b*c)]
    def ring(a0,b0,a1,b1,z0,z1,col,lay):
        P,Q=octo(a0,b0),octo(a1,b1)   # P outer, Q inner: tread and the riser that looks at the water
        for k in range(8):
            l=(k+1)%8; m.add([(*P[k],z1),(*P[l],z1),(*Q[l],z1),(*Q[k],z1),(*Q[k],z0),(*Q[l],z0)],[(0,1,2,3),(3,2,5,4)],col,0,lay)
    m.push((TX,TY,0)); H0=1.5
    P=octo(A+1.2,B+1.2)
    for k in range(8):
        l=(k+1)%8; m.add([(*P[k],0),(*P[l],0),(*P[l],H0),(*P[k],H0)],[(0,1,2,3)],'#c98a6c',0,BR)
    ring(A+1.2,B+1.2,A,B,H0-.2,H0,'#e2d4ba',ST)
    for i in range(6): ring(A-i*1.15,B-i*1.15,A-(i+1)*1.15,B-(i+1)*1.15,H0-.2*(i+2),H0-.2*(i+1),'#d9c6a6' if i%2 else '#cbb48f',ST)
    W=octo(A-5,B-5); m.add([(x,y,.42) for x,y in W],[tuple(range(8))],'#ffffff',0,31)
    P=octo(A+.9,B+.9)
    for k in range(8):
        p,q=P[k],P[(k+1)%8]; L=math.dist(p,q); n=max(2,round(L/2.4))
        for i in range(n):
            t=i/n; m.box(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,H0,.32,.32,1.05,'#c2694c',0,BR); m.box(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,H0+1.05,.42,.42,.1,STN,0,ST)
        m.push((p[0],p[1],H0),math.atan2(q[1]-p[1],q[0]-p[0]))
        for zz_ in (.25,.55,.85): m.box(L/2,0,zz_,L,.07,.07,'#2c2c2c',.3,WH)
        m.pop()
    for (x,y) in ((A*.86,B*.86),(-A*.86,B*.86)): chhatri(m,x,y,H0,1.5,'#d98f6c',PL)
    m.pop()
    # Picture Gallery (baradari, 1842): red brick, twelve doorways below, arches above, looking over the tank
    m.push((TX,9.5,0)); PG,PT='#d9805c','#f6e2c4'
    m.box(0,0,0,52,19,1.2,STN,0,ST)
    for i in range(4): m.box(0,-9.5-.35*(4-i)+.17,0,12,.36,.3*(i+1)-.02,STN,0,ST)
    block(m,rect(47,15),1.2,[(6.4,.7,.84,'cusp',0),(5.4,.62,.82,'cusp',.6)],PG,PL,bw=3.9,trim=PT,back='#3a2219',par='m')
    for x in [(-23.5+3.9167*i) for i in range(13)]:
        m.cyl(x,-7.6,1.2,.3,.27,11.8,PT,8,0,PL)
        if i: m.lathe(x,-7.6,13,[(.3,0),(.42,.2),(.3,.5),(.001,.9)],PT,8,.2,PL)
    for sx in (-1,1):
        for sy in (-1,1): chhatri(m,sx*22.3,sy*6.4,13,1.6,PG,PL,dc=PT)
    m.pop()
    # Satkhanda: unfinished watch tower, four diminishing eight-sided storeys
    m.push((-148,-30,0)); zz=0
    for k,(r,h) in enumerate(((8.6,6.6),(7.6,6),(6.6,5.4),(5.6,4.8))):
        P=[(r*math.cos(a+math.pi/8),r*math.sin(a+math.pi/8)) for a in np.arange(8)*math.pi/4]
        block(m,P,zz,[(h,.55,.8,'round',.4)],'#cf8a66',PL,roof=True,bw=r*.76,trim='#f0dcbc',back='#2e2620')
        zz+=h; m.cyl(0,0,zz-.15,r*1.08,r*1.08,.3,'#e6cfae',8,0,ST,False,math.pi/8)
    m.pop()

import os
reset(); x,z_,fn=LM['clock']; mm=fn(); o=mm.obj('clock'); e=export(o); e['x'],e['z']=x,z_
json.dump(e,open('/tmp/lm_clock_new.json','w')); print('clock',e['n'],e['t'],os.path.getsize('/tmp/lm_clock_new.json')//1024,'KB')
