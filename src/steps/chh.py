# film: the 3D chhatri on Rumi stood between the camera and the hero/Doom Raja. While the film camera runs at Rumi, the chhatri above the drum is cut away
r('function tnCam(dt){if(!TN.on',"""const BRK={n:coarse?160:380,m:null,L:[],F:null},brkQ=new T.Quaternion(),brkE=new T.Euler(),brkM=new T.Matrix4(),brkP=new T.Vector3(),brkS=new T.Vector3();
/* bricks and plaster lumps that fly from a broken wall, bounce and settle; and a short fireball flash */
function brkKit(){if(BRK.m)return;const g=new T.BoxGeometry(.5,.17,.26),im=new T.InstancedMesh(g,new T.MeshLambertMaterial(),BRK.n),c=new T.Color();im.instanceMatrix.setUsage(T.DynamicDrawUsage);im.count=0;im.frustumCulled=false;for(let i=0;i<BRK.n;i++){c.setHex([0x8a4a30,0x7a3c26,0x9c5a3a,0xc2ad8c,0xa08a6a,0x6e3a28,0x8f4f33][i%7]);im.setColorAt(i,c)}scene.add(im);BRK.m=im;
  const cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d'),gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,248,215,1)');gr.addColorStop(.22,'rgba(255,190,90,.95)');gr.addColorStop(.55,'rgba(215,85,25,.5)');gr.addColorStop(1,'rgba(70,25,8,0)');x.fillStyle=gr;x.fillRect(0,0,64,64);const t=new T.CanvasTexture(cv);BRK.F=[];for(let i=0;i<4;i++){const s=new T.Sprite(new T.SpriteMaterial({map:t,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));s.visible=false;s.frustumCulled=false;scene.add(s);BRK.F.push({s,t:9,S:1})}}
function brkBlast(x,y,z,S,H,dx=0,dz=0,n=40){brkKit();const f=BRK.F.find(q=>q.t>.7)||BRK.F[0];f.t=0;f.S=S;f.s.position.set(x,y,z);f.s.visible=true;const g0=Math.max(0,topAt(x,z,1e9)<y?0:0);
  for(let i=0;i<(coarse?n*.5:n);i++){const a=rr(0,6.28),q=rr(0,.5)*S,e=rr(3,13);if(BRK.L.length>=BRK.n)BRK.L.shift();BRK.L.push({x:x+Math.cos(a)*q,y:rr(.6,Math.max(1.2,H)),z:z+Math.sin(a)*q,vx:Math.cos(a)*e+dx*rr(2,8),vy:rr(2,12),vz:Math.sin(a)*e+dz*rr(2,8),rx:rr(0,6),ry:rr(0,6),wx:rr(-10,10),wy:rr(-10,10),s:rr(.8,2.1),t:0,gy:g0})}
  for(let i=0;i<(coarse?2:5);i++)rdCloud(x+rr(-.3,.3)*S,y+rr(0,H*.4),z+rr(-.3,.3)*S,S*rr(.3,.5)+2,rr(-1.5,1.5),rr(1.5,3.5),rr(-1.5,1.5),rr(6,9),.9)}
function brkDraw(dt){if(!BRK.m)return;for(const f of BRK.F){if(f.t>.7){f.s.visible=false;continue}f.t+=dt;const k=Math.min(1,f.t/.7);f.s.scale.setScalar(f.S*(.35+1.7*Math.sqrt(k)));f.s.material.opacity=(1-k)*(1-k)}
  let n=0;for(const p of BRK.L){p.t+=dt;if(!p.rest){p.vy-=14*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.rx+=p.wx*dt;p.ry+=p.wy*dt;if(p.y<p.gy+.09*p.s){p.y=p.gy+.09*p.s;if(Math.abs(p.vy)<2.6)p.rest=1;else{p.vy*=-.3;p.vx*=.5;p.vz*=.5;p.wx*=.45;p.wy*=.45}}}
    brkP.set(p.x,p.y-Math.max(0,p.t-7)*.25,p.z);brkE.set(p.rest?Math.round(p.rx/1.5708)*1.5708:p.rx,p.ry,0);brkQ.setFromEuler(brkE);brkS.setScalar(p.s);brkM.compose(brkP,brkQ,brkS);BRK.m.setMatrixAt(n++,brkM)}
  BRK.L=BRK.L.filter(p=>p.t<9);BRK.m.count=n;BRK.m.instanceMatrix.needsUpdate=true}
const qyChB=(x,z,y)=>QYS.key==='rumi'&&Math.hypot(x-QYC[0],z-QYC[1])<2.9&&y<37.2;
function tnCam(dt){if(!BRK.m&&TN.on)brkKit();brkDraw(dt);if(!TN.on""")
# film camera never inside the chhatri, and the circling shot rises over it rather than look through it
r('if(topAt(lerp(x,E.x,q),lerp(z,E.z,q),1e9)>E.y+lerp(Y,.4,q)-.2)ok=0}if(ok)break;Y+=.7}','if(topAt(lerp(x,E.x,q),lerp(z,E.z,q),1e9)>E.y+lerp(Y,.4,q)-.2||qyChB(lerp(x,E.x,q),lerp(z,E.z,q),E.y+lerp(Y,.4,q)))ok=0}if(ok)break;Y+=.7}')
r('for(let k=0;k<12;k++){let ok=1;for(let i=1;i<10&&ok;i++){const q=i/10;','for(let k=0;k<22;k++){let ok=1;for(let i=1;i<10&&ok;i++){const q=i/10;')
r('  cam.lookAt(QYS.lk);cam.fov=TN.fv=damp(cam.fov,fov,snap?60:3,dt);cam.updateProjectionMatrix()}','  if(QYS.key==="rumi"){const dx=cam.position.x-QYC[0],dz=cam.position.z-QYC[1],d=Math.hypot(dx,dz);if(d<3.7&&cam.position.y>26.5&&cam.position.y<37.5){const k=3.7/(d||1);cam.position.x=QYC[0]+dx*k;cam.position.z=QYC[1]+dz*k}}\n  cam.lookAt(QYS.lk);cam.fov=TN.fv=damp(cam.fov,fov,snap?60:3,dt);cam.updateProjectionMatrix()}')
# bricks and a flash wherever a building or the gate breaks
r("tnRubble(tA.set(x,Math.max(2,H*.6),z),13,coarse?8:18);","tnRubble(tA.set(x,Math.max(2,H*.6),z),13,coarse?8:18);brkBlast(x,Math.max(2,H*.5),z,S*.8,H,dx,dz,45);")
r("devSnd('boom',1.3,.18,500,.25);devSnd('boom',1,.3,800,.6);quake(2.6)","brkBlast(cx+sx*6,yc+6,cz+sz*6,16,top-6,sx,sz,80);devSnd('boom',1.3,.18,500,.25);devSnd('boom',1,.3,800,.6);quake(2.6)")
open('/home/claude/game/game.js','w').write(s)
# the film used to wait 17 s for the music build-up; start the music 11.5 s in, so the film comes in about 6 s
s=open('/home/claude/game/game.js').read()
r("on:1,go:1,ft:0,ph:'pre'","on:1,go:1,ft:QYSK,ph:'pre'")
r("if(e&&!QYS.bad){try{e.currentTime=0}catch(x){}e.volume","if(e&&!QYS.bad){try{e.currentTime=QYSK}catch(x){}e.volume")
r("function qyBegin(){","const QYSK=11.5;\nfunction qyBegin(){")
open('/home/claude/game/game.js','w').write(s)
# the new Rumi has ~80k triangles: 5000 rays against it froze the film ~7 s. Rays now hit a small copy of only the top, flat-ish faces near the chhatri
s=open('/home/claude/game/game.js').read()
r("function qyApex(){const m=LMK.rumi&&LMK.rumi.m;if(!m)return null;","function qyTop(m){if(m.userData.top)return m.userData.top;m.updateMatrixWorld();const g=m.geometry,p=g.attributes.position,I=g.index?g.index.array:null,n=I?I.length:p.count,W=m.matrixWorld,a=new T.Vector3(),b=new T.Vector3(),c=new T.Vector3(),u=new T.Vector3(),v=new T.Vector3(),o=[];for(let i=0;i<n;i+=3){a.fromBufferAttribute(p,I?I[i]:i).applyMatrix4(W);b.fromBufferAttribute(p,I?I[i+1]:i+1).applyMatrix4(W);c.fromBufferAttribute(p,I?I[i+2]:i+2).applyMatrix4(W);if(Math.max(a.y,b.y,c.y)<20||Math.hypot(a.x-QYC[0],a.z-QYC[1])>11)continue;u.subVectors(b,a);v.subVectors(c,a);u.cross(v);if(Math.abs(u.y)<u.length()*.3)continue;o.push(a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z)}const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(o,3));const t=new T.Mesh(q,new T.MeshBasicMaterial({side:T.DoubleSide}));t.updateMatrixWorld();return m.userData.top=t}\nfunction qyApex(){const m0=LMK.rumi&&LMK.rumi.m;if(!m0)return null;const m=qyTop(m0);")
s=s.replace("let b=null;m.updateMatrixWorld();for(let r=4;r<=8;r+=.25)","let b=null;for(let r=4;r<=8;r+=.25)",1)
open('/home/claude/game/game.js','w').write(s)
# do not hold the film more than 2.5 s waiting for the city round the perch
s=open('/home/claude/game/game.js').read()
r("if((qyReady()||m-QYS.tw>7)&&m>=19.15)","if((qyReady()||m-QYS.tw>2.5)&&m>=19.15)")
open('/home/claude/game/game.js','w').write(s)
s=open('/home/claude/game/game.js').read()
r("const qyChB=(x,z,y)=>","setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,rdAround,rdAt})},0);\nconst qyChB=(x,z,y)=>")
open('/home/claude/game/game.js','w').write(s)
