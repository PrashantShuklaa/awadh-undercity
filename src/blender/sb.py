# AKKI's superbike "Aandhi 1000": long-nose sport tourer, candy red + black, gold wheels, twin cans.
# Authored in game coordinates (x right, y up, z forward) and turned to Blender (x, -z, y) on the way in.
import sys; sys.path.insert(0,'/home/claude/bl')
import landmarks as L, vehicles as V, json, math, numpy as np
from mb import *
R='#b0101b'; R2='#7e0a12'; K='#121216'; G='#c9a13a'; S='#c9cdd0'; DK='#2b2c31'; SM='#1a242b'; WH=30
def g(p): return (p[0],-p[2],p[1])
def sup(m,prof,ring=16,col=R,gl=.95): V.sup(m,[(-z,y,w,h,p) for z,y,w,h,p in prof],ring,col,gl)
def pipe(m,P,r,col,gl=.8,n=10,seg=6): V.pipe(m,[g(p) for p in P],r,col,gl,n,seg)
def tube(m,p,q,r,col,n=8,gl=.8): m.tube(g(p),g(q),r,col,n,gl,WH)
def ball(m,x,y,z,rx,ry,rz,col,gl=.3,n=12): V.ball(m,x,-z,y,rx,rz,ry,col,gl,n)
def box(m,x,y,z,w,h,d,col,gl=.3): m.box(x,-z,y-h/2,w,d,h,col,gl,WH)   # centre x,y,z ; sizes w(x) h(y) d(z)
def mirror(f): return [(-p[0],p[1],p[2]) for p in f]

def body():
    m=M()
    # one long shell: beak, fairing, tank hump, seat dip, rising tail
    sup(m,[(1.03,.78,.015,.015,.9),(.98,.79,.09,.07,.8),(.88,.80,.17,.12,.75),(.74,.80,.22,.15,.7),(.58,.79,.25,.17,.7),(.42,.80,.25,.17,.72),(.25,.81,.23,.15,.75),(.08,.79,.2,.13,.78),(-.06,.76,.17,.09,.8),(-.25,.76,.17,.08,.8),(-.45,.79,.16,.09,.8),(-.65,.85,.14,.09,.8),(-.85,.90,.1,.06,.85),(-1.03,.93,.02,.02,.9)],22)
    sup(m,[(.02,.85,.06,.02,.7),(-.02,.85,.13,.03,.6),(-.2,.84,.16,.035,.6),(-.42,.87,.145,.03,.6),(-.47,.88,.08,.02,.7)],14,K,.2)   # seat
    sup(m,[(.985,.795,.05,.035,.9),(.94,.80,.12,.05,.8),(.88,.805,.165,.045,.8)],14,K,1)                                      # lamp band
    for s in (-1,1): ball(m,s*.05,.80,.945,.045,.026,.03,'#fdf6dc',1,12)
    sup(m,[(.86,.91,.1,.025,.8),(.72,.99,.15,.035,.8),(.56,1.04,.14,.02,.8)],12,SM,1)                                        # screen
    sup(m,[(.70,.56,.19,.2,.6),(.50,.52,.265,.25,.6),(.28,.50,.275,.245,.6),(.08,.50,.255,.22,.65),(-.08,.54,.19,.16,.7)],20)  # side fairing
    sup(m,[(.58,.31,.15,.06,.7),(.28,.27,.2,.08,.7),(-.04,.30,.17,.07,.7)],14,K,.4)                                          # belly
    for s in (-1,1):
        pipe(m,[(s*.235,.70,.66),(s*.272,.62,.36),(s*.268,.57,.08),(s*.2,.62,-.12),(s*.16,.82,-.5),(s*.1,.9,-.85)],.008,G,1,6)  # gold pin stripe
        for k in range(4): box(m,s*.273,.48-k*.035,.30-k*.02,.01,.014,.16,K,.2)
        tube(m,(s*.22,.88,.62),(s*.31,.93,.64),.01,K,6); ball(m,s*.335,.935,.64,.03,.04,.055,K,.6,10)
        ball(m,s*.2,.83,.88,.03,.018,.026,'#f08a1d',.9,8)
    sup(m,[(-.86,.945,.075,.012,.8),(-1.0,.95,.03,.01,.8)],10,'#e2141c',1)                                                  # tail lamp
    sup(m,[(-.55,.73,.1,.04,.8),(-.9,.83,.06,.03,.8)],10,K,.3)
    pipe(m,[(0,.78,-.86),(0,.62,-.98),(0,.52,-1.02)],.012,K,.3); box(m,0,.5,-1.03,.17,.11,.012,'#e8e6dc',.2)
    for s in (-1,1): tube(m,(s*.06,.82,-.9),(s*.13,.82,-.92),.008,K,5); ball(m,s*.145,.82,-.925,.025,.018,.03,'#f08a1d',.9,8)
    box(m,0,.33,.2,.3,.2,.46,DK,.5)
    for s in (-1,1):
        pipe(m,[(s*.12,.43,-.12),(s*.13,.37,-.42),(s*.135,.315,-.70)],[.035,.03,.024],K,.7,10)
        tube(m,(s*.10,.44,-.10),(s*.14,.33,-.4),.012,G,6)
    tube(m,(0,.58,-.18),(0,.40,-.36),.028,G,10,.9); box(m,.13,.36,-.42,.015,.03,.34,'#2f3035',.5)
    for s in (-1,1):
        pipe(m,[(s*.10,.30,.40),(s*.17,.24,.18),(s*.2,.27,-.15),(s*.215,.40,-.42)],.035,'#4a4448',.9,10)
        tube(m,(s*.215,.43,-.42),(s*.222,.51,-.86),.072,S,16,1); tube(m,(s*.222,.512,-.86),(s*.223,.513,-.875),.056,K,16,.3)
        tube(m,(s*.215,.425,-.41),(s*.215,.43,-.43),.076,K,16,.4)
        tube(m,(s*.1,.38,-.22),(s*.23,.38,-.22),.012,S,6); tube(m,(s*.2,.38,-.22),(s*.26,.38,-.22),.018,K,6)
    return m

