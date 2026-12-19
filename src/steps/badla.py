# Race dhamaal: everybody fights everybody. Riders pick a foe, ride up beside him and swing;
# a blow shoves and wobbles, a second one drops him; a falling bike takes neighbours down;
# you get grudges, ganging up near the finish, hit words, sparks, hit-stop and combos.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70])
    s=s.replace(a,b)

# 1) every landed blow: juice, then stagger/fall for any rider
r("if(o.me)G.shake=Math.max(G.shake,.26);\n  if(g.hp<=0){",
  "if(o.me)G.shake=Math.max(G.shake,.26);\n  dmBlow(o,b,f.mv,cx,cz,X,Z);if(!b.me&&rgHit(b,f.mv,cx,cz,o))g.hp=Math.min(g.hp,0);\n  if(g.hp<=0){")
r("b.me?[.5,.62,.74][lv]:.55)","b.me?[.5,.62,.74][lv]:.95)")
r("toast(b.p.n+' ko gira diya!',false,1500)}}}}","toast(b.p.n+' ko gira diya!',false,1500);pow3(q.x,1.7,q.z,'K.O.!','ko')}else dmKO(o,b,q)}}}")

# 2) stagger motion
r("u.lean=damp(u.lean,clamp(-tr*u.v/11.5,-.72,.72),7,dt);const ox=u.x,oz=u.z;u.x+=Math.sin(u.h)*u.v*dt;u.z+=Math.cos(u.h)*u.v*dt;",
  "u.lean=damp(u.lean,clamp(-tr*u.v/11.5,-.72,.72),7,dt);const ox=u.x,oz=u.z;u.x+=Math.sin(u.h)*u.v*dt;u.z+=Math.cos(u.h)*u.v*dt;if(u.svx||u.svz){const e=Math.exp(-1.9*dt);u.x+=u.svx*dt;u.z+=u.svz*dt;u.svx*=e;u.svz*=e;if(Math.abs(u.svx)+Math.abs(u.svz)<.08)u.svx=u.svz=0}if(u.wbl>0){u.wbl-=dt;u.lean+=Math.sin(clock*16+u.wob)*.36*Math.min(1,u.wbl);u.v=Math.max(u.v-3.5*dt,3)}")
r("const lat=clamp(W.o[k]+u.off+u.dg,-lim,lim),t=","const lat=u.lt=clamp(W.o[k]+u.off+u.dg,-lim,lim),t=")

# 3) chasing you: grudge, or you lead late; and riders pick a foe among themselves
r("const ag=u.at>0&&RC.t>5&&Math.abs(ds)<15&&RC.off<9&&!FL.on&&!J.air&&!(u.p.f&&u.p.f.hurt>0);",
  "u.rgd=(u.rgd||0)-dt;const rg=u.rgd>0,late=RC.pr<W.len*.45,lead=RC.pos===1&&late&&ds<0&&ds>-80;if(lead&&u.at<-.4&&rnd()<dt*.9)u.at=rr(3,5);const ag=(u.at>0||rg)&&RC.t>5&&Math.abs(ds)<(rg?45:lead?25:15)&&RC.off<9&&!FL.on&&!J.air&&!(u.p.f&&u.p.f.hurt>0)&&!(u.wbl>.25);if((rg||lead)&&ds<-6&&!(u.wbl>0))want=Math.max(want,Math.min(top*(rg?1.2:1.12),Math.abs(P.v)+(rg?7:4)));"
  "u.fot=(u.fot??rr(1,4))-dt;if(u.fot<0){u.fot=rr(4,8);const c=RC.U.filter(o=>o!==u&&o.fl<=0&&!o.fin&&Math.abs(o.s-u.s)<60);u.foe=c.length&&rnd()<.9?pick(c):null}"
  "if(ds<-40&&!(u.wbl>0))want=Math.max(want,top*1.1);const fo=ds<-40?null:u.foe;if(!ag&&fo&&fo.fl<=0&&!fo.fin&&RC.t>5&&!(u.wbl>.25)&&Math.abs(fo.s-u.s)<60){const fd=fo.s-u.s,gl=(fo.lt??0)+((u.lt??0)>=(fo.lt??0)?1:-1)*1.05;if(bf>14)dg=clamp(gl,-lim,lim)-W.o[k]-u.off;want=clamp(fo.v+fd*1.1,4,top*1.18)}")

