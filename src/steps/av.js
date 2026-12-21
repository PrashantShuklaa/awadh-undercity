/* ---- Apna Rider: your name, your rider, and what he wears: 15 shirts and jackets, 12 lowers, 12 topis, 8 chashmas, 8 gamchhas (cut from Ricky's own catalogue sheets) */
const AV=Object.assign({n:'',tp:-1,pt:-1,ht:-1,gl:-1,gm:-1},store.get('lr-av2')||{});AV.open=0;AV.ver=1;const AVD={};
function avSave(){try{if(MP.on)setTimeout(()=>mpSend({t:'me',n:AV.n,k:RD,av:mpAv()}),0)}catch(e){}store.set('lr-av2',{n:AV.n,tp:AV.tp,pt:AV.pt,ht:AV.ht,gl:AV.gl,gm:AV.gm});AV.ver++;avBtn()}
function avBtn(){const b=$('avb');if(b)b.querySelector('b').textContent=AV.n?AV.n:'Sajao ✨'}
function avLoad(){return AVD.p||(AVD.p=Promise.all([getJ('data/avcat.json'),img('data/avcloth.webp'),img('data/avacc.webp')]).then(([c,a,b])=>{AVD.c=c;const t=new T.Texture(a);t.flipY=false;t.encoding=T.sRGBEncoding;t.anisotropy=4;t.needsUpdate=true;AVD.t=t;AVD.acc=b;AV.ver++;return AVD}))}
/* where the head and the neck are on this rider's own body, read from the mesh */
function avMeasure(f){if(f.am)return f.am;const g=f.m.geometry,P=g.attributes.position.array,B=g.attributes.fb.array,W=g.attributes.fw.array,n=P.length/3,w=(i,k)=>(B[i*4]===k?W[i*4]:0)+(B[i*4+1]===k?W[i*4+1]:0)+(B[i*4+2]===k?W[i*4+2]:0)+(B[i*4+3]===k?W[i*4+3]:0);
  let x0=1e9,x1=-1e9,y1=-1e9,z0=1e9,z1=-1e9;for(let i=0;i<n;i++)if(w(i,2)>.8){const x=P[i*3],y=P[i*3+1],z=P[i*3+2];x0=Math.min(x0,x);x1=Math.max(x1,x);y1=Math.max(y1,y);z0=Math.min(z0,z);z1=Math.max(z1,z)}
  const cx=(x0+x1)/2,hw=(x1-x0)/2;const ey=f.eyH||f.J[2].y+(f.key==='hero'?.35:.40)*(y1-f.J[2].y);let ze=-1e9,zc=-1e9;const J2=f.J[2];for(let i=0;i<n;i++){const x=P[i*3]-cx,y=P[i*3+1],z=P[i*3+2];if(Math.abs(y-ey)<.018&&Math.abs(x)>.028&&Math.abs(x)<.065)ze=Math.max(ze,z);if(Math.abs(y-(J2.y-.16))<.03&&Math.abs(x)<.06&&w(i,1)>.5)zc=Math.max(zc,z)}
  if(ze<-1e8)ze=z1-.03;if(zc<-1e8)zc=J2.z+.11;return f.am={cx,hw,top:y1,cz:z0+(z1-z0)*.45,ey,ze:ze+.012,ny:J2.y,nz:J2.z,zc:zc+.01}}
