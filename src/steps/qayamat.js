/* ================= Raat-e-Qayamat intro: the horror track plays from the first second. Near its second hit (17.95 s) the hero throws his taar at the sky,
   is pulled up, comes down on the chhatri on top of Rumi Darwaza and stands there while the camera goes round him: giants fall from the sky and one
   comes up out of the ground, dust everywhere, far roars. The last one lands in front of the gate on the hit at 35.4 s. Music: Pixabay (yevhenastafiev
   "Horror"), roars: Pixabay (phatphrogstudio), Pixabay Content License. Everything is timed by the music's own clock (QYS.ft). ================= */
const QYS={on:0,el:null,mg:null,r:{},lp:null,bad:0,go:0,ft:0,ph:'',e:{},cin:0,cam:0,me:0,G:[],P:[],sk:0,free:0,off:0},QYC=[-1772.4,-2014.3],QYA=17.15,QYV=.5;
const QV=new T.Vector3(),QW=new T.Vector3(),QL=new T.Vector3();
/* inside the tap on Start: make the player, unlock it, and fetch the two roars */
function qyPrime(){if(!AC)return;try{if(!QYS.el){const e=QYS.el=new Audio();e.preload='auto';e.loop=true;e.src='data/qayamat.mp3';e.addEventListener('error',()=>{QYS.bad=1});try{const n=AC.createMediaElementSource(e);QYS.mg=AC.createGain();QYS.mg.gain.value=0;n.connect(QYS.mg);QYS.mg.connect(LIM)}catch(x){QYS.mg=null}}
    const e=QYS.el;if(!QYS.go&&e.paused){if(!QYS.mg)e.volume=0;const p=e.play();if(p&&p.then)p.then(()=>{if(!QYS.go){e.pause();try{e.currentTime=0}catch(x){}}}).catch(()=>{})}}catch(x){QYS.bad=1}
  if(!QYS.lp)QYS.lp=Promise.all(['qroar1','qroar2','qtrailer'].map(k=>fetch('data/'+k+'.mp3').then(r=>r.ok?r.arrayBuffer():Promise.reject(r.status)).then(decA).then(b=>{QYS.r[k]=b}))).catch(()=>{QYS.lp=null})}
const qyWait=()=>Promise.race([QYS.lp||Promise.resolve(),new Promise(r=>setTimeout(r,6000))]).catch(()=>{});
/* the radio is quiet in this mode: the track is the sound of the night */
function qyRadio(){if(RAD.live&&RAD.st){RAD.tok++;radCut();RAD.live=false;try{radUi()}catch(x){}}}
function qyBegin(){const pi=+($('place')||{}).value||0;QYS.key=QYK[pi]||'bld';Object.assign(QYS,{E0:null,xt:null,C:QYC.slice(),on:1,go:1,ft:0,ph:'pre',e:{},cin:0,cam:0,me:0,G:[],P:[],sk:0,free:0,off:0,E:null,pl:0,g1:null,tp:0,fd:0,lp2:null,cut:0,oy:null,oyt:-1,hold:0,sw:0,rt:rr(10,14)});TN.nx=999;const e=QYS.el;
  if(e&&!QYS.bad){try{e.currentTime=0}catch(x){}e.volume=QYS.mg?1:QYV;const p=e.play();if(p&&p.catch)p.catch(()=>{QYS.bad=1});if(QYS.mg){const n=AC.currentTime;QYS.mg.gain.cancelScheduledValues(n);QYS.mg.gain.setValueAtTime(0,n);QYS.mg.gain.linearRampToValueAtTime(mute?0:QYV,n+1.2)}}}
function qyOff(){QYS.on=0;QYS.xt=null;qyTrOff();QYS.go=0;QYS.cin=QYS.cam=QYS.me=0;$('qyskip').hidden=true;qyFade(0,.2);const e=QYS.el;if(!e)return;if(QYS.mg&&AC){QYS.mg.gain.setTargetAtTime(0,AC.currentTime,.15)}setTimeout(()=>{if(!QYS.go){e.pause();try{e.currentTime=0}catch(x){}}},700)}
/* play, pause and level, four times a second */
setInterval(()=>{const e=QYS.el;if(!e||!QYS.go||QYS.bad)return;const ov=G.mode==='over',want=!QYS.hold&&QYS.on&&TN.on&&G.kind==='dev'&&(G.mode==='play'||ov)&&!(RAD.live&&RAD.st);if(want&&e.paused){e.play().catch(()=>{})}else if(!want&&!e.paused)e.pause();if(QYS.mg&&AC){const v=mute?0:ov?QYV*.45:QYV;if(Math.abs(QYS.mg.gain.value-v)>.01)QYS.mg.gain.setTargetAtTime(v,AC.currentTime,.3)}},250);
function qyFade(on,d=.3){const f=$('qyf');if(!f)return;f.style.transitionDuration=d+'s';f.classList.toggle('on',!!on)}
/* a roar from a place: farther = darker, quieter and more echo, panned by where it is on screen */
function qySnd(k,x,y,z,vol=1,rate=1,at=0){const b=QYS.r[k];if(!AC||mute||!b||G.mode!=='play')return;const s=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain(),d=Math.hypot(x-cam.position.x,y-cam.position.y,z-cam.position.z);s.buffer=b;s.playbackRate.value=rate;f.type='lowpass';f.frequency.value=lerp(7000,650,clamp((d-50)/450,0,1));g.gain.value=vol*clamp(1.35-d/520,.2,1.15);s.connect(f);let o=f;
  if(AC.createStereoPanner){const p=AC.createStereoPanner();QL.set(x,y,z).applyMatrix4(cam.matrixWorldInverse);p.pan.value=clamp(QL.x/Math.max(1,Math.hypot(QL.x,QL.z))*.85,-.85,.85);f.connect(p);o=p}o.connect(g);g.connect(OUT);if(REV){const r=AC.createGain();r.gain.value=.55*clamp(d/260,.25,1);g.connect(r);r.connect(REV)}s.start(AC.currentTime+at)}
