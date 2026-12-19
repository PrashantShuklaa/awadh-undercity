# Race police: cross 100 km/h in a race and police bikes come after you. They ride up beside you
# and grab ("PAKAD!") and swing the lathi; kick them off (one blow shoves, two drop the bike),
# outrun them, or get caught: stopped, fined, time lost. Hitting police brings more police.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70])
    s=s.replace(a,b)

# trigger, run before the police step
r("function stepPolice(dt){G.safe=(G.safe||0)-dt;if(!POL.length&&!CH)return;",
  "function stepPolice(dt){G.safe=(G.safe||0)-dt;rcPolice(dt);if(!POL.length&&!CH)return;")

# a knocked cop slides, tips over and is out; a shoved one drifts and wobbles
r("const u=POL[i],suv=u.t==='suv',dx=P.x-u.x,dz=P.z-u.z,D=Math.hypot(dx,dz);u.px=u.x;u.pz=u.z;u.ph=u.h;",
  "const u=POL[i],suv=u.t==='suv',dx=P.x-u.x,dz=P.z-u.z,D=Math.hypot(dx,dz);u.px=u.x;u.pz=u.z;u.ph=u.h;"
  "if(u.cko>0){u.cko-=dt;u.v=Math.max(0,u.v-11*dt);u.x+=(Math.sin(u.h)*u.v+(u.svx||0))*dt;u.z+=(Math.cos(u.h)*u.v+(u.svz||0))*dt;u.svx=(u.svx||0)*Math.exp(-2*dt);u.svz=(u.svz||0)*Math.exp(-2*dt);u.lean=damp(u.lean,u.cks*1.5,7,dt);u.roll=(u.roll+u.v*dt/.311)%6.2832;if(u.cko<=0)POL.splice(i,1);continue}")
r("u.v+=clamp(want-u.v,-15*dt,(suv?7:9)*dt);u.h+=tr*dt;const ox=u.x,oz=u.z;u.x+=Math.sin(u.h)*u.v*dt;u.z+=Math.cos(u.h)*u.v*dt;",
  "if(u.cwb>0){u.cwb-=dt;want=Math.min(want,u.v);tr*=.3}u.v+=clamp(want-u.v,-15*dt,(suv?7:9)*dt);u.h+=tr*dt;const ox=u.x,oz=u.z;u.x+=Math.sin(u.h)*u.v*dt;u.z+=Math.cos(u.h)*u.v*dt;if(u.svx||u.svz){const e=Math.exp(-1.9*dt);u.x+=u.svx*dt;u.z+=u.svz*dt;u.svx*=e;u.svz*=e;if(Math.abs(u.svx)+Math.abs(u.svz)<.08)u.svx=u.svz=0}")
r("u.lean=damp(u.lean,suv?0:clamp(-tr*u.v/13,-.6,.6),8,dt);",
  "u.lean=damp(u.lean,suv?0:clamp(-tr*u.v/13,-.6,.6),8,dt);if(u.cwb>0&&!suv)u.lean+=Math.sin(clock*16)*.34*Math.min(1,u.cwb);")

# in a race the bikes ride right beside you instead of sitting behind
r("else{const s=suv?-1:1,b=P.v>5?3.2:0;",
  "else{const s=suv?-1:1,b=P.v>5?(RC.st==='go'&&!suv?.2:3.2):0;")
r("else if(D<16)want=Math.min(want,Math.max(Math.abs(P.v)+(D-4.2)*.9,0));",
  "else if(D<16)want=Math.min(want,Math.max(Math.abs(P.v)+(D-(RC.st==='go'&&!suv?1.4:4.2))*.9,0));if(RC.st==='go'&&!u.leave&&D>16)want=Math.max(want,Math.min(top*1.12,Math.abs(P.v)+8));")

# grab and lathi, then caught
r("CH.far=Dm>52&&(CH.seen||CH.age>30)?CH.far+dt:Math.max(0,CH.far-2*dt);",
  "if(CH.rc){rcGrab(dt);if(!CH)return}CH.far=Dm>52&&(CH.seen||CH.age>30)?CH.far+dt:Math.max(0,CH.far-2*dt);")
r("if(how==='caught'){G.fines++;",
  "if(how==='caught'&&CH.rc){G.fines++;const fn=Math.min(100*w,purse());purse(purse()-fn);P.v=P.vx=P.vz=0;sfx('hit',.6);shot('ding',.5);toast('Police ne pakad liya! Chalaan'+(fn?' -₹'+fn:'')+' · 3 second ruko',true,2600);G.safe=3;RCP.hold=2.6;pow3(P.x,1.8,P.z,'PAKDA GAYA!','ko')}else if(how==='caught'){G.fines++;")
r("else if(how==='free'){const c=G.kind==='play'?20*w:0;",
  "else if(how==='free'&&CH.rc){sfx('good');toast('Police ko chakma de diya!',false,2200);G.safe=4}else if(how==='free'){const c=G.kind==='play'?20*w:0;")