/* a piece of the accessory sheet on a canvas of its own */
function avCut(x,y,w,h,W,H,rep){const k=document.createElement('canvas');k.width=W;k.height=H;k.getContext('2d').drawImage(AVD.acc,x,y,w,h,0,0,W,H);const t=new T.CanvasTexture(k);t.encoding=T.sRGBEncoding;t.anisotropy=4;if(rep)t.wrapS=t.wrapT=T.RepeatWrapping;return t}
function avBox(a,W,H,p){let cw,ch;if(a<1){cw=W-2*p;ch=Math.min(H-2*p,cw*a);cw=ch/a}else{ch=H-2*p;cw=ch/a;if(cw>W-2*p){cw=W-2*p;ch=cw*a}}return[(W-cw)/2,(H-ch)/2,cw,ch]}
/* topi shapes: radius (times the head) and height (metres above where it sits) from the brim up */
const AVH=[[[1,-.01],[1.02,.06],[.96,.075],[0,.08],'boat'],[[1,-.01],[1.02,.06],[.96,.075],[0,.08],'boat'],[[1,-.01],[1.03,.05],[.9,.08],[.5,.09],[0,.092]],[[1.05,-.02],[1.3,.04],[1.35,.08],[1.2,.13],[.7,.17],[0,.18]],[[1.04,-.02],[1.18,.05],[1.15,.1],[.9,.15],[.4,.18],[0,.19]],[[1.02,-.01],[1.04,.07],[.95,.085],[0,.09]],
  [[1,-.01],[1.15,.1],[1.05,.11],[0,.112]],[[1.55,-.02],[1.45,-.005],[1.08,.03],[1,.09],[.6,.105],[0,.11]],[[1.04,-.01],[1.02,.03],[.8,.08],[.4,.1],[0,.105],'brim'],[[1.04,-.02],[1.06,.04],[.95,.11],[.6,.16],[0,.175]],[[1.05,-.01],[1.25,.035],[1.15,.06],[.6,.075],[0,.078],'brim'],[[2.6,-.03],[2.4,-.02],[1.1,.02],[.75,.09],[.3,.13],[0,.14]]];