function qyFar(k,vol,rate){const p=TN.me.p,a=Math.atan2(QYS.C[0]-p.x,QYS.C[1]-p.z)+rr(-.9,.9);qySnd(k,p.x+Math.sin(a)*380,30,p.z+Math.cos(a)*380,vol,rate)}
const QYK={0:'rumi',1:'clock',3:'vidhan',4:'station',6:'residency',7:'lu',9:'hathi',10:'dino',11:'prerna',12:'mega',13:'fun',14:'mela',16:'airport'};
const qyNx=()=>QYS.on&&QYS.ph==='pre'?Math.max(1,QYA-QYS.ft):TN.nx;
/* every frame of the fight: the music clock, the far warnings, then the film */
function qyStep(dt){if(!QYS.on)return;QYS.ft+=dt;const e=QYS.el;if(e&&!QYS.bad&&!QYS.free&&QYS.mg!==undefined&&!e.paused&&e.currentTime>0){const c=e.currentTime;if(c<QYS.ft-20)QYS.free=1;else if(Math.abs(c-QYS.ft)>.3)QYS.ft=c;else QYS.ft+=(c-QYS.ft)*.08}
  const m=QYS.ft,E=QYS.e,once=k=>E[k]?0:(E[k]=1);
  if(QYS.ph==='pre'){if(m>9.25&&once('r1')){qyFar('qroar2',.8,.92);quake(.32);thump(.3);toast('Zameen hil rahi hai…',true,2200)}if(m>12.8&&once('b1')){for(let i=0;i<3;i++){devSnd('boom',.3+.12*i,.34,380,i*1.05);thump(.22+.1*i,i*1.05)}quake(.25)}if(m>15.3&&once('r2')){qyFar('qroar1',.9,.97);quake(.4)}
    if(m>=QYA&&TN.dead<=0&&!(TN.call>0))qyGo();return}
  if(QYS.ph==='fight'){qyIdle(dt);return}qyRun(m)}
/* where a giant can stand near the gate: a road with no house on it, away from the others */
function qyFind(a0,d0){const E=QYS.E;for(let k=0;k<48;k++){const a=a0+(k?rr(-.5,.5)*(1+k/24):0),d=d0+(k?rr(-35,55):0),x=E.x+Math.sin(a)*d,z=E.z+Math.cos(a)*d,q=near(x,z,3);let px=x,pz=z;if(q&&q.d<35){const p=at(q.e,q.s);px=p[0];pz=p[1]}if(ground(px,pz)<-1)continue;let ok=1;for(const[ox,oz]of[[0,0],[7,0],[-7,0],[0,7],[0,-7]])if(topAt(px+ox,pz+oz)>1.2){ok=0;break}if(!ok||QYS.P.some(o=>Math.hypot(o[0]-px,o[1]-pz)<60))continue;QYS.P.push([px,pz]);return[px,pz]}const p=[E.x+Math.sin(a0)*d0,E.z+Math.cos(a0)*d0];QYS.P.push(p);return p}
/* the spot on the rim of the chhatri that looks down the road to the west */
function qyPerch(){const m=LMK.rumi&&LMK.rumi.m,fr=QYS.fr,T_=[];if(m){const g=m.geometry,p=g.attributes.position,I=g.index?g.index.array:null,M=m.matrix.elements,n=I?I.length:p.count,V=k=>{const x=p.getX(k),y=p.getY(k),z=p.getZ(k);return[M[0]*x+M[4]*y+M[8]*z+M[12],M[1]*x+M[5]*y+M[9]*z+M[13],M[2]*x+M[6]*y+M[10]*z+M[14]]};
    for(let i=0;i<n;i+=3){const a=V(I?I[i]:i),b=V(I?I[i+1]:i+1),c=V(I?I[i+2]:i+2);if(Math.max(a[1],b[1],c[1])<15||Math.abs(a[0]-QYC[0])>18||Math.abs(a[2]-QYC[1])>18)continue;const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;if(Math.abs(ny)/(Math.hypot(nx,ny,nz)||1)<.92)continue;T_.push([a,b,c])}}
  const hit=(x,z)=>{let t=-1;for(const[a,b,c]of T_){const d=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);if(Math.abs(d)<1e-9)continue;const l1=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z-c[2]))/d,l2=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z-c[2]))/d,l3=1-l1-l2;if(l1<-1e-4||l2<-1e-4||l3<-1e-4)continue;t=Math.max(t,l1*a[1]+l2*b[1]+l3*c[1])}return t};
  // highest flat floor out of the chhatri's ring, firm all round the feet, where the town's own height agrees
  const fx=Math.sin(fr),fz=Math.cos(fr),sx=Math.cos(fr),sz=-Math.sin(fr),clear=(x,z,y)=>topAt(x,z,y)<y-.35;let b=null;for(let r=4.5;r<=9;r+=.5)for(let a=0;a<6.28;a+=.13){const x=QYC[0]+Math.sin(fr+a)*r,z=QYC[1]+Math.cos(fr+a)*r,h=hit(x,z);if(h<20)continue;let ok=1;for(const[ox,oz]of[[.45,0],[-.45,0],[0,.45],[0,-.45]])if(Math.abs(hit(x+ox,z+oz)-h)>.25){ok=0;break}if(!ok||Math.abs(topAt(x,z,h+1)-h)>.7)continue;for(let d=1;d<=3&&ok;d+=.5)if(!clear(x+fx*d,z+fz*d,h+.5))ok=0;for(const[u,v,y]of[[1.5,.8,1.05],[2.1,.75,1],[-4.4,1.7,2.1],[-3,1.2,1.9]])if(ok&&!clear(x+fx*u+sx*v,z+fz*u+sz*v,h+.9+y))ok=0;if(!ok)continue;const w=h*3-Math.min(a,6.28-a)*1.5-r*.2;if(!b||w>b[3])b=[x,h,z,w]}
  if(!b)b=[QYC[0]+Math.sin(fr)*4,Math.max(20,topAt(QYC[0]+Math.sin(fr)*4,QYC[1]+Math.cos(fr)*4)),QYC[1]+Math.cos(fr)*4];return tnV().set(b[0],b[1]+.9,b[2])}