def fork():
    m=M(); top=(.98,.47); ax=(.31,.76)
    for s in (-1,1):
        tube(m,(s*.095,ax[0],ax[1]),(s*.095,top[0],top[1]),.025,G,12,.95)
        tube(m,(s*.095,ax[0]-.03,ax[1]+.01),(s*.095,.62,.625),.034,K,12,.6)
        box(m,s*.10,.37,.66,.03,.09,.05,G,.9)                                   # calipers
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
    ring([(r*.77,-w*.36),(r*.7,-w*.28),(r*.7,w*.28),(r*.77,w*.36)],G,.95,True)
    for k in range(5):                                                         # split gold spokes
        a=2*math.pi*k/5
        for d in (-.13,.13): m.tube((0,.05*math.cos(a+d*3),.05*math.sin(a+d*3)),(0,r*.71*math.cos(a+d),r*.71*math.sin(a+d)),.011,G,6,.95,WH)
    m.tube((-w*.35,0,0),(w*.35,0,0),.055,'#9a8a5a',14,.8,WH)
    for x in ((-.075,.075) if front else (-.085,)):                             # brake discs
        v=[];
        for rr_ in (r*.5,r*.32):
            for k in range(n): a=2*math.pi*k/n; v.append((x,rr_*math.cos(a),rr_*math.sin(a)))
        f=[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]; m.add(v,f,'#8d9296',.9,WH); m.add(v,[q[::-1] for q in f],'#8d9296',.9,WH)
    if not front:
        v=[];
        for rr_ in (r*.38,r*.30):
            for k in range(24): a=2*math.pi*k/24; v.append((.09,rr_*math.cos(a),rr_*math.sin(a)))
        f=[(k,(k+1)%24,24+(k+1)%24,24+k) for k in range(24)]; m.add(v,f,G,.9,WH); m.add(v,[q[::-1] for q in f],G,.9,WH)
    return m

out={}
def put(k,m,ao=True): L.reset(); o=m.obj(k); e=L.export(o,ao,.5,800); out[k]=e; print(k,e['n'],e['t'],flush=True)
put('sb_body',body()); put('sb_fork',fork()); put('sb_wf',wheel(.31,.12,True)); put('sb_wr',wheel(.315,.18,False))
d=json.load(open('/home/claude/game/data/bijli.json')); out['sb_rider']=d['bijli_rider']
json.dump(out,open('/home/claude/game/data/akbike.json','w')); import os; print(os.path.getsize('/home/claude/game/data/akbike.json')/1e6,'MB')
