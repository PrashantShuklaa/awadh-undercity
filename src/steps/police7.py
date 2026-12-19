# Roadblock = a wall of 3-4 police cars parked across the road (plus a bike and two constables).
# Aandhi rams through: each car it hits is shoved aside spinning, dented, in dust.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)
r("PO.suv=pool(MD.suv,4)","PO.suv=pool(MD.suv,8)")
r("PO.swheel=pool(MD.swheel,16)","PO.swheel=pool(MD.swheel,32)")
r("for(let k=-w/2+1.2;k<=w/2-1.1;k+=2.35)put(k+(o||0),0,0,B);put(-w/2+.6+(o||0),3.2,.4,M);put(w/2-.8+(o||0),3.6,2.9,M);put(w/2-1.6+(o||0),6.5,1.3,V,'suv');put(-w/2+1.4+(o||0),5.8,-.9,V,'pbike');",
  "{const nc=clamp(Math.round(w/2.4),3,4),sp=(w-1)/nc;for(let i=0;i<nc;i++)put(-w/2+.5+sp*(i+.5),(i%2?.6:-.6),(i%2?1:-1)*1.18,V,'suv')}put(-w/2-.9,-4.5,0,B);put(w/2+.9,-4.5,0,B);put(-w/2+.4,4.2,.4,M);put(w/2-.4,4.6,2.9,M);put(w/2+1.6,6.5,1.3,V,'pbike');")
r("if(k==='V'){o.away=1;bits(o.x,.9,o.z,P.vx*.6,P.vz*.6,o.t==='suv'?0xe8f2f6:0x1747e0,1);P.v*=.88}",
  "if(k==='V'){if(o.sm)return true;o.sm=1;const sd=Math.sign((o.x-P.x)*Math.cos(P.h)-(o.z-P.z)*Math.sin(P.h))||(rnd()<.5?1:-1);o.vx=P.vx*.45+Math.cos(P.h)*sd*7;o.vz=P.vz*.45-Math.sin(P.h)*sd*7;o.wa=sd*rr(2.5,4.5);o.tl=sd*.5;bits(o.x,.9,o.z,P.vx*.6,P.vz*.6,o.t==='suv'?0xe8f2f6:0x1747e0,1);bits(o.x,.9,o.z,P.vx*.5,P.vz*.5,0x1c3d8c,.8);P.v*=o.t==='suv'?.82:.9}")
# shoved cars slide, spin and settle; they no longer block
r("function rbStep(dt){RB.cd-=dt;const n=RB.n;if(n){",
  "function rbStep(dt){RB.cd-=dt;const n=RB.n;if(n)for(const v of n.V)if(v.sm&&(Math.abs(v.vx)+Math.abs(v.vz)>.1)){const e=Math.exp(-2.2*dt);v.x+=v.vx*dt;v.z+=v.vz*dt;v.h+=v.wa*dt;v.vx*=e;v.vz*=e;v.wa*=e;if(rnd()<dt*25)puff(v.x+rr(-1,1),.25,v.z+rr(-1,1),rr(-1,1),rr(.3,1),rr(-1,1),.4,.45,1.5,rr(1,1.8),.6)}if(n){")
open(J,'w').write(s)