/* a free place for the camera near a point: not inside a house, a clear line to him */
function qySpot(H,h0,L){for(const[d,y]of L)for(const a of[.42,-.42,.8,-.8,0,1.2,-1.2]){const x=H.x+Math.sin(h0+a)*d,z=H.z+Math.cos(h0+a)*d,Y=H.y+y;if(topAt(x,z,Y)>Y-.8||ground(x,z)<-2)continue;let ok=1;for(let i=1;i<10&&ok;i++){const k=i/10;if(topAt(lerp(x,H.x,k),lerp(z,H.z,k),1e9)>lerp(Y,H.y+.4,k)-.3)ok=0}if(ok)return tnV().set(x,Y,z)}return tnV().set(H.x-Math.sin(h0)*4,H.y+7,H.z-Math.cos(h0)*4)}
function qyGo(){const f=TN.me;Object.assign(QYS,{ph:'go',cin:1,cam:1,me:1,t0:QYS.ft});$('qyskip').hidden=false;f.at=null;f.kn=0;f.sl=0;f.ds=0;f.ld=0;for(const u of TN.U){u.v.set(0,0,0);u.at=null;for(const h of u.hk)Object.assign(h,{on:0,out:0})}
  if(QYS.key!=='rumi'){QYS.E0=qyPerchX();QYS.C=[QYS.E0.x,QYS.E0.z]}else QYS.fr=wrap(JM.h+Math.PI);const H=QYS.H0=f.p.clone(),dR=QYS.dR=Math.atan2(QYS.C[0]-H.x,QYS.C[1]-H.z),el=1.18;f.h=dR;TN.cy=dR;
  QYS.A=tnV().set(H.x+Math.sin(dR)*Math.cos(el)*85,H.y+Math.sin(el)*85,H.z+Math.cos(dR)*Math.cos(el)*85);tnHook(f,0,null,0,null,QW.copy(QYS.A).add(tA.set(Math.cos(dR)*.8,0,-Math.sin(dR)*.8)));tnHook(f,1,null,0,null,QW.copy(QYS.A).add(tA.set(-Math.cos(dR)*.8,0,Math.sin(dR)*.8)));
  QYS.c0=qySpot(H,dR+Math.PI,[[6.5,.9],[8.5,1.8],[5,2.6],[10,4]]);QYS.lk=tnV().set(H.x,H.y+2.2,H.z);tnSnd('taar');devSnd('moo',.4,.5,900,.1)}
/* jump to the gate: the town there has to be built first, the screen is dark meanwhile */
function qyTele(){if(QYS.tp)return;QYS.tp=1;const f=TN.me,E=QYS.E=QYS.E0||qyPerch(),fr=QYS.fr,sd=QW.set(Math.cos(fr),0,-Math.sin(fr));
  QYS.S=tnV().set(E.x+Math.sin(fr)*24,Math.max(E.y-17,Math.max(0,ground(E.x+Math.sin(fr)*24,E.z+Math.cos(fr)*24))+2.5),E.z+Math.cos(fr)*24);QYS.Cb=tnV().set(E.x+Math.sin(fr)*7,E.y+7.5,E.z+Math.cos(fr)*7);QYS.F=tnV().set(E.x,E.y+2.4,E.z);
  QYS.c1=tnV().set(E.x+sd.x*13+Math.sin(fr)*9,E.y+.6,E.z+sd.z*13+Math.cos(fr)*9);f.p.copy(QYS.S);f.pp.copy(f.p);f.v.set(0,0,0);f.air=1;for(const h of f.hk)Object.assign(h,{on:0,out:0});
  Object.assign(P,{x:E.x,z:E.z,y:E.y});for(let i=0;i<6;i++)stream(E.x,E.z,6);QYS.tw=QYS.ft}
