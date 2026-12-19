# AKKI's superbike "Aandhi 1000": long-nose sport tourer, candy red + black, gold wheels, twin cans.
# Authored in game coordinates (x right, y up, z forward) and turned to Blender (x, -z, y) on the way in.
import sys; sys.path.insert(0,'/home/claude/bl')
import landmarks as L, vehicles as V, json, math, numpy as np
from mb import *
R='#5ccf1e'; R2='#2f7a10'; K='#121216'; G='#c9a13a'; RIM='#151517'; S='#c9cdd0'; DK='#2b2c31'; SM='#1a242b'; WH=30
def g(p): return (p[0],-p[2],p[1])
def sup(m,prof,ring=16,col=R,gl=.95): V.sup(m,[(-z,y,w,h,p) for z,y,w,h,p in prof],ring,col,gl)
def pipe(m,P,r,col,gl=.8,n=10,seg=6): V.pipe(m,[g(p) for p in P],r,col,gl,n,seg)
def tube(m,p,q,r,col,n=8,gl=.8): m.tube(g(p),g(q),r,col,n,gl,WH)
def ball(m,x,y,z,rx,ry,rz,col,gl=.3,n=12): V.ball(m,x,-z,y,rx,rz,ry,col,gl,n)
def box(m,x,y,z,w,h,d,col,gl=.3): m.box(x,-z,y-h/2,w,d,h,col,gl,WH)   # centre x,y,z ; sizes w(x) h(y) d(z)
def mirror(f): return [(-p[0],p[1],p[2]) for p in f]

def body():
    m=M(); W='#f2f2ee'
    # sharp shell: low beak, tall tank, seat dip, upswept tail
    sup(m,[(1.00,.74,.012,.012,.6),(.95,.76,.09,.05,.5),(.86,.79,.16,.09,.45),(.74,.81,.22,.13,.45),(.60,.80,.245,.16,.45),(.46,.80,.24,.16,.5),(.30,.84,.22,.14,.55),(.14,.86,.21,.12,.55),(.00,.82,.18,.09,.6),(-.10,.79,.15,.07,.6),(-.30,.82,.14,.07,.6),(-.50,.90,.13,.07,.55),(-.68,.98,.10,.06,.55),(-.82,1.04,.05,.035,.6),(-.88,1.06,.01,.01,.7)],20)
    sup(m,[(-.04,.88,.05,.02,.6),(-.08,.875,.12,.03,.5),(-.26,.88,.135,.03,.5),(-.42,.94,.11,.025,.5),(-.46,.96,.05,.02,.6)],12,K,.2)   # seat
    sup(m,[(.97,.765,.05,.02,.6),(.93,.77,.13,.03,.5),(.87,.785,.17,.03,.5)],12,K,1)                                          # dark nose band
    for s in (-1,1): ball(m,s*.075,.772,.935,.06,.014,.035,'#fdf6dc',1,10)                                                   # slit eyes
    sup(m,[(.82,.88,.09,.02,.6),(.72,.95,.13,.025,.6),(.63,.985,.11,.015,.6)],12,SM,1)                                       # screen
    sup(m,[(.68,.55,.19,.2,.45),(.50,.50,.25,.24,.45),(.30,.47,.255,.22,.45),(.12,.48,.23,.19,.5),(-.02,.53,.16,.13,.55)],20)  # side fairing
    sup(m,[(.56,.31,.15,.06,.6),(.26,.27,.19,.07,.6),(-.02,.30,.15,.06,.6)],14,K,.4)                                           # belly
    for s in (-1,1):
        pipe(m,[(s*.25,.71,.62),(s*.27,.62,.36),(s*.262,.52,.12)],.012,K,.5,6); pipe(m,[(s*.24,.74,.6),(s*.265,.67,.34),(s*.25,.58,.1)],.006,W,1,6)   # decal slashes
        pipe(m,[(s*.15,.84,-.2),(s*.13,.93,-.52),(s*.08,1.0,-.78)],.008,K,.5,6); pipe(m,[(s*.155,.87,-.22),(s*.135,.95,-.5)],.005,W,1,6)
        for k in range(3): box(m,s*.26,.44+k*.04,.42-k*.03,.012,.016,.14,K,.2)
        tube(m,(s*.22,.86,.60),(s*.31,.92,.62),.01,K,6); ball(m,s*.335,.925,.62,.03,.04,.055,K,.6,10)
        ball(m,s*.19,.8,.86,.028,.016,.024,'#f08a1d',.9,8)
    sup(m,[(-.80,1.02,.04,.01,.7),(-.87,1.04,.015,.008,.8)],8,'#e2141c',1)                                                    # tail lamp
    pipe(m,[(0,.92,-.74),(0,.74,-.9),(0,.6,-.95)],.012,K,.3); box(m,0,.58,-.96,.16,.1,.012,'#e8e6dc',.2)
    for s in (-1,1): tube(m,(s*.05,.86,-.84),(s*.12,.86,-.86),.008,K,5); ball(m,s*.135,.86,-.865,.025,.018,.03,'#f08a1d',.9,8)
    box(m,0,.33,.18,.28,.2,.44,DK,.5)
    for s in (-1,1): pipe(m,[(s*.14,.74,.42),(s*.17,.62,.08),(s*.15,.55,-.12)],.026,R2,.9,10)                                 # frame spar
    for s in (-1,1):
        pipe(m,[(s*.12,.43,-.12),(s*.13,.37,-.40),(s*.135,.305,-.66)],[.034,.03,.024],K,.7,10)
    tube(m,(0,.58,-.16),(0,.40,-.34),.026,R,10,.9)                                                                           # green spring
    # one short muffler, right side, angled up
    pipe(m,[(.08,.30,.38),(.15,.24,.16),(.18,.28,-.12),(.2,.42,-.4)],.034,'#4a4448',.9,10)
    tube(m,(.2,.43,-.38),(.215,.6,-.8),.066,'#2b2c31',16,.8); tube(m,(.215,.6,-.8),(.217,.605,-.83),.05,S,16,1)
    for s in (-1,1): tube(m,(s*.1,.38,-.2),(s*.23,.38,-.2),.012,S,6); tube(m,(s*.2,.38,-.2),(s*.26,.38,-.2),.018,K,6)
    return m

