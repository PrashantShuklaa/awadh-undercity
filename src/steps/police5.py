# Five stars of police, easier to fight back, ramming scatters them, a helicopter at five stars, dust.
# And AKKI in the duel turns brutal: hunts you the whole race and hits often.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)

# ---- stars: 1 bike, 2-3 three bikes, 4 a police car, 5 a helicopter; heat grows with time, knockouts and rams
r("const STAR=k=>'★'.repeat(k)+'☆'.repeat(3-k);","const STAR=k=>'★'.repeat(k)+'☆'.repeat(5-k);")
r("const w=CH.t>48?3:CH.t>22?2:1;if(w>CH.w){CH.w=w;toast(w>2?'Ab SUV bhi peeche!':'Ek aur police bike!',true,1600)}",
  "CH.heat=(CH.heat||0)+dt;const w=Math.max(CH.w,CH.heat>95?5:CH.heat>65?4:CH.heat>40?3:CH.heat>18?2:1);if(w>CH.w){CH.w=w;toast(['','','2 star! Teen police bike peeche!','3 star! Police bhadak gayi!','4 star! Police ki gaadi aa gayi!','5 star! Helicopter aa gaya!'][w],true,2000);shot('ding',.5);shot('ding',.5,.75,null,.16)}")
r("if(POL.filter(u=>!u.leave).length<CH.w&&!(CH.sp>0)){CH.sp=1.5;copSpawn(POL.some(u=>u.t==='suv')||CH.w<3&&CH.t<48&&CH.w!==2?'pbike':CH.w>2?'suv':'pbike')}",
  "if(!(CH.sp>0)){const A=POL.filter(u=>!u.leave&&!(u.cko>0)),nb=A.filter(u=>u.t==='pbike').length,ns=A.filter(u=>u.t==='suv').length;if(nb<(CH.w>=2?3:1)){CH.sp=1.2;copSpawn('pbike')}else if(ns<(CH.w>=4?1:0)){CH.sp=1.5;copSpawn('suv')}}if(CH.w>=5&&!HELI.on)heliOn();")
r("CH.far=Dm>52&&(CH.seen||CH.age>30)?CH.far+dt:","CH.far=Dm>52&&(CH.seen||CH.age>30)&&!(HELI.on&&HELI.d<70)?CH.far+dt:")
r("function clearCops(){CH=null;","function clearCops(){heliOff();CH=null;")
r("for(const u of POL)u.leave=1;for(const n of NAKA)n.cd=Math.max(n.cd,8);CH=null;","heliOff();for(const u of POL)u.leave=1;for(const n of NAKA)n.cd=Math.max(n.cd,8);CH=null;")
r("function stepPolice(dt){G.safe=(G.safe||0)-dt;rcPolice(dt);","function stepPolice(dt){G.safe=(G.safe||0)-dt;rcPolice(dt);heliStep(dt);")
r("PO.pbike=pool(MD.pbike,5);PO.pwheel=pool(MD.pwheel,10);PO.prider=pool(MD.prider,4);","PO.pbike=pool(MD.pbike,9);PO.pwheel=pool(MD.pwheel,18);PO.prider=pool(MD.prider,9);")

# ---- the race chase starts with one bike
r("CH={w:1,t:0,D:99,far:0,hold:0,bump:3,n:null,rc:1,pk:0};copSpawn('pbike');copSpawn('pbike');CH.w=2;","CH={w:1,t:0,D:99,far:0,hold:0,bump:3,n:null,rc:1,pk:0,heat:0};copSpawn('pbike');")