function qyReady(){const E=QYS.E,[ci,cj]=tij(E.x,E.z);for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const a=ci+i,b=cj+j;if(a<0||b<0||a>=C.nx||b>=C.nz)continue;if(!TL[a+','+b])return false}return QYS.key==='rumi'?!!(LMK.rumi&&LMK.rumi.m):true}
/* who comes from where: each one in the background at the moment the circling camera looks that way */
const QYT={land:20.6,A:[21.3,22.5],d1:23.9,C:[25.5,26.7],B:[27.6,30.9],d2:31.3,orb:32.6,cl:33.4,os:34.85,G1:[34.2,35.4],end:39},QYW=Math.PI*2/12;
function qyPlan(){if(QYS.pl)return;QYS.pl=1;const E=QYS.E;QYS.th0=Math.atan2(QYS.c1.x-E.x,QYS.c1.z-E.z);const th=t=>QYS.th0+(t-QYT.land)*QYW+Math.PI,s=c=>coarse?c*.95:c;
  QYS.P=[[E.x,E.z]];const g1=qyFind(QYS.fr,98);QYS.pA=qyFind(th(QYT.A[1])+.36,140);QYS.pC=qyFind(th(QYT.C[1])-.36,160);QYS.pB=qyFind(th(29.6)+.3,118);QYS.pd1=[E.x+Math.sin(th(24.3)+.5)*430,E.z+Math.cos(th(24.3)+.5)*430];QYS.pd2=[E.x+Math.sin(th(31.7)-.45)*470,E.z+Math.cos(th(31.7)-.45)*470];
  QYS.pG1=g1;QYS.sz={A:s(WAVES[1][0]),C:s(WAVES[1][1]),B:s(WAVES[2][0]),G1:s(WAVES[0][0])};
  // the friends wait on the lower roofs of the gate
  let n=0;for(const u of TN.U){for(let k=0;k<30;k++){const a=rr(0,6.28),r=rr(7,16)+(k>20?k:0),x=QYS.C[0]+Math.sin(a)*r,z=QYS.C[1]+Math.cos(a)*r,t=topAt(x,z);if((k>20||t>E.y-14&&t<E.y-2)&&ground(x,z)>-1&&Math.hypot(x-E.x,z-E.z)>6&&Math.abs(wrap(Math.atan2(x-E.x,z-E.z)-QYS.fr))>1){u.p.set(x,t+.9,z);u.pp.copy(u.p);u.v.set(0,0,0);u.air=0;u.at=null;for(const h of u.hk)Object.assign(h,{on:0,out:0});u.h=QYS.fr;n++;break}}}}
function qyMake(k,kind,T0,T1,rsv){const p=QYS['p'+k],g=tnGiant(QYS.sz[k],p[0],p[1]),gy=Math.max(0,ground(p[0],p[1]));g.h=Math.atan2(QYS.E.x-g.x,QYS.E.z-g.z);g.qy={k:kind,t0:T0,t1:T1,gy,y0:kind==='fall'?gy+210:gy-g.sc*190,hit:0};g.y=g.qy.y0;g.rsv=rsv;g.v=0;g.cd=99;QYS.G.push(g);if(k==='G1')QYS.g1=g;tnGPose(g,0);return g}
/* the ground gives way where one lands */
function qyBoom(g,big){const x=g.x,z=g.z,y=Math.max(0,ground(x,z)),sc=g.sc,d=Math.hypot(x-cam.position.x,y-cam.position.y,z-cam.position.z),v=clamp(1.25-d/330,.3,1.1)*(big?1.2:1);
  for(let i=0;i<(coarse?10:20);i++){const a=i/(coarse?10:20)*6.283+rr(-.2,.2),r=sc*rr(25,70),e=rr(9,20)*(big?1.3:1);rdCloud(x+Math.sin(a)*r,y+rr(1,5),z+Math.cos(a)*r,sc*rr(70,120),Math.sin(a)*e,rr(1,3.5),Math.cos(a)*e,rr(4.5,7.5),.85)}
  tnDust(x,y,z,sc*170,coarse?10:22);tnRing(QV.set(x,y+.5,z),sc*(big?520:420),.9,0xd2b48a,0);tnRubble(QV.set(x,y+2,z),18,coarse?14:28);
  devSnd('boom',1.25*v,.24,650,0);devSnd('boom',.9*v,.38,1000,.05);thump(1.15*v);quake(1.7*v);G.shake=Math.max(G.shake,.5*v);for(const c of cars)if(Math.hypot(c.x-x,c.z-z)<140)c.jk=.9}