/* head band at height y0..y1 on the rest body: half width, half depth, centre */
function avBand(f,y0,y1){const g=f.m.geometry,P=g.attributes.position.array,B=g.attributes.fb.array,W=g.attributes.fw.array,n=P.length/3;let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;
  for(let i=0;i<n;i++){const y=P[i*3+1];if(y<y0||y>y1)continue;let w=0;for(let j=0;j<4;j++)if(B[i*4+j]===2)w+=W[i*4+j];if(w<.5)continue;const x=P[i*3],z=P[i*3+2];x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
  if(x0>1e8)return{cx:0,hw:.085,hd:.1,cz:f.J[2].z,zf:f.J[2].z+.1};return{cx:(x0+x1)/2,hw:(x1-x0)/2,hd:(z1-z0)/2,cz:(z0+z1)/2,zf:z1}}
function avFront(f,y0,cx){const g=f.m.geometry,P=g.attributes.position.array,B=g.attributes.fb.array,W=g.attributes.fw.array,n=P.length/3;let z=-9;for(let i=0;i<n;i++){if(Math.abs(P[i*3+1]-y0)>.04||Math.abs(P[i*3]-cx)>.05)continue;let w=0;for(let j=0;j<4;j++)if(B[i*4+j]===2)w+=W[i*4+j];if(w>.1)z=Math.max(z,P[i*3+2])}return z>-8?z:f.J[2].z+.12}
/* where a topi or gamchha sits: just above the eyebrows, wide enough for the head there */
function avSeat(f){if(f.as)return f.as;const a=avMeasure(f),b0=a.ey+(f.eyH?.04:.058),B=avBand(f,b0,b0+.035),T2=avBand(f,b0,9);return f.as={b0,cx:B.cx,R:Math.max(.083,B.hw*1.03),dz:Math.max(.9,Math.min(1.3,B.hd/B.hw)),cz:B.cz,top:a.top,hr:Math.max(T2.hw,T2.hd)}}
function avHat(i,a,h,f){const P=AVH[i],pts=P.filter(q=>Array.isArray(q)),tag=P.find(q=>typeof q==='string'),S=avSeat(f),R=S.R,b0=S.b0,ys=pts.map(q=>q[1]),yb=Math.min(...ys),yt=Math.max(...ys);
  const g=new T.LatheGeometry(pts.map(([r,y])=>new T.Vector2(r*R,y)),36,Math.PI,Math.PI*2),pos=g.attributes.position,uv=g.attributes.uv;for(let k=0;k<pos.count;k++){const x=pos.getX(k),z=pos.getZ(k),y=pos.getY(k);let q=(Math.atan2(x,z)/(2*Math.PI)+.5+1)%1;const u=q>=.25&&q<=.75?(q-.25)*2:q>.75?1-(q-.75)*2:1-(.25-q)*2;uv.setXY(k,u,(y-yb)/(yt-yb||1))}
  const r=AVD.c.hat[i],[bx,by,bw,bh]=avBox(r.a,256,256,4),cc=i%4,rr=Math.floor(i/4),t=avCut(cc*256+bx,rr*256+by,bw,bh,256,256),m=new T.MeshStandardMaterial({map:t,roughness:.85,side:T.DoubleSide,emissive:new T.Color(1,1,1),emissiveMap:t,emissiveIntensity:.18});t.flipY=true;
  const o=new T.Mesh(g,m);o.scale.set(tag==='boat'?.82:1,1,S.dz*(tag==='boat'?1.18:1));o.position.set(S.cx,b0,S.cz);h.add(o);
  if(tag==='brim'){const br=new T.Mesh(new T.CylinderGeometry(R*.95,R*.95,.008,24,1,false,-Math.PI/2,Math.PI),m);br.position.set(S.cx,b0+.004,S.cz+R*S.dz*.55);br.scale.set(.95,1,i===10?.55:.9);br.rotation.x=.14;h.add(br)}
  return Math.max(.05,yt)}
/* chashma: sits on the nose bridge, as wide as the face at the eyes */
function avGlass(i,a,h,f){const r=AVD.c.gl[i],[bx,by,bw,bh]=avBox(r.a,256,128,2),cc=i%4,rr=Math.floor(i/4),E=avBand(f,a.ey-.015,a.ey+.015),N={zf:Math.max(avFront(f,a.ey,E.cx),a.ze-.012)},W=Math.max(.118,Math.min(.145,E.hw*2*1.02)),H=W*r.a,ze=N.zf;
  const t=avCut(cc*256+bx,768+rr*128+by,bw,bh,256,Math.round(256*r.a)),g=new T.PlaneGeometry(W,H,12,1),p=g.attributes.position;for(let k=0;k<p.count;k++){const x=p.getX(k);p.setZ(k,-x*x*2.2)}
  t.flipY=true;const m=new T.MeshStandardMaterial({map:t,transparent:true,alphaTest:.35,roughness:.15,metalness:.4,side:T.DoubleSide,emissive:new T.Color(1,1,1),emissiveMap:t,emissiveIntensity:.12}),o=new T.Mesh(g,m);o.position.set(E.cx,a.ey+.004,ze-.004);h.add(o);
  const fr=new T.MeshStandardMaterial({color:0x151515,roughness:.4,metalness:.5}),L=Math.max(.06,ze-.012-(E.cz-.01));for(const s of[-1,1]){const x=E.cx+s*(W/2-.003),tp=new T.Mesh(new T.BoxGeometry(.004,.005,L),fr);tp.position.set(x,a.ey+.008,ze-.012-L/2);h.add(tp)}}
/* gamchha tied on the head the village way: a loose cap, a twisted band at the brow, a knot at the side and the end hanging to the shoulder */
function avGam(i,a,h,f){const S=avSeat(f),t=avCut(i*128,1024,128,128,128,128,1);t.flipY=true;t.repeat.set(3,2);
  const M=tt=>new T.MeshStandardMaterial({map:tt,emissiveMap:tt,emissive:new T.Color(1,1,1),emissiveIntensity:.22,roughness:.95,side:T.DoubleSide}),m=M(t),R=S.R,Hc=.09;
  const pr=[[.99,-.012],[1.04,.012],[1.0,.03],[1.05,.05],[.98,.068],[.8,.085],[.45,.096],[0,.098]],wg=new T.LatheGeometry(pr.map(([r,y])=>new T.Vector2(r*R,y)),40),wp=wg.attributes.position;
  for(let k=0;k<wp.count;k++){const x=wp.getX(k),y=wp.getY(k),z=wp.getZ(k),an=Math.atan2(x,z),tw=1+.03*Math.sin(an*9+y*90);wp.setXYZ(k,x*tw,y+.012*Math.sin(an)*(y<.07?1:0),z*tw)}wg.computeVertexNormals();
  const wr=new T.Mesh(wg,m);wr.scale.set(1,1,S.dz);wr.position.set(S.cx,S.b0,S.cz);h.add(wr);
  const kx=S.cx-R*1.0,kn=new T.Mesh(new T.SphereGeometry(.028,12,8),m);kn.scale.set(.8,1,1.2);kn.position.set(kx,S.b0+.03,S.cz-.01);h.add(kn);
  const t2=t.clone();t2.repeat.set(1,2.5);t2.needsUpdate=true,L=.30,tg=new T.PlaneGeometry(.075,L,1,10),tp=tg.attributes.position;
  for(let k=0;k<tp.count;k++){const y=tp.getY(k),q=(L/2-y)/L;tp.setXYZ(k,tp.getX(k)*(1+q*.5),y,-.02*Math.sin(q*3)-q*q*.04)}tg.computeVertexNormals();
  const tl=new T.Mesh(tg,M(t2));tl.rotation.y=-Math.PI/2+.25;tl.rotation.z=-.12;tl.position.set(kx-.012,S.b0+.03-L/2,S.cz-.025);h.add(tl);return Hc}
/* the things he wears, built for this body. head: moves with the head bone, neck: with the chest */
function avBuild(f){const A=f.rav||AV;if(f.av){f.root.remove(f.av.h,f.av.k);for(const o of[f.av.h,f.av.k])o.traverse(q=>{if(q.geometry)q.geometry.dispose();if(q.material){if(q.material.map)q.material.map.dispose();q.material.dispose()}})}
  const a=avMeasure(f),h=new T.Group(),k=new T.Group();h.matrixAutoUpdate=k.matrixAutoUpdate=false;f.av={h,k,v:A.ver};
  f.av.hc=0;if(AVD.c){if(A.ht>=0)f.av.hc=avHat(A.ht,a,h,f);else if(A.gm>=0)f.av.hc=avGam(A.gm,a,h,f);if(A.gl>=0)avGlass(A.gl,a,h,f)}
  f.root.add(h,k)}
/* battle riders: no helmet. the helmet shell is pulled in onto the head and coloured as hair, the forehead as skin; a choti or juda for the ladies */
const AVHR={didi:[[.085,.06,.05],'short'],aunty:[[.08,.06,.05],'short'],uncle:[[.2,.19,.18],'short'],jacket:[[.075,.06,.05],'short']};
function avHair(f){const g=f.m.geometry,n=g.attributes.position.count;if(!g.attributes.hm)g.setAttribute('hm',new T.BufferAttribute(new Float32Array(n),1));const H=AVHR[f.key];f.un.uHr.value.set(...(H?H[0]:[.04,.035,.03]));if(!H)return;
  const P=g.attributes.position.array,Nn=g.attributes.normal,B=g.attributes.fb.array,W=g.attributes.fw.array,HM=g.attributes.hm.array,J2=f.J[2],hw=i=>{let w=0;for(let j=0;j<4;j++)if(B[i*4+j]===2)w+=W[i*4+j]/255;return w};
  const hd=[];for(let i=0;i<n;i++)if(hw(i)>.5)hd.push(i);let top=-9;for(const i of hd)top=Math.max(top,P[i*3+1]);
  /* the helmet is a ball: fit it to the top of the head, then every point on its shell is helmet */
  const M=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],V=[0,0,0,0];for(const i of hd){const x=P[i*3],y=P[i*3+1],z=P[i*3+2];if(y<top-.09)continue;const r=[2*x,2*y,2*z,1],bb=x*x+y*y+z*z;for(let p=0;p<4;p++){V[p]+=r[p]*bb;for(let q=0;q<4;q++)M[p][q]+=r[p]*r[q]}}
  for(let p=0;p<4;p++){let m=p;for(let q=p+1;q<4;q++)if(Math.abs(M[q][p])>Math.abs(M[m][p]))m=q;[M[p],M[m]]=[M[m],M[p]];[V[p],V[m]]=[V[m],V[p]];for(let q=0;q<4;q++)if(q!==p){const k=M[q][p]/M[p][p];for(let c=0;c<4;c++)M[q][c]-=k*M[p][c];V[q]-=k*V[p]}}
  const C=[V[0]/M[0][0],V[1]/M[1][1],V[2]/M[2][2]],R=Math.sqrt(V[3]/M[3][3]+C[0]*C[0]+C[1]*C[1]+C[2]*C[2]);
  /* colours: the helmet's own colour from its crown; on the front, only that colour counts as helmet so the face stays */
  let D=null,CW=1,CH=1;const U=g.attributes.uv2x.array;try{const im=f.un.uy.value.image,cv=document.createElement('canvas');CW=cv.width=im.width;CH=cv.height=im.height;const x=cv.getContext('2d');x.drawImage(im,0,0);D=x.getImageData(0,0,CW,CH).data}catch(e){}
  const px=i=>{if(!D)return[0,0,0];const a=Math.min(CW-1,Math.max(0,U[i*2]*CW|0)),b=Math.min(CH-1,Math.max(0,U[i*2+1]*CH|0)),o=(b*CW+a)*4;return[D[o],D[o+1],D[o+2]]};
  let hc=[0,0,0],hn=0;for(const i of hd)if(P[i*3+1]>top-.05){const c=px(i);hc[0]+=c[0];hc[1]+=c[1];hc[2]+=c[2];hn++}hc=hc.map(v=>v/Math.max(1,hn));
  const hel=[];let rim=9;for(const i of hd){const x=P[i*3],y=P[i*3+1],z=P[i*3+2],d=Math.hypot(x-C[0],y-C[1],z-C[2]);if(!(d>R-.018&&y>C[1]-(z<C[2]-.02?.8:.6)*R))continue;
    const fr=(z-C[2])/R;if(D&&fr>.35&&y<C[1]+.45*R){const c=px(i),dc=Math.hypot(c[0]-hc[0],c[1]-hc[1],c[2]-hc[2]);if(dc>75)continue}hel.push(i);rim=Math.min(rim,y)}
  {let rf=9;for(const i of hel){if(P[i*3+2]>C[2]+.5*R&&Math.abs(P[i*3]-C[0])<.045)rf=Math.min(rf,P[i*3+1])}let nz=-9,ny=0;for(let i=0;i<n;i++){if(hw(i)<.1||HM[i])continue;const x=P[i*3],y=P[i*3+1],z=P[i*3+2];if(Math.abs(x-C[0])<.025&&y>J2.y+.04&&y<Math.min(J2.y+.15,rf-.06)&&z>nz){nz=z;ny=y}}const EY={didi:.112,aunty:.132,uncle:.125,jacket:.171};f.eyH=EY[f.key]!=null?J2.y+EY[f.key]:nz>-8?ny+.036:Math.min(J2.y+.145,Math.max(J2.y+.105,rf-.028))}
  /* pulled in onto the skull: more at the crown, the rim stays where the hair line is */
  for(const i of hel){const x=P[i*3],y=P[i*3+1],z=P[i*3+2],t0=Math.min(1,Math.max(0,(y-(C[1]-.25*R))/(top-(C[1]-.25*R)))),t=t0*t0*(3-2*t0),k=1-.42*t;P[i*3]=C[0]+(x-C[0])*k;P[i*3+1]=C[1]-.03*t+(y-C[1])*k;P[i*3+2]=C[2]-.008*t+(z-C[2])*k;
    const dx=x-C[0],dy=y-C[1],dz=z-C[2],l=Math.hypot(dx,dy,dz)||1;Nn.setXYZ(i,dx/l,dy/l,dz/l);HM[i]=1}
  /* helmet trim, padding and ear flaps that are not the face's colour: hair too */
  let sk=[0,0,0],sn=0;for(const i of hd){if(HM[i])continue;const y=P[i*3+1],z=P[i*3+2];if(z>C[2]+.5*R&&y>C[1]-.95*R&&y<C[1]-.55*R&&Math.abs(P[i*3]-C[0])<.05){const c=px(i);sk[0]+=c[0];sk[1]+=c[1];sk[2]+=c[2];sn++}}sk=sk.map(v=>v/Math.max(1,sn));
  const hd2=[];for(let i=0;i<n;i++)if(hw(i)>.12)hd2.push(i);for(const i of hd2){if(HM[i])continue;const x=P[i*3],y=P[i*3+1],z=P[i*3+2];if(y<C[1]-1.05*R)continue;const ctr=Math.abs(x-C[0])<.06&&z>C[2]+.3*R&&y<C[1]+.3*R;if(ctr)continue;const c=px(i),ds=Math.hypot(c[0]-sk[0],c[1]-sk[1],c[2]-sk[2]);const dh=Math.hypot(c[0]-hc[0],c[1]-hc[1],c[2]-hc[2]);if(ds>70||dh<ds*.8||(Math.abs(x-C[0])>.075&&z<C[2]+.01))HM[i]=1}
  g.attributes.position.needsUpdate=Nn.needsUpdate=g.attributes.hm.needsUpdate=true;g.computeBoundingSphere();f.am=null;f.as=null;
  f.un.uHc2.value.set(C[2],0,0,0);const rz=R*.74,Cb=[C[0],C[1]-.02,C[2]-.008];
  if(H[1]!=='short'){const k=document.createElement('canvas');k.width=64;k.height=128;const x=k.getContext('2d'),[r,gg,b]=H[0].map(v=>v*255|0);x.fillStyle=`rgb(${r},${gg},${b})`;x.fillRect(0,0,64,128);for(let j=0;j<90;j++){x.strokeStyle=`rgba(255,255,255,${.04+Math.random()*.06})`;x.beginPath();const xx=Math.random()*64;x.moveTo(xx,0);x.lineTo(xx+Math.random()*6-3,128);x.stroke()}
    const t=new T.CanvasTexture(k),m=new T.MeshStandardMaterial({map:t,roughness:.6}),G=new T.Group();G.matrixAutoUpdate=false;
    if(H[1]==='juda'){const o=new T.Mesh(new T.SphereGeometry(.05,16,12),m);o.scale.set(1,.85,.8);o.position.set(0,Cb[1]-.03,Cb[2]-rz-.02);G.add(o)}
    else{const o=new T.Mesh(new T.SphereGeometry(.032,12,10),m);o.position.set(0,Cb[1]-.02,Cb[2]-rz-.005);G.add(o);const c2=new T.Mesh(new T.CylinderGeometry(.022,.008,.24,10),m);c2.position.set(0,Cb[1]-.15,Cb[2]-rz-.02);c2.rotation.x=.12;G.add(c2)}
    f.hx=G;f.root.add(G)}}
