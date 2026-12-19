# Police shoot (3 stars up) and you dodge; they shout; the helicopter comes from behind and hovers over you;
# at 3 stars they throw a roadblock across the road ahead which only AKKI's Aandhi can smash through;
# when they lose sight of you they search your last spot, and you have to stay hidden to get away.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)

# helicopter: comes in from behind, then sits over you, a little behind
r("tx=P.x+Math.sin(t)*11+Math.sin(P.h)*(26+P.v*.9),tz=P.z+Math.cos(t)*11+Math.cos(P.h)*(26+P.v*.9)",
  "tx=P.x+Math.sin(t)*6-Math.sin(P.h)*(5+P.v*.15),tz=P.z+Math.cos(t)*6-Math.cos(P.h)*(5+P.v*.15)")
r("HELI.y+=(gy+12-HELI.y)","HELI.y+=(gy+15-HELI.y)")
r("function heliOn(){","function heliOn(){if(clock-(HELI.off??-99)<35)return;HELI.t0=clock;copSay('Helicopter se nazar hai tum par! Ruk jao!');")
r("function heliOff(){if(!HELI.on)return;HELI.on=0;","function heliOff(){if(!HELI.on)return;HELI.on=0;HELI.off=clock;")
r("function heliStep(dt){if(!HELI.on||!HELI.g)return;","function heliStep(dt){if(!HELI.on||!HELI.g)return;if(clock-HELI.t0>40){heliOff();toast('Helicopter ka fuel khatam, wapas gaya',false,2200);return}")

# being seen, searching, hiding; police drive to where they last saw you
r("CH.far=Dm>52&&(CH.seen||CH.age>30)&&!(HELI.on&&HELI.d<70)?CH.far+dt:",
  "{const sn=Dm<45||HELI.on&&HELI.d<70||!CH.seen&&CH.age<40||RB.n&&Math.hypot(RB.n.x-P.x,RB.n.z-P.z)<45;if(sn){if(CH.hs){CH.hs=0;copSay(pick(['Wo raha! Pakdo!','Mil gaya! Bhaagne mat dena!']))}CH.ns=0;CH.lk=[P.x,P.z]}else{CH.ns=(CH.ns||0)+dt;if(CH.ns>1.5&&!CH.hs){CH.hs=1;toast('Police ki nazar se bahar! Chhup jao…',false,2000);copSay('Kahan gaya? Dhoondho usko!')}}}CH.far=Dm>52&&(CH.seen||CH.age>30)&&!(HELI.on&&HELI.d<70)?CH.far+dt:")
r("else if(CH.far>5)endChase('free')","else if(CH.ns>9)endChase('free')")
r("u.R=route(u.x,u.z,P.x,P.z)","u.R=route(u.x,u.z,...(CH&&CH.ns>1.5&&CH.lk?CH.lk:[P.x,P.z]))")
r("let tx=P.x,tz=P.z;","let tx=CH&&CH.ns>1.5&&CH.lk?CH.lk[0]:P.x,tz=CH&&CH.ns>1.5&&CH.lk?CH.lk[1]:P.z;")
r("e.textContent=STAR(CH.w)+' Police '+(CH.D>400?'':Math.round(CH.D)+' m');","e.textContent=STAR(CH.w)+(CH.ns>1.5?' Chhupo! '+Math.max(1,Math.ceil(9-CH.ns))+'s':' Police '+(CH.D>400?'':Math.round(CH.D)+' m'));")
r("if(CH.w>=5&&!HELI.on)heliOn();","if(CH.w>=5&&!HELI.on)heliOn();copGuns(dt);rbStep(dt);if(clock-(CH.say??-99)>9&&CH.D<60&&!(CH.ns>1.5)){CH.say=clock;copSay(pick(['Ruk jao! Bike side mein lagao!','Police! Ruko!','Bhaagne ki koshish mat karo!','Rukk ja warna goli chalegi!']))}")
r("toast(['','','2 star! Teen police bike peeche!',","if(w>=3)copSay(w>=5?'Saari force bhejo!':'Goli chalane ki ijaazat hai!');toast(['','','2 star! Teen police bike peeche!',")
r("toast('100 paar! Police peeche lag gayi! Laat maaro ya bhaago',true,2600);","toast('100 paar! Police peeche lag gayi! Laat maaro ya bhaago',true,2600);copSay('Ruk jao! Police!');")

# the roadblock: only AKKI's bike smashes it, everybody else hits it
r("if(D<900)for(const v of n.V)if(!v.away)obst(","if(D<900)for(const v of n.V.slice())if(!v.away&&!rbSmash(n,v,'V'))obst(")
r("if(D<900)for(const b of n.B)obst(b,1.2,.26,'Barricade hai bhai!');for(const m of n.M)if(D<900)obst(m,.25,.25,'Daroga ji ko maaroge?');",
  "if(D<900)for(const b of n.B.slice())if(!rbSmash(n,b,'B')){const h_=obst(b,1.2,.26,'Barricade hai bhai!');if(h_&&n.dyn&&BK!=='sb'&&clock-(RB.tip??-99)>8){RB.tip=clock;setTimeout(()=>toast('Isse todne ke liye taakat wali bike chahiye: AKKI ki Aandhi!',true,2600),600)}}for(const m of n.M.slice())if(D<900&&!rbSmash(n,m,'M'))obst(m,.25,.25,'Daroga ji ko maaroge?');")