function qyRoar(g,k,vol,rate,at=0){tnRoar(g,3.3);g.roar.s=1;g.cd=99;qySnd(k,g.x,g.y+g.sc*150,g.z,vol,rate,at)}
/* a far one we never see: only a column of dust on the edge of the town and a dull boom */
function qyPlume(p){const y=Math.max(0,ground(p[0],p[1]));for(let i=0;i<(coarse?6:12);i++){const a=rr(0,6.28),e=rr(3,9);rdCloud(p[0]+Math.sin(a)*rr(2,14),y+rr(2,30),p[1]+Math.cos(a)*rr(2,14),rr(18,34),Math.sin(a)*e,rr(2,8),Math.cos(a)*e,rr(5,8),.8)}devSnd('boom',.55,.3,420,.9);thump(.3,.9);quake(.25)}
/* the giants of the film move by the music clock */
function qyG(g,dt){const q=g.qy,m=QYS.ft-QYS.off;
  if(q&&!q.hit){const w=clamp((m-q.t0)/(q.t1-q.t0),0,1);if(q.k==='fall'){g.y=lerp(q.y0,q.gy,w*w);if(w>.15&&rnd()<dt*30)puff(g.x+rr(-3,3),g.y+g.sc*rr(40,170),g.z+rr(-3,3),rr(-1,1),rr(4,9),rr(-1,1),.35,g.sc*30,g.sc*60,rr(.5,1),.5)}
    else{const e=1-Math.pow(1-w,2.2);g.y=lerp(q.y0,q.gy,e)+(w<1?Math.sin(m*47)*.18:0);q.dc=(q.dc||0)+dt*(coarse?5:10);while(q.dc>1){q.dc--;const a=rr(0,6.28),r=g.sc*rr(38,70);rdCloud(g.x+Math.sin(a)*r,q.gy+rr(.5,2),g.z+Math.cos(a)*r,g.sc*rr(28,50),Math.sin(a)*rr(4,10),rr(.5,2.5),Math.cos(a)*rr(4,10),rr(2.5,4.5),.55)}if(rnd()<dt*6){tnRubble(QV.set(g.x+rr(-6,6),q.gy+1,g.z+rr(-6,6)),14,6)}if(rnd()<dt*3)devSnd('boom',.4,.3,360,0);quake(.22)}
    if(w>=1){q.hit=1;g.y=q.gy;if(QYS.sk){tnDust(g.x,q.gy,g.z,g.sc*120,6)}else if(q.k==='fall')qyBoom(g,g===QYS.g1);else{qyBoom(g,0)}}}
  if(q&&q.hit&&!q.rr&&!QYS.sk&&m>(q.t1+(q.k==='rise'?-.4:.45))){q.rr=1;const k=g===QYS.g1?'qroar1':q.k==='rise'?'qroar1':'qroar2';qyRoar(g,k,g===QYS.g1?1.3:1.05,g===QYS.g1?.9:rr(.9,1.05));if(g===QYS.g1)qySnd('qroar2',g.x,g.y+30,g.z,.9,.78,.35)}
  if(q&&q.k==='rise'&&!q.hit&&m>q.t0+.4&&!q.rs&&!QYS.sk){q.rs=1;tnRoar(g,(q.t1-q.t0)+.4);g.roar.s=1}
  if(g.roar){tnRoarStep(g,dt);if(g.roar)g.cd=99}g.v=0;g.h+=clamp(wrap(Math.atan2(TN.me.p.x-g.x,TN.me.p.z-g.z)-g.h),-1,1)*dt*.7;g.y=q&&!q.hit?g.y:Math.max(0,ground(g.x,g.z));g.stun=Math.max(0,g.stun-dt);g.blind=Math.max(0,g.blind-dt);
  // the ones held back wake up when you come close or cut them
  if(g.rsv&&!QYS.cin&&(g.mid.distanceTo(TN.me.p)<g.sc*95*2.8||g.hp<g.max)){g.rsv=0;g.qy=null;g.ch=10;g.cd=rr(1,2);g.tgt=null}}
/* after the film: now and then one of those still waiting lets out a long far roar */
function qyIdle(dt){QYS.rt-=dt;if(QYS.rt>0)return;QYS.rt=rr(11,17);const L=TN.L.filter(g=>g.rsv&&!g.die);if(!L.length)return;const g=pick(L);if(!g.roar){tnRoar(g,3);g.roar.s=1;qySnd(rnd()<.5?'qroar1':'qroar2',g.x,g.y+25,g.z,.75,rr(.85,1))}}
/* the hero is moved by the film */
function qyMe(dt){const f=TN.me,m=QYS.ft;TN.safe=.45;f.pp.copy(f.p);f.kn=0;f.at=null;
  if(QYS.ph==='go'){for(const h of f.hk)if(h.on&&h.s<1){h.s=Math.min(1,h.s+dt*170/Math.max(8,h.a.distanceTo(f.p)));if(h.s>=1)tnSpark(h.a.x,h.a.y,h.a.z,0,2,0,1,.8,.4,.3,2)}f.v.multiplyScalar(Math.exp(-6*dt));f.p.addScaledVector(f.v,dt);f.h=QYS.dR;
    if(m>=17.95&&f.hk[0].s>=.6){QYS.ph='yank';QYS.sp=16;for(const h of f.hk)h.s=1;tnSnd('udan',1.3);tnRing(f.p,4,.45,0x8fd4ff,0);tnDust(f.p.x,f.p.y-.9,f.p.z,3.5,8);thump(.3)}}
  else if(QYS.ph==='yank'){QYS.sp=Math.min(95,QYS.sp+150*dt);QV.subVectors(QYS.A,f.p);const l=QV.length();f.v.copy(QV.divideScalar(l||1)).multiplyScalar(QYS.sp);f.p.addScaledVector(f.v,dt);f.air=1;if(rnd()<dt*12)tnJet(f,1);
    if(m>=18.75&&!QYS.fd){QYS.fd=1;qyFade(1,.3)}if(m>=19.05||l<6)qyTele(),QYS.ph='wait'}
  else if(QYS.ph==='wait'){stream(QYS.E.x,QYS.E.z,3);f.p.copy(QYS.S);f.v.set(0,0,0);if((qyReady()||m-QYS.tw>7)&&m>=19.15){qyPlan();QYS.ph='up';QYS.u0=m;QYS.off=Math.max(0,m+1.45-QYT.land);if(!QYS.sk){qyFade(0,.35);tnHook(f,0,null,0,null,QYS.F);tnHook(f,1,null,0,null,QYS.F);for(const h of f.hk)h.s=.55;tnSnd('taar')}}}
  else if(QYS.ph==='up'){const w=clamp((m-QYS.u0)/1.3,0,1),e=w<.5?2*w*w:1-Math.pow(-2*w+2,2)/2,a=QYS.S,b=QYS.Cb,c=QYS.E,u=1-e;QV.set(u*u*a.x+2*u*e*b.x+e*e*c.x,u*u*a.y+2*u*e*b.y+e*e*c.y,u*u*a.z+2*u*e*b.z+e*e*c.z);f.v.subVectors(QV,f.p).divideScalar(Math.max(dt,1e-3));f.p.copy(QV);f.air=1;for(const h of f.hk)if(h.s<1)h.s=Math.min(1,h.s+dt*3);
    if(w>=1||QYS.sk){f.p.copy(QYS.E);f.v.set(0,0,0);f.air=0;f.ld=1.6;for(const h of f.hk){h.on=0;h.out=1}QYS.ph='perch';if(!QYS.sk){thump(.5);if(VAR.thud)shot('thud',.7);tnDust(QYS.E.x,QYS.E.y-.9,QYS.E.z,2.8,7);tnRing(QYS.E,3.5,.45,0xdfe9ff,0)}}}
  if(QYS.ph==='perch'||QYS.ph==='end'){f.p.copy(QYS.E);f.v.set(0,0,0);f.air=0;f.h=QYS.fr;const r=m-QYS.off;f.ld=r<22.1?Math.max(f.ld-dt,.3):Math.max(0,f.ld-dt)}
  if(f.air||QYS.ph==='perch')tnBody(f,0)}