# 4) block your line when ahead late / angry
r("let g=RC.lat+u.sd*1.3;if(Math.abs(g)>lim+.3){u.sd*=-1;g=RC.lat+u.sd*1.3}if(bf>14)dg=g-W.o[k]-u.off;want=clamp(Math.abs(P.v)-ds*.9,4,top*1.16)}",
  "let g=RC.lat+u.sd*1.3;if(Math.abs(g)>lim+.3){u.sd*=-1;g=RC.lat+u.sd*1.3}const blk=ds>2.5&&ds<14&&(rg||late);if(blk)g=clamp(RC.lat,-lim,lim);if(bf>14)dg=g-W.o[k]-u.off;want=blk?clamp(Math.abs(P.v)*.97-(ds-5)*.5,4,top*1.12):clamp(Math.abs(P.v)-ds*.9,4,top*(rg?1.25:1.16))}")

# 5) who swings at whom, and how often
r("if(Math.abs(r[0])<2.3&&Math.abs(r[0])>.4&&Math.abs(r[1])<1.15&&r[2]<.8&&(v.me||rnd()<.25)){b=r;break}}if(b){const a=Math.abs(b[0]);strike(o,a<1.7&&rnd()<.45?'kick':'arm',Math.sign(b[0]),b);f.cd=rr(1.6,3.4)-RACES[RC.i].lv*.3}else f.cd=.12",
  "if(Math.abs(r[0])<(v.me?2.4:2.1)&&Math.abs(r[0])>.4&&Math.abs(r[1])<1.4&&r[2]<.8&&(v.me?(o.rgd>0||!o.foe||rnd()<.3):(v===o.foe||!(o.rgd>0)&&rnd()<.4))){b=r;break}}if(b&&!(o.wbl>0)){const a=Math.abs(b[0]);strike(o,a<1.7&&rnd()<(o.rgd>0?.6:.5)?'kick':'arm',Math.sign(b[0]),b);f.cd=Math.max(.5,(o.rgd>0?rr(.7,1.3):o.foe?rr(.9,1.7):rr(1.4,2.8))-RACES[RC.i].lv*.25)}else f.cd=.12")

# 6) a falling bike takes its neighbours with it
r("palFly(u,side,vx,vz,f);","palFly(u,side,vx,vz,f);dmChain(u,side);")