r("function palDown(u,side,","""/* police voice: the browser's Hindi voice when it has one, and the line on screen */
function copSay(t){if(G.mode!=='play'||TN.on)return;toast('📢 Police: '+t,true,1800);try{if(mute||!window.speechSynthesis)return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t),V=speechSynthesis.getVoices();u.voice=V.find(v=>/hi[-_]IN/i.test(v.lang))||V.find(v=>/en[-_]IN/i.test(v.lang))||null;u.lang=u.voice?u.voice.lang:'hi-IN';u.pitch=.8;u.rate=1.08;u.volume=1;speechSynthesis.speak(u)}catch(e){}}
/* guns: bursts of three from 3 stars up; steering hard, drifting and speed make you harder to hit */
const GUN={L:[],m:null};
function gunInit(){if(GUN.m)return;const mat=new T.LineBasicMaterial({color:0xffe28a,transparent:true,opacity:.9,blending:T.AdditiveBlending,depthWrite:false,fog:false});for(let i=0;i<14;i++){const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(6),3));const l=new T.Line(g,mat);l.frustumCulled=false;l.visible=false;l.t=0;scene.add(l);GUN.L.push(l)}const fm=new T.MeshBasicMaterial({color:0xffd36a,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false});GUN.m=[];for(let i=0;i<6;i++){const f=new T.Mesh(new T.SphereGeometry(.16,8,6),fm);f.visible=false;f.t=0;scene.add(f);GUN.m.push(f)}}
function gunSnd(d){if(!AC||mute)return;const n=Math.floor(AC.sampleRate*.16),b=AC.createBuffer(1,n,AC.sampleRate),c=b.getChannelData(0);for(let i=0;i<n;i++)c[i]=(Math.random()*2-1)*Math.pow(1-i/n,3.2);const s=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain();s.buffer=b;f.type='lowpass';f.frequency.value=2400-Math.min(1800,d*25);g.gain.value=.55/(1+d*.05);s.connect(f);f.connect(g);g.connect(OUT);s.start()}
function gunFire(x,y,z){gunInit();const D=Math.hypot(P.x-x,P.z-z),st=Math.min(1,Math.abs(P.steer||0)*1.6),p=.4*clamp(1-D/52,.12,1)*(1-.55*st)*(DR.on?.5:1)*(Math.abs(P.v)>20?.75:1)*(J.air?.3:1),hit=rnd()<p,a=rnd()*6.283,m=hit?.25:rr(1.4,3.2),tx=P.x+Math.cos(a)*m,tz=P.z+Math.sin(a)*m,ty=(P.y||0)+(hit?1.1:rr(.2,1.6));
  const l=GUN.L.find(q=>!q.visible)||GUN.L[0],A=l.geometry.attributes.position.array;A.set([x,y,z,tx+(tx-x)*.15,ty,tz+(tz-z)*.15]);l.geometry.attributes.position.needsUpdate=true;l.visible=true;l.t=.07;const f=GUN.m.find(q=>!q.visible)||GUN.m[0];f.position.set(x,y,z);f.visible=true;f.t=.05;gunSnd(D);
  if(!hit){if(rnd()<.5)puff(tx,.15,tz,0,rr(.3,.8),0,.3,.18,1.2,.5,.7);return}
  ME.f.hp-=7;G.shake=Math.max(G.shake,.6);$('hp').classList.remove('hit');void $('hp').offsetWidth;$('hp').classList.add('hit');pow3(P.x,1.7,P.z,'GOLI!','ouch');if(navigator.vibrate&&!calm)try{navigator.vibrate(70)}catch{}
  if(ME.f.hp<=0){ME.f.hp=70;const r_=G.kind==='race';crash(Math.max(9,Math.abs(P.v)),rnd()<.5?1:-1,'Goli lag gayi!');if(r_){G.life--;lifeHud();if(G.life<=0){G.life=2;lifeHud();if(CH)endChase('caught')}}}}
function copGuns(dt){if(GUN.L.length)for(const l of GUN.L)if(l.visible&&(l.t-=dt)<=0)l.visible=false;if(GUN.m)for(const f of GUN.m)if(f.visible&&(f.t-=dt)<=0)f.visible=false;
  if(!CH||CH.w<3||G.safe>0||FL.on||G.mode!=='play'||CH.ns>1.5)return;
  const sh=[];for(const u of POL)if(!u.leave&&!(u.cko>0)&&!((u.wait||0)>0)&&(u.t==='suv'?CH.w>=4:1))sh.push([u,u.x,(u.y||0)+(u.t==='suv'?1.5:1.35),u.z]);if(HELI.on&&HELI.g)sh.push([HELI,HELI.x,HELI.y-1,HELI.z]);
  for(const[u,x,y,z]of sh){if(Math.hypot(P.x-x,P.z-z)>(u===HELI?60:46))continue;u.gt=(u.gt??rr(.8,2))-dt;if(u.gb>0){u.gq=(u.gq||0)-dt;if(u.gq<=0){u.gq=.13;u.gb--;gunFire(x,y,z)}}else if(u.gt<=0){u.gb=3;u.gq=0;u.gt=u===HELI?rr(1.2,2):u.t==='suv'?rr(1.4,2.4):rr(2,3.4)}}}
/* roadblock ahead from 3 stars: barricades right across the road, a jeep and a bike, two constables */
const RB={n:null,cd:0};
function rbStep(dt){RB.cd-=dt;const n=RB.n;if(n){n.life-=dt;const d=Math.hypot(n.x-P.x,n.z-P.z),ahead=(n.x-P.x)*Math.sin(P.h)+(n.z-P.z)*Math.cos(P.h);if(n.life<0||ahead<-80||d>400){rbOff();return}}if(!CH||CH.w<3||RB.n||RB.cd>0||G.mode!=='play')return;
  let p=null;if(RC.st==='go'&&RC.W){const s=RC.ps+rr(150,190);if(s<RC.W.fin*4-30)p=wayPt(RC.W,s,0)}else{const a=P.h,q=near(P.x+Math.sin(a)*160,P.z+Math.cos(a)*160,2);if(q&&q.d<20){const t=at(q.e,q.s);p=[t[0],t[1],t[2],0,q.e.w]}}if(!p){RB.cd=4;return}
  const[x,z,h,o_,w0]=p,o=0,w=Math.max(6,w0||8),B=[],M=[],V=[],put=(ox,f,rr_,A,t)=>A.push({x:x+Math.cos(h)*ox+Math.sin(h)*f,z:z-Math.sin(h)*ox+Math.cos(h)*f,h:h+rr_,t});
  for(let k=-w/2+1.2;k<=w/2-1.1;k+=2.35)put(k+(o||0),0,0,B);put(-w/2+.6+(o||0),3.2,.4,M);put(w/2-.8+(o||0),3.6,2.9,M);put(w/2-1.6+(o||0),6.5,1.3,V,'suv');put(-w/2+1.4+(o||0),5.8,-.9,V,'pbike');for(const v of V)v.y=Math.max(0,ground(v.x,v.z));
  RB.n={V,B,M,name:'Nakabandi',x,z,h,w,warn:99,cd:1e9,ck:1,dyn:1,life:45};NAKA.push(RB.n);RB.cd=30;copSay('Aage nakabandi hai! Ruk jao!');toast('Aage police ki nakabandi!',true,2200)}
function rbOff(){const n=RB.n;RB.n=null;if(!n)return;const i=NAKA.indexOf(n);if(i>=0)NAKA.splice(i,1)}
function rbSmash(n,o,k){if(!n.dyn||BK!=='sb'||Math.abs(P.v)<11)return false;const d=Math.hypot(P.x-o.x,P.z-o.z);if(d>(k==='V'?(o.t==='suv'?2.6:1.6):k==='B'?1.9:1.2))return false;const L=n[k],i=L.indexOf(o);if(i<0)return true;
  if(k==='V'){o.away=1;bits(o.x,.9,o.z,P.vx*.6,P.vz*.6,o.t==='suv'?0xe8f2f6:0x1747e0,1);P.v*=.88}else{L.splice(i,1);bits(o.x,.6,o.z,P.vx*.7,P.vz*.7,k==='B'?0xd8201c:0xc9a46a,k==='B'?.9:.5);if(k==='B')bits(o.x,.6,o.z,P.vx*.7,P.vz*.7,0xf2f2ee,.7);P.v*=.94}
  dust(o.x,o.z,k==='B'?10:16);G.shake=Math.max(G.shake,.75);at3('crash',o.x,o.z,.9,{ref:18});pow3(o.x,1.6,o.z,k==='M'?'HATO!':'DHADAAM!','ko');slowmo(.28,1.2);if(!n.sm){n.sm=1;toast('Nakabandi uda di! Aandhi ki taakat!',false,2200);if(CH)CH.heat=(CH.heat||0)+10}return true}
function palDown(u,side,""")
r("const LR=window.LR={get pend(){return pend},","const LR=window.LR={get pend(){return pend},get RB_(){return RB},get FL_(){return FL},")
r("if(!(CH.sp>0)){const A=POL","if(!(CH.sp>0)&&!(CH.ns>1.5)){const A=POL")
r("function clearCops(){heliOff();","function clearCops(){heliOff();rbOff();")
open(J,'w').write(s)