/* the film's own clock: who appears when, the end */
function qyRun(m){const r=m-QYS.off,E=QYS.e,once=k=>E[k]?0:(E[k]=1);
  if(QYS.sk){if(!QYS.tp){if(QYS.ft-QYS.skt>.22)qyTele(),QYS.ph='wait'}if(QYS.ph==='perch'||QYS.ph==='up'&&QYS.pl){qySkipEnd()}return}
  if(!QYS.pl)return;
  if(r>=QYT.A[0]&&once('A'))qyMake('A','fall',QYT.A[0],QYT.A[1],1);
  if(r>=QYT.d1&&once('d1'))qyPlume(QYS.pd1);
  if(r>=QYT.C[0]&&once('C'))qyMake('C','fall',QYT.C[0],QYT.C[1],1);
  if(r>=QYT.B[0]&&once('B')){qyMake('B','rise',QYT.B[0],QYT.B[1],1);qySnd('qroar2',QYS.pB[0],5,QYS.pB[1],.55,.7,.2)}
  if(r>=QYT.d2&&once('d2')){qyPlume(QYS.pd2);qyFar('qroar2',.6,.85)}
  if(r>=QYT.G1[0]&&once('G1'))qyMake('G1','fall',QYT.G1[0],QYT.G1[1],0);
  if(r>=QYT.os&&once('os'))QYS.cut=1;
  if(r>=QYT.end&&once('end'))qyEnd()}
function qySkip(){if(!QYS.cin||QYS.sk||QYS.ph==='end')return;QYS.sk=1;QYS.skt=QYS.ft;qyFade(1,.2);$('qyskip').hidden=true}
function qySkipEnd(){if(QYS.ft-QYS.skt<.25)return;const f=TN.me;f.p.copy(QYS.E);f.v.set(0,0,0);f.air=0;for(const h of f.hk){h.on=0;h.out=0}const r=QYT;for(const[k,kind,t]of[['A','fall',r.A],['C','fall',r.C],['B','rise',r.B],['G1','fall',r.G1]])if(!QYS.e[k]){QYS.e[k]=1;qyMake(k,kind,t[0],t[1],k!=='G1')}for(const g of QYS.G){const q=g.qy;if(q&&!q.hit){q.hit=1;q.rr=1;g.y=q.gy}}
  if(QYS.g1){tnRoar(QYS.g1,3);QYS.g1.roar.s=1;qySnd('qroar1',QYS.g1.x,30,QYS.g1.z,1,.92,.3)}qyEnd();qyFade(0,.4)}
function qyEnd(){QYS.cin=QYS.cam=QYS.me=0;QYS.ph='fight';$('qyskip').hidden=true;const f=TN.me;f.p.copy(QYS.E);f.pp.copy(f.p);f.v.set(0,0,0);f.air=0;f.ld=0;f.h=QYS.fr;TN.cy=QYS.fr;TN.snap=1;TN.lk=0;
  for(const g of QYS.G)if(!g.rsv){g.qy=null;g.cd=Math.max(g.cd===99?0:g.cd,4.5);g.ch=24;g.tgt=null;if(g===QYS.g1)rdCops(g)}TN.wave=1;TN.nx=7.5;TN.eg=null;tnBan('Lehar 1','Danav aa gaya!');tnSnd('ghanta');TN.cld=1;TN.cwq=.35;TN.cqs=TN.sh?Object.keys(TN.sh).length:0;rsMove();TN.safe=.45}