# ---- fighting them is easier: they grab slower, your blows reach further and loosen the grip more
r("CH.pk=Math.min(1,CH.pk+dt*(.32+.08*CH.w))","CH.pk=Math.min(1,CH.pk+dt*(.15+.03*CH.w))")
r("ME.f.hp-=7;","ME.f.hp-=5;")
r("Math.abs(r[0])>M.r+.15||Math.abs(r[1])>M.f+.2","Math.abs(r[0])>M.r+.5||Math.abs(r[1])>M.f+.7")
r("if(CH)CH.pk=Math.max(0,CH.pk-.45);","if(CH){CH.pk=Math.max(0,CH.pk-.7);CH.heat=(CH.heat||0)+3}")
r("if(CH&&CH.w<3&&rnd()<.6){CH.w++;if(CH.w>2)setTimeout(()=>toast('Police se panga! Ab SUV bhi aayegi!',true,1800),900)}","if(CH)CH.heat=(CH.heat||0)+16;dust(u.x,u.z,10);")
r("const M=f.m;let b=null,bd=9,R=null;","const M=f.m;if(o.me&&copHit(f,M,atP(o)))return;let b=null,bd=9,R=null;")
r("if(!b)for(const c of POL)if(c.t==='pbike'","for(const c of POL)if(c.t==='pbike'")
# a knocked bike slides in a cloud of dust
r("if(u.cko>0){u.cko-=dt;","if(u.cko>0){u.cko-=dt;if(u.v>1&&rnd()<dt*30)puff(u.x+rr(-.4,.4),.2,u.z+rr(-.4,.4),rr(-1,1),rr(.3,.9),rr(-1,1),.36,.32,1.4,rr(.8,1.4),.62);")
# ---- ramming: a police bike goes flying, a police car dents and stops
r("if(D<5)obst(u,suv?.95:.4,suv?2.2:1,'Police ko takkar mat maaro!')}",
  "if(D<5&&!(u.cko>0)&&!u.leave){if(!suv&&Math.abs(P.v)>7&&D<1.9)copRam(u,0);else{const r_=obst(u,suv?.95:.4,suv?2.2:1,'Police ko takkar mat maaro!');if(r_&&suv&&Math.abs(P.v)>6)copRam(u,1)}}}")

# ---- AKKI turns brutal in the duel
r("u.rgd=(u.rgd||0)-dt;const rg=u.rgd>0,","u.rgd=u.p.ak&&RC.t>5&&!(u.wbl>0)?2:(u.rgd||0)-dt;const rg=u.rgd>0,")
r("f.cd=Math.max(.5,(o.p.ak?rr(2.2,3.6):","f.cd=Math.max(.5,(o.p.ak?rr(.8,1.5):")
r("b.me?(o.p&&o.p.ak?.4:","b.me?(o.p&&o.p.ak?.75:")
r("else if(b.me){G.shake=Math.max(G.shake,.7);","else if(b.me){G.shake=Math.max(G.shake,.7);if(o.p&&o.p.ak&&clock-(RGT.a||-9)>5){RGT.a=clock;toast('AKKI: '+pick(['Le!','Jeetne nahi doonga!','Bike chahiye? Le pehle ye!','Kahan bhaag raha hai?','Abhi aur khao!']),false,1300)}")