# my blows reach police bikes
r("if(!b)for(const c of cars)if(c.m.two&&!c.fl){const r=rel(ME,c)",
  "if(!b)for(const c of POL)if(c.t==='pbike'&&!(c.cko>0)&&!c.leave){const r=rel(ME,c),d=Math.abs(r[0])+Math.abs(r[1])*.7;if(Math.abs(r[0])<3.4&&Math.abs(r[1])<2.8&&d<bd){bd=d;b=r}}if(!b)for(const c of cars)if(c.m.two&&!c.fl){const r=rel(ME,c)")
r("  if(!b){if(o.me)for(const c of cars)if(!c.m.two&&!c.fl){",
  "  if(!b){if(o.me&&copHit(f,M,p))return;if(o.me)for(const c of cars)if(!c.m.two&&!c.fl){")

r("function palDown(u,side,","""const RCP={t:0,cd:0,hold:0,lt:-9,tt:-9};
function rcPolice(dt){if(RCP.hold>0){RCP.hold-=dt;P.v=P.vx=P.vz=0}if(G.kind!=='race'||RC.st!=='go'){RCP.t=0;RCP.cd=Math.min(RCP.cd,6);return}RCP.cd-=dt;if(CH||RC.t<6)return;
  const lim=Math.min(100,F.top*BS.top*.88),k=Math.abs(P.v)*3.6;RCP.t=k>=lim?RCP.t+dt:Math.max(0,RCP.t-dt*.5);if(RCP.t>1.2&&RCP.cd<=0){RCP.t=0;RCP.cd=28;rcChase()}}
function rcChase(){CH={w:1,t:0,D:99,far:0,hold:0,bump:3,n:null,rc:1,pk:0};copSpawn('pbike');copSpawn('pbike');CH.w=2;shot('ding',.5);shot('ding',.5,.75,null,.16);toast('100 paar! Police peeche lag gayi! Laat maaro ya bhaago',true,2600);wanted()}
function rcGrab(dt){let n=null;for(const u of POL){if(u.t!=='pbike'||u.leave||u.cko>0||u.cwb>0||(u.wait||0)>0)continue;const q=rel(ME,u);if(Math.abs(q[0])<2.5&&Math.abs(q[0])>.3&&Math.abs(q[1])<2.2){n=u;n.q=q;break}}
  if(n&&G.safe<=0&&!FL.on){CH.pk=Math.min(1,CH.pk+dt*(.32+.08*CH.w));P.v*=1-.25*dt;if(clock-RCP.lt>1.3){RCP.lt=clock;const s=Math.sign(n.q[0]);ME.f.hp-=7;P.lv+=-s*1.4;G.shake=Math.max(G.shake,.6);at3('hit',n.x,n.z,.8,{ref:20});pow3((P.x+n.x)/2,1.6,(P.z+n.z)/2,pick(['PAKAD!','THOK!','LATHI!']),'ouch');if(clock-RCP.tt>6){RCP.tt=clock;toast('Police ne haath daala! Laat maaro!',true,1500)}if(ME.f.hp<=0){ME.f.hp=70;crash(Math.max(9,Math.abs(P.v)),-s,'Police ne gira diya!')}}}
  else CH.pk=Math.max(0,CH.pk-dt*.25);if(CH.pk>=1)endChase('caught')}
function copHit(f,M,p){let u=null,bd=9,R=null;for(const c of POL){if(c.t!=='pbike'||c.cko>0||c.leave)continue;const r=rel(ME,c);if(Math.sign(r[0])!==f.sd||Math.abs(r[0])>M.r+.15||Math.abs(r[1])>M.f+.2)continue;const d=Math.abs(r[0])+Math.abs(r[1]);if(d<bd){bd=d;u=c;R=r}}if(!u)return false;
  const s=f.sd,cx=Math.cos(p.h)*s,cz=-Math.sin(p.h)*s,X=(p.x+u.x*1.6)/2.6,Z=(p.z+u.z*1.6)/2.6,w={kick:1,chain:1,hit:.85,fist:.55}[f.mv]||.6;if(clock-(u.ctt??-99)>7)u.ctn=0;u.ctn=(u.ctn||0)+w;u.ctt=clock;
  dmBlow(ME,u,f.mv,cx,cz,X,Z);at3(f.mv==='kick'||f.mv==='fist'?'thud':'hit',X,Z,1,{ref:20});if(CH)CH.pk=Math.max(0,CH.pk-.45);
  if(u.ctn>=1.6){u.cko=2.2;u.cks=-s;u.svx=cx*7;u.svz=cz*7;at3('crash',u.x,u.z,.7,{ref:16});pow3(u.x,1.7,u.z,'K.O.!','ko');G.ko=(G.ko||0)+1;slowmo(.4,1.5);toast('Police wala gira!',false,1400);if(CH&&CH.w<3&&rnd()<.6){CH.w++;if(CH.w>2)setTimeout(()=>toast('Police se panga! Ab SUV bhi aayegi!',true,1800),900)}}
  else{u.svx=cx*(6+4*w);u.svz=cz*(6+4*w);u.cwb=1.2;u.v*=.8}
  return true}
function palDown(u,side,""")
open(J,'w').write(s)
s=open(J).read()
a="const LR=window.LR={get pend(){return pend},"
assert s.count(a)==1
s=s.replace(a,a+"get CH_(){return CH},get POL_(){return POL},get F_(){return F},get BS_(){return BS},")
open(J,'w').write(s)