/* the shader's measure of this body: hips, neck, shoulders, wrists, hip joints, ankles */
function avRig(f){if(f.ar)return f.ar;const J=f.J;return f.ar=[new T.Vector4(J[0].y,J[2].y,J[3].x,J[3].y),new T.Vector4(J[5].x,J[5].y,J[9].x,J[11].y),new T.Vector4(J[11].x,0,0,0)]}
function avRect(kind,i,v){const A=AVD.c.A,[AW,AH,TW,TH,PW,PH,oy]=A;if(kind==='t'){const j=2*i+v,r=Math.floor(j/6),c=j%6;return[c*TW/AW,r*TH/AH,TW/AW,TH/AH]}const j=2*i+v,r=Math.floor(j/8),c=j%8;return[c*PW/AW,(oy+r*PH)/AH,PW/AW,PH/AH]}
/* every frame for each fighter: only the player wears his own things, and only the player's clothes take his colour */
function avPose(f){const A=f.rav||AV,me=f===TN.me||f===AV.pf||!!f.rav,u=f.un;if(f.hx){f.hx.matrix.copy(f.K[2]);f.hx.matrixWorldNeedsUpdate=true}if(u.uHc)u.uHc.value.y=0;if(!me){if(f.av)f.av.h.visible=f.av.k.visible=false;if(u.uTs)u.uTs.value.y=0,u.uPs.value.y=0;return}
  if(!AVD.c){avLoad();return}if(!f.av||f.av.v!==A.ver)avBuild(f);f.av.h.visible=f.av.k.visible=true;f.av.h.matrix.copy(f.K[2]);f.av.k.matrix.copy(f.K[1]);f.av.h.matrixWorldNeedsUpdate=f.av.k.matrixWorldNeedsUpdate=true;if(f.av.hc&&u.uHc){const S=avSeat(f),hh=S.top-S.b0;u.uHc.value.set(S.b0,Math.min(1,f.av.hc*.82/Math.max(.01,hh)),S.cx,Math.min(1,S.R*.94/Math.max(.01,S.hr)));u.uHc2.value.set(S.cz,0,0,0);if(f.hx)f.hx.visible=false}else if(f.hx)f.hx.visible=true;
  if(!u.uTs)return;const C=AVD.c,R=avRig(f);u.uRg.value.copy(R[0]);u.uRg2.value.copy(R[1]);u.uRg3.value.copy(R[2]);u.uGt.value=AVD.t;const sk=C.skin[f.key]||[.74,.53,.42];u.uSk.value.set(sk[0],sk[1],sk[2]).convertSRGBToLinear();
  if(A.tp>=0){const g=C.top[A.tp];u.uTf.value.set(...avRect('t',A.tp,0));u.uTb.value.set(...avRect('t',A.tp,1));u.uTc.value.set(g.v[0][0],g.v[0][1],g.v[1][0],g.v[1][1]);u.uTs.value.set(g.s,1,0,0)}else u.uTs.value.y=0;
  if(A.pt>=0){const g=C.pant[A.pt];u.uPf.value.set(...avRect('p',A.pt,0));u.uPb.value.set(...avRect('p',A.pt,1));u.uPc.value.set(g.v[0][0],g.v[0][1],g.v[1][0],g.v[1][1]);u.uPs.value.set(0,1,0,0)}else u.uPs.value.y=0}