# 7) helpers
r("function palDown(u,side,","""const RGQ=['Ruk ja!','Ab dekh tu!','Tujhe batata hoon!','Bhaag kahan raha hai?','Ye le, badla!','Jeetne nahi doonga!'],RGT={t:-9,k:-9,cr:0},POWW={kick:['DHAD!','DHISHOOM!'],fist:['THAP!','PATAAK!'],chain:['CHHANN!','SAPAAK!'],hit:['THOK!','DHAPP!']};
function rgHit(u,mv,cx,cz,a){if(u.fl>0)return 0;const w={kick:1,chain:1,hit:.85,fist:.55}[mv]||.6;if(clock-(u.stt??-99)>7)u.stn=0;u.stn=(u.stn||0)+w;u.stt=clock;
  if(u.stn>=1.6){u.stn=0;u.rgd=0;return 1}
  const k=(a&&a.me?6:5)+4*w;u.svx=cx*k;u.svz=cz*k;u.wbl=1.25;u.v*=.86-.12*w;u.dg=0;u.sd=0;
  if(a&&a.me){u.rgd=rr(9,13);u.foe=null;if(clock-RGT.t>3){RGT.t=clock;toast(u.p.n+': '+pick(RGQ),false,1300)}for(const o of RC.U)if(o!==u&&o.fl<=0&&!o.fin&&Math.hypot(o.x-u.x,o.z-u.z)<22&&rnd()<.35)o.rgd=Math.max(o.rgd||0,rr(5,8))}
  else if(a&&!(u.rgd>0)){u.foe=a;u.fot=rr(6,10)}
  return 0}
function dmBlow(o,b,mv,cx,cz,X,Z){const d=Math.hypot(X-P.x,Z-P.z);if(d>45)return;
  for(let i=0;i<(o.me||b.me?10:6);i++)spk(X,1.05+rr(-.2,.25),Z,cx*rr(1,3.4)+rr(-1.2,1.2),rr(.6,2.8),cz*rr(1,3.4)+rr(-1.2,1.2),1,rr(.6,.95),.35,rr(.14,.34),.08,8);
  if(o.me){ME.cb=clock-(ME.cbt??-9)<2.6?(ME.cb||1)+1:1;ME.cbt=clock;if(!calm)HS.t=Math.max(HS.t,.07);G.shake=Math.max(G.shake,.45);pow3(X,1.6,Z,pick(POWW[mv]||POWW.hit),'me');if(ME.cb>1)setTimeout(()=>pow3(X,2.2,Z,'COMBO x'+ME.cb,'cb'),110)}
  else if(b.me){G.shake=Math.max(G.shake,.7);pow3(X,1.6,Z,pick(POWW[mv]||POWW.hit),'ouch')}
  else if(d<30)pow3(X,1.6,Z,pick(POWW[mv]||POWW.hit),'')}
function dmKO(o,b,q){const d=Math.hypot(q.x-P.x,q.z-P.z);if(d>45)return;pow3(q.x,1.7,q.z,'K.O.!','ko');if(clock-RGT.k>2.5){RGT.k=clock;toast(o.p.n+' ne '+b.p.n+' ko gira diya!',false,1400)}if(d<22)slowmo(.3,2.5)}
function dmChain(u,side){if(RGT.cr>2||RC.st!=='go')return;RGT.cr++;try{for(const o of RC.U){if(o===u||o.fl>0||o.fin)continue;const dx=o.x-u.x,dz=o.z-u.z,d=Math.hypot(dx,dz);if(d>3||rnd()>.65)continue;o.v*=.8;if(rgHit(o,'kick',dx/(d||1),dz/(d||1),null)){o.p.f.hp=70;palDown(o,Math.sign(dx*Math.cos(o.h)-dz*Math.sin(o.h))||1);pow3(o.x,1.7,o.z,'DHADAAM!','ko')}}
  const dx=P.x-u.x,dz=P.z-u.z;if(Math.hypot(dx,dz)<2.6&&!FL.on){P.lv+=(rnd()<.5?-1:1)*1.6;G.shake=Math.max(G.shake,.6)}}finally{RGT.cr--}}
const POWV=new T.Vector3();
function pow3(x,y,z,t,c){if(G.mode!=='play')return;const L=$('pows');if(!L||L.childElementCount>7)return;POWV.set(x,y,z).project(cam);if(POWV.z>1||Math.abs(POWV.x)>1.1||Math.abs(POWV.y)>1.1)return;const e=document.createElement('b');e.className='pow '+c;e.textContent=t;e.style.left=((POWV.x+1)/2*100)+'%';e.style.top=((1-POWV.y)/2*100)+'%';e.style.setProperty('--r',rr(-12,12).toFixed(0)+'deg');L.appendChild(e);setTimeout(()=>e.remove(),c==='ko'||c==='cb'?1100:750)}
function palDown(u,side,""")

r("function raceEnd(){","function raceEnd(){ME.cb=0;for(const u of RC.U){u.rgd=0;u.wbl=0;u.svx=u.svz=0;u.stn=0;u.foe=null}")
open(J,'w').write(s)

H='/home/claude/game/head.html'; h=open(H).read()
assert h.count('<div id="nblur"')==1
h=h.replace('<div id="nblur"','<div id="pows" aria-hidden="true"></div><div id="nblur"',1)
css='''<style>
#pows{position:fixed;inset:0;pointer-events:none;z-index:6;overflow:hidden}
.pow{position:absolute;transform:translate(-50%,-50%) rotate(var(--r));font:400 clamp(22px,4.2vw,38px)/1 Modak,'Baloo 2',system-ui,sans-serif;color:#fff3c4;-webkit-text-stroke:2px #3a1200;paint-order:stroke;text-shadow:0 3px 0 #7a2600,0 0 14px rgba(255,140,0,.6);white-space:nowrap;animation:pw .75s ease-out forwards}
.pow.me{color:#ffd23a;font-size:clamp(28px,5.4vw,48px)}.pow.ouch{color:#ff5a4a}.pow.cb{color:#62d2ff;font-size:clamp(20px,3.6vw,32px);-webkit-text-stroke:2px #062a44;text-shadow:0 3px 0 #0a3d66}
.pow.ko{color:#ff3b30;font-size:clamp(34px,6.4vw,58px);animation-duration:1.1s}
@keyframes pw{0%{opacity:0;transform:translate(-50%,-50%) rotate(var(--r)) scale(.3)}18%{opacity:1;transform:translate(-50%,-60%) rotate(var(--r)) scale(1.25)}35%{transform:translate(-50%,-62%) rotate(var(--r)) scale(1)}100%{opacity:0;transform:translate(-50%,-120%) rotate(var(--r)) scale(.95)}}
@media(prefers-reduced-motion:reduce){.pow{animation:none;opacity:.9}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
