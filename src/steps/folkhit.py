# The man who jumps at you with a flying punch or kick can be hit first: laat, janjeer or mukka throws him off.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)
r("if(o.me&&copHit(f,M,atP(o)))return;","if(o.me&&(atkHit(f,M,atP(o))||copHit(f,M,atP(o))))return;")
r("for(const c of POL)if(c.t==='pbike'&&!(c.cko>0)&&!c.leave){const r=rel(ME,c)","{const a=ATK.on;if(a&&a.j&&a.j.k==='hit'&&!a.j.kd){const r=rel(ME,a),d=Math.abs(r[0])+Math.abs(r[1])*.7;if(Math.abs(r[0])<4.2&&Math.abs(r[1])<3.6&&d<bd+1.5){bd=d;b=r}}}for(const c of POL)if(c.t==='pbike'&&!(c.cko>0)&&!c.leave){const r=rel(ME,c)")
# a knocked attacker flies back, lands, gets up and runs
r("function stepHit(p,dt){const j=p.j,[al,la,s,c,sp]=sideOf(p),fb=Math.atan2(P.x-p.x,P.z-p.z),off=2.35,quit=()=>{ATK.on=null};",
  "function stepHit(p,dt){const j=p.j,[al,la,s,c,sp]=sideOf(p),fb=Math.atan2(P.x-p.x,P.z-p.z),off=2.35,quit=()=>{ATK.on=null};if(j.kd){j.kt+=dt;const u=j.kt/.75,k=Math.exp(-2.5*dt);p.x+=j.vx*dt;p.z+=j.vz*dt;j.vx*=k;j.vz*=k;p.y=j.yb+(u<1?4*u*(1-u)*.9:0);p.h+=j.spin*dt*(u<1?1:0);j.am=u<1?40+.6:10+.2;j.p=u<1?-.4:.1;if(u>=1&&!j.l){j.l=1;at3('thud',p.x,p.z,.6,{ref:14});for(let i=0;i<8;i++)puff(p.x+rr(-.3,.3),j.yb+.06,p.z+rr(-.3,.3),rr(-1.2,1.2),rr(.2,.8),rr(-1.2,1.2),.34,.32,1.5,rr(.5,1),.7)}if(j.kt>1.35){p.y=j.yb;quit();flee(p,s,c,j.q,false)}return}")
r("function raceStep(dt){if(G.kind!=='race'||RC.st==='off')return;akTick(dt);","function raceStep(dt){if(G.kind!=='race'||RC.st==='off'){if(G.mode==='play'&&!TN.on)fightStep(dt);return}akTick(dt);")
r("function palDown(u,side,","""function atkHit(f,M,p){const a=ATK.on;if(!a||!a.j||a.j.k!=='hit'||a.j.kd)return false;const r=rel(ME,a);if(Math.sign(r[0])!==f.sd||Math.abs(r[0])>M.r+.9||Math.abs(r[1])>M.f+.9||r[2]>1.6)return false;
  const s=f.sd,cx=Math.cos(p.h)*s,cz=-Math.sin(p.h)*s,j=a.j,k=f.mv==='kick'||f.mv==='chain'?8.5:6.5;Object.assign(j,{kd:1,kt:0,vx:cx*k+P.vx*.5,vz:cz*k+P.vz*.5,spin:rr(-6,6),l:0,d:1});
  dmBlow(ME,a,f.mv,cx,cz,(p.x+a.x)/2,(p.z+a.z)/2);at3(f.mv==='kick'||f.mv==='fist'?'thud':'hit',a.x,a.z,1,{ref:20});shout(a,1,rr(1.1,1.3));pow3(a.x,1.8,a.z,'K.O.!','ko');G.ko=(G.ko||0)+1;slowmo(.35,1.5);toast(pick(['Hawa-baaz ko hawa mein hi gira diya!','Pehle hi thok diya!','Mukka maarne aaya tha, khud ud gaya!']),false,1600);return true}
function palDown(u,side,""")
open(J,'w').write(s)
s=open(J).read()
a="const LR=window.LR={get pend(){return pend},"
s=s.replace(a,a+"get ATK_(){return ATK},folk_:()=>folk,",1)
open(J,'w').write(s)