/* the sheet, with the rider turning slowly in a window of its own */
const AVP={s:new T.Scene(),c:new T.PerspectiveCamera(30,.75,.05,30),a:0,auto:1,z:1,el:0};{const L=new T.DirectionalLight(0xfff0dc,2.2);L.position.set(1.5,3,2.5);AVP.s.add(L,new T.HemisphereLight(0xdfe9f5,0x6d5f4c,1.0))}
async function avPrev(){const k=RD;if(!AV.pv||AV.pv.key!==k){const f=AV.pc&&AV.pc[k]||await tnMake(k);(AV.pc=AV.pc||{})[k]=f;if(AV.pv&&AV.pv!==f)AVP.s.remove(AV.pv.root);f.root.matrix.identity();f.root.visible=true;for(const s of f.sw)s.visible=false;if(f.tag)f.tag.visible=false;AVP.s.add(f.root);AV.pv=f}AV.pf=AV.pv}
function avDraw(){const f=AV.pv,e=$('avpv');if(!f||!e)return;const r=e.getBoundingClientRect();if(r.width<10)return;const pr=Math.min(2,devicePixelRatio||1),W=Math.round(r.width*pr),Hh=Math.round(r.height*pr);if(e.width!==W||e.height!==Hh){e.width=W;e.height=Hh}if(AVP.auto)AVP.a+=.012;
  avPose(f);AVP.s.environment=scene.environment;const H=(f.am?f.am.top:f.J[2].y+.3)+.12;AVP.c.aspect=r.width/r.height;AVP.c.fov=26;AVP.c.updateProjectionMatrix();const z=AVP.z,D=(H*2.05+.6)/z,ty=lerp(H*.5,H-.22,clamp((z-1)/1.6,0,1)),cy=ty+D*Math.sin(AVP.el)+H*.12/z;AVP.c.position.set(Math.sin(AVP.a)*D*Math.cos(AVP.el),cy,Math.cos(AVP.a)*D*Math.cos(AVP.el));AVP.c.lookAt(0,ty,0);
  const cv=ren.domElement,w=Math.min(W,cv.width),h=Math.min(Hh,cv.height),cc=ren.getClearColor(new T.Color()),ca=ren.getClearAlpha(),vp=new T.Vector4();ren.getViewport(vp);ren.setRenderTarget(null);ren.setScissorTest(true);ren.setScissor(0,0,w/ren.getPixelRatio(),h/ren.getPixelRatio());ren.setViewport(0,0,w/ren.getPixelRatio(),h/ren.getPixelRatio());ren.setClearColor(0x2a2230,1);ren.clear();ren.render(AVP.s,AVP.c);
  const x=e.getContext('2d');x.clearRect(0,0,W,Hh);x.drawImage(cv,0,cv.height-h,w,h,0,0,W,Hh);ren.setScissorTest(false);ren.setViewport(vp);ren.setClearColor(cc,ca)}
