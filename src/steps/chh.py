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
# landmarks: the model itself becomes ground and walls for the bike: steps and platforms can be ridden up, walls stop you
s=open('/home/claude/game/game.js').read()
r("scene.add(m);LMK[L[0]].m=m}).catch(","scene.add(m);LMK[L[0]].m=m;try{lmMap(L[0],m)}catch(x){}}).catch(")
r("function ground(x,z){let y=0;const[i,j]=tij(x,z),t=TL[i+','+j];if(!t||t.none)return 0;","function ground(x,z,yb){if(yb!==undefined&&LMG.length){const q=lmGround(x,z,yb);if(q>.05)return Math.max(q,ground(x,z))}let y=0;const[i,j]=tij(x,z),t=TL[i+','+j];if(!t||t.none)return 0;")
s=s.replace("ground(P.x,P.z)","ground(P.x,P.z,P.y)")
r("function blocked(x,z,r,out){ // returns push vector list","function blocked(x,z,r,out){ // returns push vector list\n  if(PB&&LMG.length){for(let k=0;k<8;k++){const a=k*.785,dx=Math.sin(a)*r,dz=Math.cos(a)*r;if(lmWall(x+dx,z+dz,P.y))out.push([-Math.sin(a),-Math.cos(a),.12])}if(lmHas(x,z))return out}")
r("const qyChB=(x,z,y)=>","""const LMG=[];
/* each landmark read once into a grid: floors (up to 3 heights a cell) and wall spans (up to 3 a cell) */
function lmMap(k,m){if(m.userData.lg)return;m.userData.lg=1;const g=m.geometry,p=g.attributes.position,I=g.index?g.index.array:null,n=I?I.length:p.count,W=m.matrix.elements,S=.5;let a=1e9,b=1e9,c=-1e9,d=-1e9;const V=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),X=W[0]*x+W[4]*y+W[8]*z+W[12],Y=W[1]*x+W[5]*y+W[9]*z+W[13],Z=W[2]*x+W[6]*y+W[10]*z+W[14];V[i*3]=X;V[i*3+1]=Y;V[i*3+2]=Z;if(Y<14){a=Math.min(a,X);b=Math.min(b,Z);c=Math.max(c,X);d=Math.max(d,Z)}}
  a-=12;b-=12;c+=12;d+=12;const w=Math.ceil((c-a)/S)+1,h=Math.ceil((d-b)/S)+1;if(w*h>3e6||w<1||h<1)return;const F=new Float32Array(w*h*3).fill(-99),Wl=new Float32Array(w*h*6).fill(-99),cell=(x,z)=>{const i=Math.floor((x-a)/S),j=Math.floor((z-b)/S);return i<0||j<0||i>=w||j>=h?-1:j*w+i};
  const fput=(q,y)=>{const o=q*3;for(let e=0;e<3;e++){if(F[o+e]<-90){F[o+e]=y;return}if(Math.abs(F[o+e]-y)<.45){if(y>F[o+e])F[o+e]=y;return}}let lo=0;for(let e=1;e<3;e++)if(F[o+e]<F[o+lo])lo=e;if(y>F[o+lo])F[o+lo]=y};
  const wput=(q,l,u)=>{const o=q*6;for(let e=0;e<3;e++){const A=Wl[o+e*2],B=Wl[o+e*2+1];if(A<-90){Wl[o+e*2]=l;Wl[o+e*2+1]=u;return}if(l<=B+.15&&u>=A-.15){Wl[o+e*2]=Math.min(A,l);Wl[o+e*2+1]=Math.max(B,u);return}}Wl[o+4]=Math.min(Wl[o+4],l);Wl[o+5]=Math.max(Wl[o+5],u)};
  for(let t=0;t<n;t+=3){const A=(I?I[t]:t)*3,B=(I?I[t+1]:t+1)*3,C_=(I?I[t+2]:t+2)*3;const ax=V[A],ay=V[A+1],az=V[A+2],bx=V[B],by=V[B+1],bz=V[B+2],cx=V[C_],cy=V[C_+1],cz=V[C_+2];if(Math.min(ay,by,cy)>13)continue;
    const ux=bx-ax,uy=by-ay,uz=bz-az,vx=cx-ax,vy=cy-ay,vz=cz-az,nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx,nl=Math.hypot(nx,ny,nz)||1,up=Math.abs(ny)/nl;if(up>.35&&up<.7&&ny/nl<0)continue;
    const L=Math.max(Math.hypot(ux,uz),Math.hypot(vx,vz),Math.hypot(cx-bx,cz-bz),up<.4?Math.max(Math.abs(uy),Math.abs(vy)):0),q=Math.min(400,Math.max(1,Math.ceil(L/.3)));
    if(up>=.35){if(ny/nl<0)continue;for(let i=0;i<=q;i++)for(let j=0;j<=q-i;j++){const u=i/q,v=j/q,y=ay+uy*u+vy*v;if(y>12.5)continue;const c_=cell(ax+ux*u+vx*v,az+uz*u+vz*v);if(c_>=0)fput(c_,y)}}
    else{const M_=new Map();for(let i=0;i<=q;i++)for(let j=0;j<=q-i;j++){const u=i/q,v=j/q,y=ay+uy*u+vy*v,c_=cell(ax+ux*u+vx*v,az+uz*u+vz*v);if(c_<0)continue;const o=M_.get(c_);if(o){o[0]=Math.min(o[0],y);o[1]=Math.max(o[1],y)}else M_.set(c_,[y,y])}for(const[c_,o]of M_)wput(c_,o[0],o[1])}}
  const NR=new Uint8Array(w*h),T_=new Uint8Array(w*h);for(let q=0;q<w*h;q++)NR[q]=F[q*3]>-90||Wl[q*6]>-90?1:0;const R_=22;for(let j=0;j<h;j++){let last=-1e9;for(let i=0;i<w;i++){if(NR[j*w+i])last=i;if(i-last<=R_)T_[j*w+i]=1}last=1e9;for(let i=w-1;i>=0;i--){if(NR[j*w+i])last=i;if(last-i<=R_)T_[j*w+i]=1}}NR.fill(0);for(let i=0;i<w;i++){let last=-1e9;for(let j=0;j<h;j++){if(T_[j*w+i])last=j;if(j-last<=R_)NR[j*w+i]=1}last=1e9;for(let j=h-1;j>=0;j--){if(T_[j*w+i])last=j;if(last-j<=R_)NR[j*w+i]=1}}
  LMG.push({k,a,b,w,h,S,F,Wl,NR})}
function lmHas(x,z){const c=lmCell(x,z);if(!c)return false;const[G_,q]=c;return G_.NR[q]===1}
function lmCell(x,z){for(const G_ of LMG){const i=Math.floor((x-G_.a)/G_.S),j=Math.floor((z-G_.b)/G_.S);if(i>=0&&j>=0&&i<G_.w&&j<G_.h)return[G_,j*G_.w+i]}return null}
function lmGround(x,z,y){const c=lmCell(x,z);if(!c)return 0;const[G_,q]=c;let best=0;for(let e=0;e<3;e++){const f=G_.F[q*3+e];if(f>-90&&f<=y+1.65&&f>best)best=f}return best}
function lmWall(x,z,y){const c=lmCell(x,z);if(!c)return false;const[G_,q]=c;for(let e=0;e<3;e++){const l=G_.Wl[q*6+e*2],u=G_.Wl[q*6+e*2+1];if(l>-90&&l<y+1.5&&u>y+1.65)return true}return false}
const qyChB=(x,z,y)=>""")
open('/home/claude/game/game.js','w').write(s)
s=open('/home/claude/game/game.js').read()
r("setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,rdAround,rdAt})},0);","setTimeout(()=>{if(window.LR)Object.assign(window.LR,{brkBlast,rdAround,rdAt,LMG,lmGround,lmWall,blk:(x,z,y)=>{const o=P.y;P.y=y;PB=1;const r=blocked(x,z,.5,[]);PB=0;P.y=o;return r}})},0);")
open('/home/claude/game/game.js','w').write(s)
# no park trees on the Ghanta Ghar square, the tank, the Picture Gallery and Satkhanda
s=open('/home/claude/game/game.js').read()
r("for(const L of far)for(let i=L.length-1;i>=0;i--){const q=L[i][1];","for(const L of far)for(let i=L.length-1;i>=0;i--){const q=L[i][1];if(FCLR.some(c=>Math.hypot(q[1]-c[0],q[2]-c[1])<c[2])){L.splice(i,1);continue}")
r("const LMG=[];","const LMG=[],FCLR=[[-2184,-2323,64],[-2222.5,-2389.7,36],[-2238.5,-2417.4,26],[-2245.5,-2355.6,14]];")
open('/home/claude/game/game.js','w').write(s)
# ramps (road mounds and the big Rumi ramp) only in race mode
s=open('/home/claude/game/game.js').read()
r("function jumpFar(){const D=j=>Math.hypot(j.x-P.x,j.z-P.z)-(j.k?200:0);JH.L=JR.filter(j=>D(j)<330)","function jumpFar(){const D=j=>Math.hypot(j.x-P.x,j.z-P.z)-(j.k?200:0);JH.L=G.kind!=='race'?[]:JR.filter(j=>D(j)<330)")
r("for(const v of C.solid){if(PB&&(v.rm&&P.y>.35||","for(const v of C.solid){if(v.rm&&G.kind!=='race'||PB&&(v.rm&&P.y>.35||")
open('/home/claude/game/game.js','w').write(s)