def fork():
    m=M(); top=(.98,.47); ax=(.30,.72)
    for s in (-1,1):
        tube(m,(s*.095,ax[0],ax[1]),(s*.095,top[0],top[1]),.025,'#d6d8da',12,.95)
        tube(m,(s*.095,ax[0]-.03,ax[1]+.01),(s*.095,.62,.625),.034,K,12,.6)
        box(m,s*.10,.37,.66,.03,.09,.05,R,.9)                                   # calipers
        tube(m,(s*.10,.975,.45),(s*.29,.962,.37),.014,S,8); tube(m,(s*.27,.958,.375),(s*.375,.952,.33),.021,K,10,.1)
        tube(m,(s*.3,.975,.39),(s*.31,.99,.42),.008,K,5)
    box(m,0,.99,.47,.26,.04,.08,K,.5); box(m,0,1.0,.505,.16,.05,.06,'#2c3a44',.9)
    # front fender hugging the wheel
    r=.345; v=[]; A=np.linspace(math.radians(25),math.radians(150),13)
    for t in A:
        for x,d in ((-.07,-.02),(-.05,.012),(0,.02),(.05,.012),(.07,-.02)): v.append(g((x,ax[0]+(r+d)*math.sin(t),ax[1]+(r+d)*math.cos(t))))
    f=[(i*5+k,i*5+k+1,(i+1)*5+k+1,(i+1)*5+k) for i in range(len(A)-1) for k in range(4)]
    m.add(v,f,R,1,WH,True)
    v2=[];[v2.append(g((x,ax[0]+(r+d-.008)*math.sin(t),ax[1]+(r+d-.008)*math.cos(t)))) for t in A for x,d in ((-.07,-.02),(-.05,.012),(0,.02),(.05,.012),(.07,-.02))]; m.add(v2,[q[::-1] for q in f],R,1,WH,True)
    return m

def wheel(r,w,front):
    m=M(); n=36
    def ring(prof,col,gl,flip=False):
        v=[]
        for q,o in prof:
            for k in range(n): a=2*math.pi*k/n; v.append((o,q*math.cos(a),q*math.sin(a)))
        f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]
        m.add(v,[q[::-1] for q in f] if flip else f,col,gl,WH,True)
    ring([(r*.76,-w*.40),(r*.92,-w*.5),(r,-w*.3),(r*1.004,0),(r,w*.3),(r*.92,w*.5),(r*.76,w*.40)],'#1a191b',.1)
    ring([(r*.77,-w*.36),(r*.7,-w*.28),(r*.7,w*.28),(r*.77,w*.36)],RIM,.9,True); ring([(r*.705,-w*.2),(r*.695,-w*.2),(r*.695,w*.2),(r*.705,w*.2)],R,1,True)
    for k in range(6):                                                         # split gold spokes
        a=2*math.pi*k/6
        for d in (-.13,.13): m.tube((0,.05*math.cos(a+d*3),.05*math.sin(a+d*3)),(0,r*.71*math.cos(a+d),r*.71*math.sin(a+d)),.012,RIM,6,.9,WH)
    m.tube((-w*.35,0,0),(w*.35,0,0),.055,'#2a2b2f',14,.8,WH)
    for x in ((-.075,.075) if front else (-.085,)):                             # brake discs
        v=[];
        for rr_ in (r*.5,r*.32):
            for k in range(n): a=2*math.pi*k/n; v.append((x,rr_*math.cos(a),rr_*math.sin(a)))
        f=[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]; m.add(v,f,'#8d9296',.9,WH); m.add(v,[q[::-1] for q in f],'#8d9296',.9,WH)
    if not front:
        v=[];
        for rr_ in (r*.36,r*.28):
            for k in range(24): a=2*math.pi*k/24; v.append((.09,rr_*math.cos(a),rr_*math.sin(a)))
        f=[(k,(k+1)%24,24+(k+1)%24,24+k) for k in range(24)]; m.add(v,f,'#8d9296',.9,WH); m.add(v,[q[::-1] for q in f],'#8d9296',.9,WH)
    return m

out={}
def put(k,m,ao=True): L.reset(); o=m.obj(k); e=L.export(o,ao,.5,800); out[k]=e; print(k,e['n'],e['t'],flush=True)
if __name__=='__main__' or True:
    import sys
    if 'view' not in sys.argv:
        put('ng_body',body()); put('ng_fork',fork()); put('ng_wf',wheel(.30,.12,True)); put('ng_wr',wheel(.305,.17,False))
        d=json.load(open('/home/claude/game/data/bijli.json')); out['ng_rider']=d['bijli_rider']
        json.dump(out,open('/home/claude/game/data/akbike2.json','w')); import os; print(os.path.getsize('/home/claude/game/data/akbike2.json')/1e6,'MB')