/* the reserve takes the place of new ones when the next wave is due */
function qyWake(g,i){g.rsv=0;g.qy=null;g.tgt=null;g.hp=g.max=Math.round(150*g.sc/.16*DF().hp*(1+.07*Math.max(0,TN.wave-1)));g.cd=rr(1.5,2.5)+i*1.2+1.5;if(!i){rdEntry(g,true);if(TN.wave>1&&!g.boss&&TN.ec>2.4)TN.ec=TN.eT=2.4;rdCops(g)}else{g.rc=rr(1.5,3)+i;g.ch=10}}
/* the camera of the film */
function qyCam(dt){const f=TN.me,m=QYS.ft,r=m-QYS.off,tall=cam.aspect<.8,fv=tall?72:52;let fov=fv,snap=0;
  if(QYS.ph==='go'||QYS.ph==='yank'){cam.position.copy(QYS.c0);QV.set(f.p.x,f.p.y+(QYS.ph==='go'?1.6:.4),f.p.z);QYS.lk.lerp(QV,1-Math.exp(-(QYS.ph==='go'?4:9)*dt));fov=fv+6}
  else if(QYS.ph==='wait'||QYS.ph==='up'){cam.position.copy(QYS.c1);QV.set(f.p.x,f.p.y+.3,f.p.z);if(QYS.ph==='wait')QYS.lk.copy(QYS.E);else QYS.lk.lerp(QV,1-Math.exp(-7*dt));fov=fv+4}
  else{const E=QYS.E,H=QV.set(E.x,E.y+.45,E.z),fr=QYS.fr,fx=Math.sin(fr),fz=Math.cos(fr),sx=Math.cos(fr),sz=-Math.sin(fr),hd=E.y+.72,orb=t=>{const th=QYS.th0+(t-QYT.land)*QYW,h0=Math.hypot(QYS.c1.x-E.x,QYS.c1.z-E.z),R=lerp(h0,7.6,sst(QYT.land,24.5,t)),x=E.x+Math.sin(th)*R,z=E.z+Math.cos(th)*R;let Y=lerp(QYS.c1.y-E.y,1.6,sst(QYT.land,25,t));for(let k=0;k<12;k++){let ok=1;for(let i=1;i<10&&ok;i++){const q=i/10;if(topAt(lerp(x,E.x,q),lerp(z,E.z,q),1e9)>E.y+lerp(Y,.4,q)-.2)ok=0}if(ok)break;Y+=.7}QYS.oy=QYS.oyt===t?QYS.oy:QYS.oy==null?Y:damp(QYS.oy,Y,2.2,1/60);QYS.oyt=t;return QW.set(x,E.y+QYS.oy,z)};
    const close=t=>QW.set(E.x+fx*lerp(2.1,1.45,sst(QYT.cl,QYT.os,t))+sx*.75,hd+.12,E.z+fz*lerp(2.1,1.45,sst(QYT.cl,QYT.os,t))+sz*.75),g=QYS.g1;
    if(r<QYT.orb){cam.position.copy(orb(r));QL.set(E.x-(cam.position.x-E.x)*.6,E.y-.2,E.z-(cam.position.z-E.z)*.6);fov=fv}
    else if(r<QYT.cl){const k=sst(QYT.orb,QYT.cl,r),a=orb(QYT.orb).clone();cam.position.copy(a.lerp(close(QYT.cl),k));QL.set(E.x,lerp(H.y,hd,k),E.z);fov=lerp(fv,fv-14,k)}
    else if(r<QYT.os){cam.position.copy(close(r));QL.set(E.x,hd-.02,E.z);fov=fv-14}
    else{const os=QW.set(E.x-fx*4.4+sx*1.7,E.y+1.25,E.z-fz*4.4+sz*1.7),k=sst(36.4,QYT.end,r),wide=tB.set(E.x-fx*15+sx*7,E.y+9,E.z-fz*15+sz*7);cam.position.copy(os.lerp(wide,k*k*(3-2*k)));tC.set(g?g.x:E.x+fx*90,g?(g.qy?g.qy.gy:g.y)+g.sc*lerp(105,120,k):20,g?g.z:E.z+fz*90);QL.copy(tC).lerp(H,.18+.25*k);fov=lerp(fv-4,fv+4,k);if(QYS.cut){QYS.cut=0;snap=1}}
    if(snap||!QYS.lp2)QYS.lp2=QL.clone();else QYS.lp2.lerp(QL,1-Math.exp(-(r<QYT.orb?10:6)*dt));QYS.lk.copy(QYS.lp2)}
  cam.lookAt(QYS.lk);cam.fov=TN.fv=damp(cam.fov,fov,snap?60:3,dt);cam.updateProjectionMatrix()}
addEventListener('keydown',e=>{if(QYS.cin&&(e.code==='Escape'||e.code==='Enter')){e.preventDefault();e.stopImmediatePropagation();qySkip()}},true);
setTimeout(()=>{on('qyskip',qySkip);Object.assign(window.LR,{QYS,QYT,qyGo,qySkip,qyFind,qyPerch,qyMeshPerch,qyOk,LMN})},0);

/* Switch: the horror track fades out, the trailer cue hits when his eyes open (its big hit is 1.5 s in), then the night comes back from its loud part */
function qySwitch(){if(!QYS.on||QYS.sw||G.kind!=='dev')return;QYS.sw=1;QYS.hold=1;if(QYS.mg&&AC)QYS.mg.gain.setTargetAtTime(0,AC.currentTime,.25);const b=QYS.r.qtrailer;if(!AC||!b||mute){QYS.hold=0;return}
  const s=AC.createBufferSource(),g=AC.createGain(),n=AC.currentTime;s.buffer=b;g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(.85,n+.12);g.gain.setValueAtTime(.85,n+b.duration-3.2);g.gain.linearRampToValueAtTime(0,n+b.duration-.2);s.connect(g);g.connect(LIM);s.start(n);QYS.tr={s,g};
  setTimeout(()=>{if(QYS.el){QYS.el.pause();try{QYS.el.currentTime=52.9}catch(x){}}},1300);setTimeout(()=>{if(QYS.tr&&QYS.tr.s===s){QYS.tr=null;QYS.hold=0}},(b.duration-3.4)*1000)}