function avOpen(){avLoad();AV.open=1;AVP.auto=1;AVP.z=1;AVP.el=0;$('avsp').textContent='⏸';$('avs').hidden=false;avUI();avPrev().catch(()=>{})}
function avClose(){AV.open=0;$('avs').hidden=true;AV.pf=null;avSave()}
function avUI(){$('avn').value=AV.n;const R=$('avr');R.innerHTML=Object.entries(RIDERS).map(([k,n])=>`<button data-k="${k}" aria-pressed="${k===RD}">${n}</button>`).join('');
  avLoad().then(()=>{const C=AVD.c,th=(n)=>`background-position:${-(n%11)*64}px ${-Math.floor(n/11)*64}px`;let o=0;
    for(const[id,key,list,none]of[['avj','tp',C.top,'Asli'],['avs2','pt',C.pant,'Asli'],['avt','ht',C.hat,'Nahi'],['avc','gl',C.gl,'Nahi'],['avg','gm',C.gm,'Nahi']]){const E=$(id),base=o;o+=list.length;
      E.innerHTML=`<button class="no" data-i="-1" aria-pressed="${AV[key]<0}">${none}</button>`+list.map((g,i)=>`<button class="th" data-i="${i}" aria-pressed="${AV[key]===i}" aria-label="${g.n}" title="${g.n}"><i style="${th(base+i)}"></i></button>`).join('');
      E.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;sfx('menu',.6);AV[key]=+b.dataset.i;AV.ver++;for(const q of E.children)q.setAttribute('aria-pressed',q===b);if(AV[key]>=0&&(key==='ht'||key==='gm')){const o=key==='ht'?'gm':'ht';if(AV[o]>=0){AV[o]=-1;for(const q of $(o==='ht'?'avt':'avg').children)q.setAttribute('aria-pressed',q.dataset.i==='-1')}}trk('av_'+key)}}}).catch(()=>{});
  R.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;sfx('menu',.6);const k=b.dataset.k;for(const q of R.children)q.setAttribute('aria-pressed',q===b);const s=$('rider');s.value=k;s.dispatchEvent(new Event('change'));RD=k;avPrev().catch(()=>{})}}