r("function palDown(u,side,","""function dust(x,z,n){for(let i=0;i<n;i++)puff(x+rr(-1,1),.25,z+rr(-1,1),rr(-2.8,2.8),rr(.4,1.5),rr(-2.8,2.8),.42,.45,1.6,rr(1,1.9),.6)}
function copRam(u,suv){const s=Math.sign((u.x-P.x)*Math.cos(P.h)-(u.z-P.z)*Math.sin(P.h))||1;
  if(!suv){u.cko=2.4;u.cks=s;u.svx=Math.cos(P.h)*s*6+P.vx*.45;u.svz=-Math.sin(P.h)*s*6+P.vz*.45;P.v*=.85;bits(u.x,.6,u.z,P.vx*.5,P.vz*.5,0x1747e0,1);pow3(u.x,1.6,u.z,'DHADAAM!','ko');G.ko=(G.ko||0)+1;toast('Police bike thok di!',false,1300);if(CH){CH.heat=(CH.heat||0)+12;CH.pk=0}}
  else{if(clock-(u.rkT??-9)<2)return;u.rkT=clock;u.wait=1.3;u.v*=.3;bits(u.x,.8,u.z,P.vx*.4,P.vz*.4,0xe8f2f6,.9);pow3(u.x,1.8,u.z,'THOK!','');toast('Police gaadi pichak gayi!',false,1300);if(CH)CH.heat=(CH.heat||0)+8}
  dust(u.x,u.z,14);G.shake=Math.max(G.shake,.7);at3('crash',u.x,u.z,.8,{ref:18});slowmo(.25,2)}
/* the police helicopter: follows from above, its beam on you; you cannot shake the chase while it sees you */
const HELI={on:0,g:null,x:0,y:40,z:0,h:0,d:999,snd:null,sg:null};
function heliMake(){const g=new T.Group(),M=(c,r=.45,m=.25)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m}),add=(geo,mat,x,y,z,rx=0,ry=0,rz=0)=>{const o=new T.Mesh(geo,mat);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=true;g.add(o);return o},NV=M(0x1c3d8c),WH=M(0xf2f2ee,.5,.1),DK=M(0x22252b,.6,.4);
  add(new T.SphereGeometry(1,22,16),NV,0,1.35,0).scale.set(1.2,1.1,2.3);add(new T.SphereGeometry(1.012,22,4,0,6.283,1.5,.22),WH,0,1.35,0).scale.set(1.2,1.1,2.3);
  add(new T.SphereGeometry(1,18,12,0,6.283,0,1.15),M(0x0d1820,.05,.7),0,1.5,1.25,1.3).scale.set(1.0,.95,1.15);
  add(new T.CylinderGeometry(.16,.3,5.2,12),NV,0,1.65,-3.7,Math.PI/2);add(new T.BoxGeometry(.12,1.3,.8),NV,0,2.25,-6.1,-.25);add(new T.BoxGeometry(1.6,.08,.5),NV,0,1.7,-5.6);
  add(new T.CylinderGeometry(.18,.22,.35,12),DK,0,2.55,0);for(const x of[-.85,.85]){add(new T.CylinderGeometry(.06,.06,3.8,8),DK,x,.12,.1,Math.PI/2);for(const z of[-.7,.9])add(new T.CylinderGeometry(.04,.04,.9,6),DK,x*.85,.55,z,0,0,x>0?-.35:.35)}
  const rot=new T.Group();rot.position.y=2.75;for(const a of[0,Math.PI/2]){const b=new T.Mesh(new T.BoxGeometry(10,.05,.32),DK);b.rotation.y=a;rot.add(b)}g.add(rot);g.rot=rot;
  const tr=new T.Group();tr.position.set(.2,2.3,-6.15);for(const a of[0,Math.PI/2]){const b=new T.Mesh(new T.BoxGeometry(.04,1.3,.12),DK);b.rotation.x=a;tr.add(b)}g.add(tr);g.tr=tr;
  g.lr=add(new T.SphereGeometry(.12,8,6),new T.MeshBasicMaterial({color:0xff2a2a}),.5,2.35,.4);g.lb=add(new T.SphereGeometry(.12,8,6),new T.MeshBasicMaterial({color:0x2a5bff}),-.5,2.35,.4);
  const beam=new T.Mesh(new T.CylinderGeometry(.35,5,1,24,1,true).translate(0,-.5,0),new T.MeshBasicMaterial({color:0xfff2c8,transparent:true,opacity:.13,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false}));beam.renderOrder=4;g.add(beam);g.beam=beam;
  g.scale.setScalar(1.15);return g}
function heliOn(){if(!HELI.g){HELI.g=heliMake();scene.add(HELI.g)}const a=P.h+Math.PI;HELI.x=P.x+Math.sin(a)*140;HELI.z=P.z+Math.cos(a)*140;HELI.y=Math.max(0,ground(P.x,P.z))+55;HELI.h=P.h;HELI.on=1;HELI.g.visible=true;heliSound(1)}
function heliOff(){if(!HELI.on)return;HELI.on=0;if(HELI.g)HELI.g.visible=false;heliSound(0)}
function heliSound(on){if(!AC)return;if(on&&!HELI.snd){const n=AC.sampleRate,b=AC.createBuffer(1,n,n),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;const s=AC.createBufferSource();s.buffer=b;s.loop=true;const f=AC.createBiquadFilter();f.type='lowpass';f.frequency.value=260;const g=AC.createGain();g.gain.value=0;const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=13;lg.gain.value=.5;const m=AC.createGain();m.gain.value=.5;l.connect(lg);lg.connect(m.gain);s.connect(f);f.connect(m);m.connect(g);g.connect(OUT);s.start();l.start();HELI.snd=[s,l];HELI.sg=g}if(HELI.sg)HELI.sg.gain.setTargetAtTime(on&&!mute?.35:0,AC.currentTime,.4);if(!on&&HELI.snd){const q=HELI.snd;HELI.snd=null;const g=HELI.sg;HELI.sg=null;setTimeout(()=>{try{q[0].stop();q[1].stop();g.disconnect()}catch{}},1500)}}
const HQ=new T.Vector3(),HD=new T.Vector3(),HU=new T.Vector3(0,-1,0);
function heliStep(dt){if(!HELI.on||!HELI.g)return;const gy=Math.max(0,ground(P.x,P.z)),t=clock*.35,tx=P.x+Math.sin(t)*11+Math.sin(P.h)*(26+P.v*.9),tz=P.z+Math.cos(t)*11+Math.cos(P.h)*(26+P.v*.9),k=1-Math.exp(-dt*1.4),ox=HELI.x,oz=HELI.z;
  HELI.x+=(tx-HELI.x)*k;HELI.z+=(tz-HELI.z)*k;HELI.y+=(gy+12-HELI.y)*(1-Math.exp(-dt*.6));const vx=(HELI.x-ox)/Math.max(dt,1e-3),vz=(HELI.z-oz)/Math.max(dt,1e-3);HELI.h=damp(HELI.h,HELI.h+wrap(Math.atan2(P.x-HELI.x,P.z-HELI.z)-HELI.h),1.5,dt);
  const g=HELI.g;g.position.set(HELI.x,HELI.y,HELI.z);g.rotation.set(clamp((vx*Math.sin(HELI.h)+vz*Math.cos(HELI.h))*.012,-.25,.25),HELI.h,clamp(-(vx*Math.cos(HELI.h)-vz*Math.sin(HELI.h))*.012,-.25,.25),'YXZ');g.rot.rotation.y+=dt*28;g.tr.rotation.x+=dt*40;const f=Math.sin(clock*9)>0;g.lr.visible=f;g.lb.visible=!f;
  HQ.set(P.x-HELI.x,gy+.5-HELI.y,P.z-HELI.z);const L=HQ.length();HQ.divideScalar(L);g.beam.quaternion.setFromUnitVectors(HU,HD.copy(HQ).applyQuaternion(g.quaternion.clone().invert()));g.beam.scale.set(1,L/1.15,1);g.beam.material.opacity=.08+.12*clamp(U.uN.value,0,1);
  HELI.d=Math.hypot(HELI.x-P.x,HELI.z-P.z);if(HELI.y-gy<30&&rnd()<dt*22){const a=rnd()*6.283,r=rr(1,7),hx=HELI.x+Math.sin(a)*r,hz=HELI.z+Math.cos(a)*r;puff(hx,Math.max(0,ground(hx,hz))+.3,hz,Math.sin(a)*rr(2,5),rr(.3,1.2),Math.cos(a)*rr(2,5),.38,.5,1.7,rr(1.2,2),.6)}
  if(HELI.sg)HELI.sg.gain.setTargetAtTime(mute||G.mode!=='play'?0:.08+.3*clamp(1-HELI.d/120,0,1),AC.currentTime,.2)}
function palDown(u,side,""")
r("const LR=window.LR={get pend(){return pend},","const LR=window.LR={get pend(){return pend},get HELI_(){return HELI},heliOn,")
open(J,'w').write(s)