function qyTrOff(){const t=QYS.tr;QYS.tr=null;QYS.hold=0;QYS.sw=0;if(t&&AC){t.g.gain.setTargetAtTime(0,AC.currentTime,.1);try{t.s.stop(AC.currentTime+.5)}catch(x){}}}

/* the other stages: the top of their own landmark (a dinosaur, the mall roof, the clock tower...), the axle of the giant wheel at the fair, or the tallest flat roof near you */
function qyOk(x,z,h,fr){const fx=Math.sin(fr),fz=Math.cos(fr),sx=Math.cos(fr),sz=-Math.sin(fr),clear=(x_,z_,y)=>topAt(x_,z_,y)<y-.35;for(let d=1;d<=3;d+=.5)if(!clear(x+fx*d,z+fz*d,h+.5))return false;for(const[u,v,y]of[[1.5,.8,1.05],[2.1,.75,1],[-4.4,1.7,2.1],[-3,1.2,1.9]])if(!clear(x+fx*u+sx*v,z+fz*u+sz*v,h+.9+y))return false;return true}
function qyMeshPerch(m,cx,cz,fr,lo=0){const g=m.geometry,p=g.attributes.position,I=g.index?g.index.array:null,M=m.matrix.elements,n=I?I.length:p.count,V=k=>{const x=p.getX(k),y=p.getY(k),z=p.getZ(k);return[M[0]*x+M[4]*y+M[8]*z+M[12],M[1]*x+M[5]*y+M[9]*z+M[13],M[2]*x+M[6]*y+M[10]*z+M[14]]},H=new Map();
  for(let i=0;i<n;i+=3){const a=V(I?I[i]:i),b=V(I?I[i+1]:i+1),c=V(I?I[i+2]:i+2);if(Math.max(a[1],b[1],c[1])<7)continue;const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;if(Math.abs(ny)/(Math.hypot(nx,ny,nz)||1)<.8)continue;
    const d=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);if(Math.abs(d)<1e-6)continue;for(let X=Math.floor(Math.min(a[0],b[0],c[0])*2);X<=Math.max(a[0],b[0],c[0])*2;X++)for(let Z=Math.floor(Math.min(a[2],b[2],c[2])*2);Z<=Math.max(a[2],b[2],c[2])*2;Z++){const x=X/2+.25,z=Z/2+.25,l1=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z-c[2]))/d,l2=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z-c[2]))/d,l3=1-l1-l2;if(l1<0||l2<0||l3<0)continue;const y=l1*a[1]+l2*b[1]+l3*c[1],k=X+','+Z;if(!(H.get(k)>=y))H.set(k,y)}}
  let best=null;for(const[k,y]of H){const[X,Z]=k.split(',').map(Number);let ok=0;for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1]]){const q=H.get((X+i)+','+(Z+j));if(q!==undefined&&Math.abs(q-y)<=(lo?.7:.45))ok++}if(ok<(lo?2:4))continue;const x=X/2+.25,z=Z/2+.25;const ta=topAt(x,z,y+1);if(ta>y+.8)continue;
    const dx=x-cx,dz=z-cz,dl=Math.hypot(dx,dz)||1,face=(dx*Math.sin(fr)+dz*Math.cos(fr))/dl,ah=H.get((X+Math.round(Math.sin(fr)*5))+','+(Z+Math.round(Math.cos(fr)*5))),edge=ah===undefined||ah<y-2?4:0,w=Math.min(y,70)*3+edge+face*3;if(best&&w<=best[3])continue;if(!lo&&!qyOk(x,z,y,fr))continue;best=[x,y,z,w]}
  if(best)QYS.xt=[best[0],best[2],best[1]];return best?tnV().set(best[0],best[1]+.9,best[2]):null}
function qyRoof(p){let best=null;for(let r=12;r<=240;r+=4)for(let a=0;a<6.28;a+=Math.max(.06,5/r)){const x=p.x+Math.sin(a)*r,z=p.z+Math.cos(a)*r,h=topAt(x,z);if(h<9||h>70)continue;let ok=1;for(const[i,j]of[[1.3,0],[-1.3,0],[0,1.3],[0,-1.3]])if(Math.abs(topAt(x+i,z+j)-h)>.35){ok=0;break}if(!ok)continue;const w=Math.min(h,45)-r*.035;if(best&&w<=best[3])continue;const fr=Math.atan2(p.x-x,p.z-z);if(!qyOk(x,z,h,fr))continue;best=[x,h,z,w,fr]}
  if(!best)return null;QYS.fr=best[4];return tnV().set(best[0],best[1]+.9,best[2])}
function qyPerchX(){const k=QYS.key,p=TN.me.p;
  if(k==='mela'&&MLA.on){const[x,z]=mlW(64.25,0);QYS.fr=mlHd(-Math.PI/2);QYS.xt=[x,z,16.25];return tnV().set(x,16.25+.9,z)}
  const L=LMN.find(l=>l[0]===k),m=L&&LMK[k]&&LMK[k].m;if(m){QYS.fr=Math.atan2(L[4][0]-L[2],L[4][1]-L[3]);const r=qyMeshPerch(m,L[2],L[3],QYS.fr)||qyMeshPerch(m,L[2],L[3],QYS.fr,1);if(r)return r}
  const r=qyRoof(p);if(r)return r;QYS.fr=TN.cy;return tnV().set(p.x,Math.max(p.y,8),p.z)}