setTimeout(()=>{const C=$('avpv'),P=new Map();let d0=0,z0=1;C.addEventListener('pointerdown',e=>{C.setPointerCapture(e.pointerId);P.set(e.pointerId,[e.clientX,e.clientY]);AVP.auto=0;if(P.size===2){const[a,b]=[...P.values()];d0=Math.hypot(a[0]-b[0],a[1]-b[1]);z0=AVP.z}});
  C.addEventListener('pointermove',e=>{const q=P.get(e.pointerId);if(!q)return;if(P.size===1){AVP.a-=(e.clientX-q[0])*.012;AVP.el=clamp(AVP.el+(e.clientY-q[1])*.006,-.35,.7)}P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size===2&&d0){const[a,b]=[...P.values()];AVP.z=clamp(z0*Math.hypot(a[0]-b[0],a[1]-b[1])/d0,1,3.2)}});
  const up=e=>{P.delete(e.pointerId);if(P.size<2)d0=0};C.addEventListener('pointerup',up);C.addEventListener('pointercancel',up);
  C.addEventListener('wheel',e=>{e.preventDefault();AVP.auto=0;AVP.z=clamp(AVP.z*Math.exp(-e.deltaY*.0015),1,3.2)},{passive:false});
  C.addEventListener('dblclick',()=>{AVP.auto=1;AVP.z=1;AVP.el=0});for(const[id,f]of[['avzi',1.35],['avzo',1/1.35]])$(id).addEventListener('click',()=>{sfx('menu',.5);AVP.auto=0;AVP.z=clamp(AVP.z*f,1,3.2)});$('avsp').addEventListener('click',()=>{sfx('menu',.5);AVP.auto=!AVP.auto;$('avsp').textContent=AVP.auto?'⏸':'⟳'});},0);
setTimeout(()=>{avBtn();$('avb').addEventListener('click',()=>{audioOn();sfx('menu');avOpen()});$('avok').addEventListener('click',()=>{sfx('menu');avClose()});$('avs').addEventListener('click',e=>{if(e.target.id==='avs')avClose()});
  $('avn').addEventListener('input',()=>{AV.n=$('avn').value.replace(/[<>&"]/g,'').slice(0,12)});Object.assign(window.LR,{AV,AVP,AVD,avOpen,avClose})},0);
