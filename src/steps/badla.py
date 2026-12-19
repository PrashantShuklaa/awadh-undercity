# Race: riders hit back, gang up on the leader, one kick shoves them away, a second one drops them
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70])
    s=s.replace(a,b)

# 1) the blow lands on a rider: stagger first, fall on the second good one
r("if(o.me)G.shake=Math.max(G.shake,.26);\n  if(g.hp<=0){",
  "if(o.me)G.shake=Math.max(G.shake,.26);\n  if(o.me&&!b.me)rgHit(b,f.mv,cx,cz);\n  if(g.hp<=0){")

# 2) stagger motion: slides off sideways, wobbles, then rides back at you
r("u.lean=damp(u.lean,clamp(-tr*u.v/11.5,-.72,.72),7,dt);const ox=u.x,oz=u.z;u.x+=Math.sin(u.h)*u.v*dt;u.z+=Math.cos(u.h)*u.v*dt;",
  "u.lean=damp(u.lean,clamp(-tr*u.v/11.5,-.72,.72),7,dt);const ox=u.x,oz=u.z;u.x+=Math.sin(u.h)*u.v*dt;u.z+=Math.cos(u.h)*u.v*dt;if(u.svx||u.svz){const e=Math.exp(-1.9*dt);u.x+=u.svx*dt;u.z+=u.svz*dt;u.svx*=e;u.svz*=e;if(Math.abs(u.svx)+Math.abs(u.svz)<.08)u.svx=u.svz=0}if(u.wbl>0){u.wbl-=dt;u.lean+=Math.sin(clock*16+u.wob)*.34*Math.min(1,u.wbl);u.v=Math.max(u.v-3.5*dt,3)}")

# 3) who chases you: grudge, or you are leading late in the race
r("const ag=u.at>0&&RC.t>5&&Math.abs(ds)<15&&RC.off<9&&!FL.on&&!J.air&&!(u.p.f&&u.p.f.hurt>0);",
  "u.rgd=(u.rgd||0)-dt;const rg=u.rgd>0,late=RC.pr<W.len*.45,lead=RC.pos===1&&late&&ds<0&&ds>-80;if(lead&&u.at<-.4&&rnd()<dt*.9)u.at=rr(3,5);const ag=(u.at>0||rg)&&RC.t>5&&Math.abs(ds)<(rg?45:lead?25:15)&&RC.off<9&&!FL.on&&!J.air&&!(u.p.f&&u.p.f.hurt>0)&&!(u.wbl>.25);if((rg||lead)&&ds<-6&&!(u.wbl>0))want=Math.max(want,Math.min(top*(rg?1.2:1.12),Math.abs(P.v)+(rg?7:4)));")

# 4) a rider just ahead near the end (or with a grudge) sits in your line and holds you back
r("let g=RC.lat+u.sd*1.3;if(Math.abs(g)>lim+.3){u.sd*=-1;g=RC.lat+u.sd*1.3}if(bf>14)dg=g-W.o[k]-u.off;want=clamp(Math.abs(P.v)-ds*.9,4,top*1.16)}",
  "let g=RC.lat+u.sd*1.3;if(Math.abs(g)>lim+.3){u.sd*=-1;g=RC.lat+u.sd*1.3}const blk=ds>2.5&&ds<14&&(rg||late);if(blk)g=clamp(RC.lat,-lim,lim);if(bf>14)dg=g-W.o[k]-u.off;want=blk?clamp(Math.abs(P.v)*.97-(ds-5)*.5,4,top*1.12):clamp(Math.abs(P.v)-ds*.9,4,top*(rg?1.25:1.16))}")

# 5) angry riders swing at you, and swing more often
r("if(Math.abs(r[0])<2.3&&Math.abs(r[0])>.4&&Math.abs(r[1])<1.15&&r[2]<.8&&(v.me||rnd()<.25)){b=r;break}}if(b){const a=Math.abs(b[0]);strike(o,a<1.7&&rnd()<.45?'kick':'arm',Math.sign(b[0]),b);f.cd=rr(1.6,3.4)-RACES[RC.i].lv*.3}else f.cd=.12",
  "if(Math.abs(r[0])<2.3&&Math.abs(r[0])>.4&&Math.abs(r[1])<1.15&&r[2]<.8&&(v.me||!(o.rgd>0)&&rnd()<.25)){b=r;break}}if(b&&!(o.wbl>0)){const a=Math.abs(b[0]);strike(o,a<1.7&&rnd()<(o.rgd>0?.6:.45)?'kick':'arm',Math.sign(b[0]),b);f.cd=(o.rgd>0?rr(.8,1.5):rr(1.6,3.4))-RACES[RC.i].lv*.3}else f.cd=.12")

# 6) helpers
r("function palDown(u,side,","""const RGQ=['Ruk ja!','Ab dekh tu!','Tujhe batata hoon!','Bhaag kahan raha hai?','Ye le, badla!','Jeetne nahi doonga!'],RGT={t:-9};
function rgHit(u,mv,cx,cz){if(u.fl>0)return;const w={kick:1,chain:1,hit:.85,fist:.55}[mv]||.6;if(clock-(u.stt??-99)>7)u.stn=0;u.stn=(u.stn||0)+w;u.stt=clock;
  if(u.stn>=1.6){u.p.f.hp=Math.min(u.p.f.hp,0);u.stn=0;u.rgd=0;return}
  const k=6+4*w;u.svx=cx*k;u.svz=cz*k;u.wbl=1.25;u.v*=.86-.12*w;u.dg=0;u.sd=0;u.rgd=rr(9,13);
  if(clock-RGT.t>3){RGT.t=clock;toast(u.p.n+': '+pick(RGQ),false,1300)}
  for(const o of RC.U)if(o!==u&&o.fl<=0&&!o.fin&&Math.hypot(o.x-u.x,o.z-u.z)<22&&rnd()<.35)o.rgd=Math.max(o.rgd||0,rr(5,8))}
function palDown(u,side,""")

# reset per race: no carried grudges
r("function raceEnd(){","function raceEnd(){for(const u of RC.U){u.rgd=0;u.wbl=0;u.svx=u.svz=0;u.stn=0}")
open(J,'w').write(s)
