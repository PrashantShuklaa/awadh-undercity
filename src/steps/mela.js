/* ================= Awadh Mela: a night fair on the open ground by the big road in the west (Smriti Upvan style). Giant wheel, the peacock boat
   swing, a carousel, a lit gate, rows of handicraft stalls and food carts from Ricky's pictures, bulbs everywhere and a crowd.
   Chor Pakdo: inside the fair a thief snatches a purse and runs on an old bike; stay close to him for 5 seconds and he is caught.
   Sounds: mela crowd (freesound_community, dkfilms) and "chor chor" (arunangshubanerjee), Pixabay Content License. ================= */
const MLA={x:-2250.4,z:806.7,a:.349,W:170,H:100,g:null,bd:0,J:null,mat:null,on:0,vis:0,P:[],amb:[],k:1,t:0,
  ms:'',th:null,nx:7,ring:0,st:0,far:0,n:Number(store.get('lr-chor'))||0,pt:null};
const mlW=(u,v)=>[MLA.x+u*Math.cos(MLA.a)-v*Math.sin(MLA.a),MLA.z+u*Math.sin(MLA.a)+v*Math.cos(MLA.a)];
const mlL=(x,z)=>{const dx=x-MLA.x,dz=z-MLA.z,c=Math.cos(MLA.a),s=Math.sin(MLA.a);return[dx*c+dz*s,-dx*s+dz*c]};
const mlHd=a=>a-MLA.a; // a heading measured in the fair's own frame -> world heading
const mlIn=(x,z,m=0)=>{const q=mlL(x,z);return Math.abs(q[0])<MLA.W/2+m&&Math.abs(q[1])<MLA.H/2+m};
/* one mesh out of many boxes, beams and picture cards */
class MLB{constructor(){this.p=[];this.n=[];this.u=[];this.c=[];this.i=[]}
  q(a,b,c,d,n,uv,col){const k=this.p.length/3;for(const v of[a,b,c,d]){this.p.push(v[0],v[1],v[2]);this.n.push(n[0],n[1],n[2]);this.c.push(col[0],col[1],col[2])}this.u.push(...uv);this.i.push(k,k+1,k+2,k,k+2,k+3)}
  box(M,sx,sy,sz,col){const h=[sx/2,sy/2,sz/2],V=(x,y,z)=>new T.Vector3(x*h[0],y*h[1],z*h[2]).applyMatrix4(M).toArray(),N=(x,y,z)=>new T.Vector3(x,y,z).transformDirection(M).toArray(),F=[[[1,-1,-1],[1,1,-1],[1,1,1],[1,-1,1],[1,0,0]],[[-1,-1,1],[-1,1,1],[-1,1,-1],[-1,-1,-1],[-1,0,0]],[[-1,1,-1],[-1,1,1],[1,1,1],[1,1,-1],[0,1,0]],[[-1,-1,1],[-1,-1,-1],[1,-1,-1],[1,-1,1],[0,-1,0]],[[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1],[0,0,1]],[[1,-1,-1],[-1,-1,-1],[-1,1,-1],[1,1,-1],[0,0,-1]]];
    for(const f of F)this.q(V(...f[0]),V(...f[1]),V(...f[2]),V(...f[3]),N(...f[4]),[0,0,0,0,0,0,0,0],col)}
  bx(x,y,z,sx,sy,sz,col,ry=0){this.box(new T.Matrix4().makeRotationY(ry).setPosition(x,y,z),sx,sy,sz,col)}
  beam(a,b,w,col){const A=new T.Vector3(...a),B=new T.Vector3(...b),d=B.clone().sub(A),L=d.length(),M=new T.Matrix4(),q=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());M.compose(A.clone().add(B).multiplyScalar(.5),q,new T.Vector3(1,1,1));this.box(M,w,L,w,col)}
  // a picture card: centre bottom (x,y,z), facing heading ry, width w; r = atlas rect; back = the mirrored picture on the other side
  card(x,y,z,ry,w,r,back=1,col=[1,1,1]){const h=w/r[4],s=Math.sin(ry),c=Math.cos(ry),R=[c*w/2,0,-s*w/2],P=(a,b,o=0)=>[x+R[0]*a+s*o,y+b,z+R[2]*a+c*o],u0=r[0],v0=r[1],u1=r[0]+r[2],v1=r[1]+r[3];
    this.q(P(-1,0),P(1,0),P(1,h),P(-1,h),[s,0,c],[u0,v1,u1,v1,u1,v0,u0,v0],col);if(back)this.q(P(1,0,-.02),P(-1,0,-.02),P(-1,h,-.02),P(1,h,-.02),[-s,0,-c],[u0,v1,u1,v1,u1,v0,u0,v0],col.map(v=>v*.8));return h}
  geo(){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(this.n,3));g.setAttribute('uv',new T.Float32BufferAttribute(this.u,2));g.setAttribute('color',new T.Float32BufferAttribute(this.c,3));g.setIndex(this.i);return g}
  mesh(m){const o=new T.Mesh(this.geo(),m);o.castShadow=o.receiveShadow=true;return o}}
const MLHX=c=>{const o=new T.Color(c);return[o.r,o.g,o.b]};
/* bulbs: points that glow and chase */
function mlPts(L){const n=L.length,P=new Float32Array(n*3),C=new Float32Array(n*4);L.forEach((q,i)=>{P.set([q[0],q[1],q[2]],i*3);C.set([q[3],q[4],q[5],q[6]],i*4)});const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('c',new T.BufferAttribute(C,4));
  const m=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{t:MLA.U.t,k:MLA.U.k,s:MLA.U.s},vertexShader:'attribute vec4 c;uniform float t,k,s;varying vec3 v;void main(){vec4 p=modelViewMatrix*vec4(position,1.);float d=-p.z,f=fract(c.a);float b=c.a<1.?1.:c.a<2.?.55+.45*sin(t*5.-f*40.):c.a<3.?step(.5,fract(t*1.3+f*3.)):.6+.4*sin(t*2.3+f*20.);v=c.rgb*b*k;gl_PointSize=clamp(s*.17/max(d,.5),1.5,30.);gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 v;void main(){vec2 q=gl_PointCoord-.5;float r=dot(q,q)*4.;float a=exp(-r*3.2)+.6*exp(-r*14.);gl_FragColor=vec4(v*a,1.);}'});
  const o=new T.Points(g,m);o.frustumCulled=false;o.renderOrder=4;return o}
const MLCOL=[[1,.82,.45],[1,.3,.3],[.35,.75,1],[.4,1,.45],[1,.45,.9],[1,.95,.3]];
/* the fair is put together the first time you come within 600 m */
function mlBuild(){if(MLA.bd)return;MLA.bd=1;MLA.U={t:{value:0},k:{value:1},s:{value:ren.domElement.height}};
  Promise.all([getJ('data/mela.json'),img('data/mela.webp')]).then(([J,im])=>{MLA.J=J;const t=new T.Texture(im);t.flipY=false;t.encoding=T.sRGBEncoding;t.anisotropy=coarse?4:8;t.needsUpdate=true;
    const card=MLA.mat=new T.MeshStandardMaterial({map:t,alphaTest:.45,side:T.FrontSide,roughness:.85,vertexColors:true,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.5}),solid=MLA.sm=new T.MeshStandardMaterial({vertexColors:true,roughness:.7,metalness:.15,emissive:0x000000});
    const G0=MLA.g=new T.Group();G0.position.set(MLA.x,0,MLA.z);G0.rotation.y=-MLA.a;scene.add(G0);const B=new MLB(),S=new MLB(),L=[];
    const sol=(u,v,w,d,ry=0,ht=0)=>{const c=Math.cos(ry),s=Math.sin(ry),o=[];for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const lu=u+a*w/2*c+b*d/2*s,lv=v-a*w/2*s+b*d/2*c;o.push(...mlW(lu,lv))}if(ht)o.ht=ht;C.solid.push(o)};
    // the ground of the fair: trodden earth, a little lighter along the lanes
    {const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#5a4632';x.fillRect(0,0,512,512);for(let i=0;i<5200;i++){x.fillStyle=`rgba(${pick([40,70,95,120])},${pick([30,55,70,90])},${pick([20,35,45])},${rr(.05,.25)})`;const r=rr(1,7);x.beginPath();x.arc(rr(0,512),rr(0,512),r,0,7);x.fill()}
      const tx=new T.CanvasTexture(c);tx.wrapS=tx.wrapT=T.RepeatWrapping;tx.repeat.set(14,9);tx.encoding=T.sRGBEncoding;const gm=new T.Mesh(new T.PlaneGeometry(MLA.W+6,MLA.H+6).rotateX(-Math.PI/2),new T.MeshStandardMaterial({map:tx,roughness:1,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1}));gm.position.y=.035;gm.receiveShadow=true;G0.add(gm)}
    // stalls along the two lanes, carts round three little squares
    const STK=['st0','st1','st2','st3'],CTK=['ct0','ct1','ct2','ct3','ct4'],red=MLHX(0x5a1414),brown=MLHX(0x4a3020);let si=0;MLA.SP=[];
    const stall=(u,v,ry,k)=>{const r=J[k],w=k[0]==='s'?6.2:k==='ct0'?3.9:2.9,h=w/r[4],s=Math.sin(ry),c=Math.cos(ry);B.card(u,0,v,ry,w,r,1);S.bx(u-s*1.35,h*.31,v-c*1.35,w*.86,h*.62,2.4,k[0]==='s'?red:brown,ry);sol(u-s*1.1,v-c*1.1,w*.9,2.6,ry,h*.62);MLA.SP.push([u+s*2.2,v+c*2.2,ry+Math.PI]);
      for(let i=0;i<5;i++)L.push([u+Math.cos(ry)*(i/2-1)*w*.4+s*.4,h*.93,v-Math.sin(ry)*(i/2-1)*w*.4+c*.4,...MLCOL[0],1.5+i*.13])};
    for(const v of[36,28,20,12,-12,-20,-28,-36])for(const q of[-1,1])stall(q*8.6,v,q<0?Math.PI/2:-Math.PI/2,(si++)%7<4?STK[si%4]:CTK[si%5]);
    for(const u of[-46,-38,-30,-22,-14,14,22,30,38,46])for(const q of[-1,1])stall(u,q*8.6,q<0?0:Math.PI,(si++)%6<4?STK[si%4]:CTK[si%5]);
    for(const[cu,cv]of[[36,24],[-36,24],[36,-24]])for(let i=0;i<6;i++){const a=i/6*Math.PI*2+.3,u=cu+Math.sin(a)*9,v=cv+Math.cos(a)*9;stall(u,v,a+Math.PI,CTK[(i+si++)%5])}
    // bamboo fence round it, open at the gate and at the three other sides
    const bam=MLHX(0xb08a4a),hw=MLA.W/2,hh=MLA.H/2,fence=(a,b,c,d)=>{const len=Math.hypot(c-a,d-b),n=Math.ceil(len/3);for(let i=0;i<=n;i++){const u=lerp(a,c,i/n),v=lerp(b,d,i/n);S.bx(u,.7,v,.14,1.4,.14,bam)}S.beam([a,.55,b],[c,.55,d],.1,bam);S.beam([a,1.15,b],[c,1.15,d],.1,bam);const ry=Math.atan2(c-a,d-b);sol((a+c)/2,(b+d)/2,.4,len,ry,1.3)};
    fence(-hw,hh,-7,hh);fence(7,hh,hw,hh);fence(-hw,-hh,-9,-hh);fence(9,-hh,hw,-hh);fence(-hw,-hh,-hw,-9);fence(-hw,9,-hw,hh);fence(hw,-hh,hw,-9);fence(hw,9,hw,hh);
    // the gate on the road side
    {const r=J.gate,w=13,h=B.card(0,0,hh-.75,0,w,r,0);B.card(0,0,hh-.77,Math.PI,w,r,0,[.8,.8,.8]);for(const q of[-1,1]){S.bx(q*5.1,5.6,hh-.76,2.0,11.2,1.3,MLHX(0x8e1a1a));sol(q*5.1,hh-.76,2.4,1.6)}
      const c=document.createElement('canvas');c.width=1024;c.height=256;const x=c.getContext('2d');x.fillStyle='#fff3d6';x.fillRect(0,0,1024,256);x.fillStyle='#8e1414';x.font='800 150px "Baloo 2",system-ui,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('AWADH MELA',512,120);x.font='700 46px "Baloo 2",system-ui,sans-serif';x.fillStyle='#b8721a';x.fillText('✦  raat ka mela  ✦',512,218);const tt=new T.CanvasTexture(c);tt.encoding=T.sRGBEncoding;
      for(const q of[1,-1]){const m=new T.Mesh(new T.PlaneGeometry(7.4,1.85),new T.MeshStandardMaterial({map:tt,emissive:0xffffff,emissiveMap:tt,emissiveIntensity:.45,roughness:.8}));m.position.set(0,h*.735,hh-.76+q*.03);if(q<0)m.rotation.y=Math.PI;G0.add(m);MLA.ban=(MLA.ban||[]).concat(m.material)}
      for(let i=0;i<70;i++){const a=i/69;L.push([lerp(-6.2,6.2,a),h*(.74+.17*Math.sin(a*Math.PI)),hh-.5,...MLCOL[i%2?0:5],2+a])}for(const q of[-1,1])for(let i=0;i<26;i++)L.push([q*(4.2+.9*(i%2)),.4+i*.42,hh-.45,...MLCOL[(i>>1)%2?1:0],2+i/26])}
    // strings of bulbs across the lanes
    const string=(a,b,n,sag,col)=>{for(let i=0;i<=n;i++){const k=i/n,c=col===-1?MLCOL[i%MLCOL.length]:MLCOL[col];L.push([lerp(a[0],b[0],k),lerp(a[1],b[1],k)-Math.sin(k*Math.PI)*sag,lerp(a[2],b[2],k),...c,1+(i%7)/7])}},pole=(u,v)=>{S.bx(u,2.8,v,.12,5.6,.12,MLHX(0x2b2622))};
    for(let v=40;v>=-40;v-=8){if(Math.abs(v)<8)continue;pole(-5.6,v);pole(5.6,v);string([-5.6,5.5,v],[5.6,5.5,v+4],18,.7,-1);string([-5.6,5.5,v],[-5.6,5.5,v-8],10,.5,0);string([5.6,5.5,v],[5.6,5.5,v-8],10,.5,0)}
    for(let u=-50;u<=50;u+=8){if(Math.abs(u)<8)continue;pole(u,-5.6);pole(u,5.6);string([u,5.5,-5.6],[u+4,5.5,5.6],18,.7,-1);string([u,5.5,-5.6],[u+8,5.5,-5.6],10,.5,0);string([u,5.5,5.6],[u+8,5.5,5.6],10,.5,0)}
    for(const[cu,cv]of[[36,24],[-36,24],[36,-24]]){S.bx(cu,3.5,cv,.18,7,.18,MLHX(0x2b2622));for(let i=0;i<8;i++){const a=i/8*Math.PI*2;string([cu,6.9,cv],[cu+Math.sin(a)*10,3.6,cv+Math.cos(a)*10],14,.4,-1)}}
    // pools of light on the ground under the bulbs (they only show after dusk)
    {const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);const tx=new T.CanvasTexture(c),Gp=new MLB(),pool=(u,v,r,col)=>Gp.q([u-r,.14,v+r],[u+r,.14,v+r],[u+r,.14,v-r],[u-r,.14,v-r],[0,1,0],[0,0,1,0,1,1,0,1],col),W=[1,.62,.28],O=[1,.45,.15];
      for(let v=44;v>=-44;v-=4)if(Math.abs(v)>5)pool(rr(-1,1),v,6.5,W);for(let u=-52;u<=52;u+=4)if(Math.abs(u)>5)pool(u,rr(-1,1),6.5,W);for(const s_ of MLA.SP)pool(s_[0],s_[1],4.2,O);for(const[u,v,r,c]of[[66,0,18,[.7,.35,.9]],[-66,0,15,[.3,.8,.45]],[-36,-24,12,[1,.7,.3]],[0,47,9,[1,.7,.35]],[36,24,10,O],[-36,24,10,O],[36,-24,10,O]])pool(u,v,r,c);
      for(let i=0;i<MLR.length;i++){const a=MLR[i],b=MLR[(i+1)%MLR.length],n=Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/5);for(let k=0;k<n;k++)pool(lerp(a[0],b[0],k/n),lerp(a[1],b[1],k/n),5.5,[.5,.32,.16])}
      const gm=MLA.gp=new T.Mesh(Gp.geo(),new T.MeshBasicMaterial({map:tx,transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexColors:true,opacity:.55,fog:false,polygonOffset:true,polygonOffsetFactor:-6,polygonOffsetUnits:-6}));gm.renderOrder=1;G0.add(gm)}
    const st=B.mesh(card),so=S.mesh(solid);st.castShadow=false;G0.add(st,so);MLA.pts=mlPts(L);G0.add(MLA.pts);
    mlWheel(G0,sol);mlBoat(G0,sol);mlCarousel(G0,sol);MLA.on=1}).catch(e=>{console.warn('mela',e);MLA.bd=0})}
/* giant wheel at the east end of the cross lane; its face looks down the lane */
function mlWheel(G0,sol){const W=new T.Group();W.position.set(66,0,0);W.rotation.y=Math.PI/2;G0.add(W);const S=new MLB(),H=16,R=13.5,red=MLHX(0xc8201c),yel=MLHX(0xe6b012);
  for(const q of[-1,1]){S.beam([-7,0,q*2.5],[0,H,q*1.5],.42,red);S.beam([7,0,q*2.5],[0,H,q*1.5],.42,red);S.beam([-3.6,8,q*2.1],[3.6,8,q*2.1],.22,yel)}S.beam([0,H,-1.9],[0,H,1.9],.5,MLHX(0x8a8a8a));S.bx(0,.4,0,16,.8,7,MLHX(0x3a3f8a));for(let i=-7;i<=7;i+=.9)S.bx(i,1.25,3.4,.05,.9,.05,yel);
  W.add(S.mesh(MLA.sm));sol(66,0,7.5,16);
  const Rg=MLA.wr=new T.Group();Rg.position.y=H;W.add(Rg);const M=new MLB(),L=[];
  for(const z of[-1.15,1.15]){for(const[r,c,w]of[[R,red,.2],[R*.64,yel,.14],[2.2,red,.3]]){const n=48;for(let i=0;i<n;i++){const a=i/n*Math.PI*2,b=(i+1)/n*Math.PI*2;M.beam([Math.cos(a)*r,Math.sin(a)*r,z],[Math.cos(b)*r,Math.sin(b)*r,z],w,c)}}
    for(let i=0;i<16;i++){const a=i/16*Math.PI*2;M.beam([Math.cos(a)*2.2,Math.sin(a)*2.2,z],[Math.cos(a)*R,Math.sin(a)*R,z],.13,i%2?red:yel)}}
  for(let i=0;i<16;i++){const a=(i+.5)/16*Math.PI*2;M.beam([Math.cos(a)*R,Math.sin(a)*R,-1.2],[Math.cos(a)*R,Math.sin(a)*R,1.2],.12,MLHX(0x999999))}
  Rg.add(M.mesh(MLA.sm));
  // lights: rims, a blue-green star, a pink star, along the spokes
  for(const z of[-1.25,1.25]){for(let i=0;i<150;i++){const a=i/150*Math.PI*2;L.push([Math.cos(a)*R,Math.sin(a)*R,z,...MLCOL[i%2?0:5],1+i/150])}
    const star=(n,r0,r1,col,md)=>{for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,b=(i+1)/(n*2)*Math.PI*2,ra=i%2?r0:r1,rb=i%2?r1:r0;for(let k=0;k<6;k++){const t=k/6;L.push([lerp(Math.cos(a)*ra,Math.cos(b)*rb,t),lerp(Math.sin(a)*ra,Math.sin(b)*rb,t),z,...col,md+((i*6+k)%60)/60])}}};star(12,4.2,8.8,[.3,.6,1],1);star(12,4.4,8.4,[.35,1,.5],3);star(10,2.4,4.6,[1,.4,.85],1);
    for(let i=0;i<16;i++){const a=i/16*Math.PI*2;for(let k=0;k<14;k++){const r=lerp(2.4,R*.64,k/13);L.push([Math.cos(a)*r,Math.sin(a)*r,z,...MLCOL[2+i%3],1+k/14])}}}
  Rg.add(mlPts(L));
  // cabins hang under the rim and stay upright
  const r=MLA.J.cabin,g=new T.BufferGeometry(),w=1.7,h=w/r[4],u0=r[0],v0=r[1],u1=r[0]+r[2],v1=r[1]+r[3];g.setAttribute('position',new T.Float32BufferAttribute([-w/2,-h,.01,w/2,-h,.01,w/2,0,.01,-w/2,0,.01,w/2,-h,-.01,-w/2,-h,-.01,-w/2,0,-.01,w/2,0,-.01],3));g.setAttribute('normal',new T.Float32BufferAttribute([0,0,1,0,0,1,0,0,1,0,0,1,0,0,-1,0,0,-1,0,0,-1,0,0,-1],3));g.setAttribute('uv',new T.Float32BufferAttribute([u0,v1,u1,v1,u1,v0,u0,v0,u0,v1,u1,v1,u1,v0,u0,v0],2));g.setAttribute('color',new T.Float32BufferAttribute(new Array(24).fill(1),3));g.setIndex([0,1,2,0,2,3,4,5,6,4,6,7]);
  const cm=MLA.mat.clone();cm.vertexColors=false;const im=MLA.cab=new T.InstancedMesh(g,cm,16);im.instanceColor=new T.InstancedBufferAttribute(new Float32Array(48),3);const PC=[0xffb3c8,0xa8d8ff,0xb8f0a0,0xffe08a,0xd0b0ff];for(let i=0;i<16;i++){const c=new T.Color(PC[i%5]);im.instanceColor.setXYZ(i,c.r,c.g,c.b)}im.frustumCulled=false;W.add(im);MLA.W0=W}
/* the peacock boat at the west end: it swings along its length */
function mlBoat(G0,sol){const N=new T.Group();N.position.set(-66,0,0);N.rotation.y=Math.PI/2;G0.add(N);const S=new MLB(),H=13.2,red=MLHX(0xd0221c),yel=MLHX(0xf0b818),L=[];
  for(const q of[-1,1]){S.beam([-8.5,0,q*2.6],[0,H,q*2.1],.4,red);S.beam([8.5,0,q*2.6],[0,H,q*2.1],.4,red);S.beam([-7.6,0,q*2.9],[0,H,q*2.3],.16,yel);S.beam([7.6,0,q*2.9],[0,H,q*2.3],.16,yel);for(const e of[-1,1])for(let i=0;i<30;i++){const k=i/29;L.push([lerp(e*8.5,0,k),lerp(0,H,k)+.05,q*lerp(2.6,2.1,k)+q*.25,...MLCOL[[2,3,4,5][(i>>2)%4]],2+k])}}
  S.beam([0,H,-2.7],[0,H,2.7],.6,MLHX(0x777777));S.bx(0,.35,0,17,.7,8,MLHX(0x1f3f8f));for(let i=-8;i<=8;i+=.8)for(const q of[-1,1])S.bx(i,1.1,q*3.9,.05,.8,.05,yel);N.add(S.mesh(MLA.sm));sol(-66,0,8,18);N.add(mlPts(L));
  const sw=MLA.bs=new T.Group();sw.position.y=H;N.add(sw);const A=new MLB(),P2=[];
  for(const x of[-3.2,3.2])for(const z of[-1.9,1.9])A.beam([0,0,z*.9],[x,-9.6,z],.18,MLHX(0xbbbbbb));
  for(let i=0;i<6;i++){const x=-4.5+i*1.8;A.bx(x,-9.9,0,.5,.9,2.8,MLHX(0x6a3a1c));A.bx(x+.3,-9.25,0,.12,.7,2.8,MLHX(0x8a5a2c))}
  // hull: a crescent drawn from the side, given depth
  const sh=new T.Shape(),top=x=>1.0+.42*(x/7)**4,bot=x=>-1.4+2.5*(x/7.2)**2;sh.moveTo(-7.2,top(-7.2)+.6);for(let x=-7;x<=7;x+=.5)sh.lineTo(x,bot(x));sh.lineTo(7.3,top(7.3)+1.2);for(let x=7;x>=-7;x-=.5)sh.lineTo(x,top(x));
  const hg=new T.ExtrudeGeometry(sh,{depth:3.1,bevelEnabled:false,curveSegments:4});hg.translate(0,-11.2,-1.55);
  const c=document.createElement('canvas');c.width=1024;c.height=320;const x=c.getContext('2d'),gr=x.createLinearGradient(0,0,0,320);gr.addColorStop(0,'#f0c040');gr.addColorStop(.18,'#c2381a');gr.addColorStop(.6,'#7a3a16');gr.addColorStop(1,'#4a2410');x.fillStyle=gr;x.fillRect(0,0,1024,320);
  for(let i=0;i<22;i++){const cx=24+i*46.5,cy=170;for(const[r,cl]of[[30,'#1c7a6a'],[22,'#2bb3a0'],[15,'#f2c230'],[10,'#1a3fa0'],[5,'#0a1440']]){x.fillStyle=cl;x.beginPath();x.ellipse(cx,cy,r*.75,r,0,0,7);x.fill()}}
  x.fillStyle='#ffe38a';for(let i=0;i<64;i++){x.beginPath();x.arc(8+i*16,40,4,0,7);x.fill()}x.strokeStyle='#f6d36a';x.lineWidth=6;x.beginPath();x.moveTo(0,62);x.lineTo(1024,62);x.moveTo(0,250);x.lineTo(1024,250);x.stroke();
  const tx=new T.CanvasTexture(c);tx.encoding=T.sRGBEncoding;tx.repeat.set(1/15,1/4.6);tx.offset.set(.5,.45);const hm=new T.MeshStandardMaterial({map:tx,roughness:.6,emissive:0xffffff,emissiveMap:tx,emissiveIntensity:.25});MLA.hm=hm;const hull=new T.Mesh(hg,hm);hull.castShadow=true;sw.add(hull,A.mesh(MLA.sm));
  const pk=new MLB();pk.card(7.45,-10.0,.02,0,1.9,MLA.J.peacock,1);pk.card(7.45,-10.0,-.02,Math.PI,1.9,MLA.J.peacock,1);sw.add(pk.mesh(MLA.mat));
  for(let i=0;i<46;i++){const xx=lerp(-7,7.2,i/45);for(const z of[-1.6,1.6])P2.push([xx,top(xx)-11.15,z,...MLCOL[i%2?0:5],2+i/46])}sw.add(mlPts(P2))}
/* the carousel with horses and elephants */
function mlCarousel(G0,sol){const Cg=new T.Group();Cg.position.set(-36,0,-24);G0.add(Cg);const J=MLA.J,S=new MLB(),gold=MLHX(0xd8a830),L=[];sol(-36,-24,15,15);
  const band=(B,r,y0,y1,rc,reps,n=40)=>{for(let i=0;i<n;i++){const a=i/n*Math.PI*2,b=(i+1)/n*Math.PI*2,u0=rc[0]+rc[2]*((i*reps/n)%1),u1=u0+rc[2]*reps/n,P=(t,y)=>[Math.sin(t)*r,y,Math.cos(t)*r];B.q(P(a,y0),P(b,y0),P(b,y1),P(a,y1),[Math.sin((a+b)/2),0,Math.cos((a+b)/2)],[u0,rc[1]+rc[3],u1,rc[1]+rc[3],u1,rc[1],u0,rc[1]],[1,1,1])}};
  const Rt=MLA.cr=new T.Group();Cg.add(Rt);const B=new MLB();band(B,7,0,.75,J.crband,3);band(B,1.3,.75,4.3,J.crband,1,16);band(B,7.6,3.75,4.3,J.crband,3);
  // roof: the top view picture laid on a cone
  {const rc=J.crtop,n=40;for(let i=0;i<n;i++){const a=i/n*Math.PI*2,b=(i+1)/n*Math.PI*2,uv=(t,k)=>[rc[0]+rc[2]*(.5+Math.sin(t)*.5*k),rc[1]+rc[3]*(.5+Math.cos(t)*.5*k)],P=(t,k)=>[Math.sin(t)*7.6*k,6.3-2.0*k,Math.cos(t)*7.6*k];B.q(P(a,1),P(b,1),P(b,.001),P(a,.001),[0,1,0],[...uv(a,1),...uv(b,1),...uv(b,0),...uv(a,0)],[1,1,1])}}
  const T2=MLA.mat.clone();T2.side=T.DoubleSide;Rt.add(B.mesh(T2));
  for(let i=0;i<12;i++){const a=i/12*Math.PI*2;S.bx(Math.sin(a)*5.3,2.5,Math.cos(a)*5.3,.09,3.5,.09,gold)}S.bx(0,6.4,0,.4,.5,.4,gold);Rt.add(S.mesh(MLA.sm));
  for(let i=0;i<64;i++){const a=i/64*Math.PI*2;L.push([Math.sin(a)*7.7,3.72,Math.cos(a)*7.7,...MLCOL[[0,1,2,5][i%4]],1+i/64])}for(let k=0;k<12;k++){const a=k/12*Math.PI*2;for(let i=1;i<9;i++)L.push([Math.sin(a)*7.6*i/9,6.3-2*i/9,Math.cos(a)*7.6*i/9,...MLCOL[5],3+i/9])}Rt.add(mlPts(L));
  MLA.an=[];for(let i=0;i<12;i++){const k=['horse','eleph','horse','horse2'][i%4],a=(i+.5)/12*Math.PI*2,m=new MLB();m.card(0,0,0,0,k==='horse2'?.75:1.6,J[k],1);const o=m.mesh(MLA.mat);o.position.set(Math.sin(a)*5.3,.8,Math.cos(a)*5.3);o.rotation.y=a;Rt.add(o);MLA.an.push(o)}}
/* the crowd: photo people from the town, walking the lanes or standing at the stalls */
const MLN=[[0,50],[0,43],[0,0],[0,-43],[-80,43],[80,43],[-80,-43],[80,-43],[-80,0],[80,0],[-50,0],[50,0],[36,13],[-36,13],[36,-13]],MLE=[[0,1],[1,2],[2,3],[1,4],[1,5],[3,6],[3,7],[4,8],[8,6],[5,9],[9,7],[2,10],[2,11],[11,12],[10,13],[11,14]];
const mlNext=(n,prev)=>{const o=MLE.filter(e=>e[0]===n||e[1]===n).map(e=>e[0]===n?e[1]:e[0]),c=o.filter(k=>k!==prev);return pick(c.length?c:o)};
function mlCrowd(al,dt){if(!MLA.on||!MLA.vis||!PO.q0)return;if(!PO.mq0){for(let i=0;i<16;i++){MD['mq'+i]=MD['q'+i].clone();PO['mq'+i]=wpool('mq'+i,coarse?5:9,true,MATWP)}}
  if(!MLA.P.length){const N=coarse?60:115;for(let i=0;i<N;i++){const idle=i%3===0&&MLA.SP.length,q='mq'+(i%16);if(idle){const s=MLA.SP[i%MLA.SP.length],o=rr(-2,2),u=s[0]+Math.cos(s[2])*o+Math.sin(s[2])*rr(-.4,1.2),v=s[1]-Math.sin(s[2])*o+Math.cos(s[2])*rr(-.4,1.2);MLA.P.push({u,v,h:s[2]+rr(-.5,.5),q,ph:rnd()*9,id:1,v0:0,ox:0,oz:0})}
      else{const e=pick(MLE),k=rnd();const a=MLN[e[0]],b=MLN[e[1]];MLA.P.push({u:lerp(a[0],b[0],k)+rr(-3,3),v:lerp(a[1],b[1],k)+rr(-3,3),n:e[1],pv:e[0],tu:b[0]+rr(-3,3),tv:b[1]+rr(-3,3),q,ph:rnd()*9,sp:rr(.7,1.35),h:0,ox:0,oz:0})}}}
  const c=Math.cos(MLA.a),s=Math.sin(MLA.a),[pu,pv]=mlL(P.x,P.z),bs=Math.abs(P.v),th=MLA.th&&MLA.th.on?mlL(MLA.th.x,MLA.th.z):null;
  for(const p of MLA.P){if(dt>0){if(!p.id){const dx=p.tu-p.u,dz=p.tv-p.v,d=Math.hypot(dx,dz);if(d<1.5){const n=mlNext(p.n,p.pv);p.pv=p.n;p.n=n;p.tu=MLN[n][0]+rr(-3.2,3.2);p.tv=MLN[n][1]+rr(-3.2,3.2)}else{const nx=dx/d,nz=dz/d;p.u+=nx*p.sp*dt;p.v+=nz*p.sp*dt;const h=Math.atan2(nx,nz);p.h+=wrap(h-p.h)*Math.min(1,dt*5);p.ph+=dt*p.sp*5.4}}
      // out of the way of the bike and of the thief
      for(const q of th?[[pu,pv,bs],[th[0],th[1],MLA.th.v]]:[[pu,pv,bs]]){const ex=p.u+p.ox-q[0],ez=p.v+p.oz-q[1],e=Math.hypot(ex,ez)||1,R=q[2]>3?3.2:1.4;if(e<R){const k=(R-e)/e;p.ox+=ex*k*.6;p.oz+=ez*k*.6;if(q[2]>6&&e<1.1&&!(p.sh>clock)){p.sh=clock+3;const w=mlW(p.u,p.v);at3(rnd()<.5&&VAR.aahf?'aahf':'aah',w[0],w[1],.55,{ref:12})}}}p.ox*=1-dt*.7;p.oz*=1-dt*.7}
    const lu=p.u+p.ox,lv=p.v+p.oz,x=MLA.x+lu*c-lv*s,z=MLA.z+lu*s+lv*c;if(unseen(x,z,4)||Math.abs(x-cam.position.x)+Math.abs(z-cam.position.z)>(coarse?110:170))continue;wput(PO[p.q],x,.03,z,mlHd(p.h),1,p.id?clock*.9+p.ph:p.ph,p.id?.07:1)}}
/* light on the ground at night and halos round the big lights */
function mlLight(dot,x,z,n){if(!MLA.on||Math.hypot(x-MLA.x,z-MLA.z)>420)return n;const L=(u,v)=>mlW(u,v);
  for(let v=40;v>=-40;v-=8){if(Math.abs(v)<8)continue;const q=L(0,v);dot(BW,q[0],q[1],9,.75)}for(let u=-48;u<=48;u+=8){if(Math.abs(u)<8)continue;const q=L(u,0);dot(BW,q[0],q[1],9,.75)}
  for(const[u,v,b,r]of[[66,0,BV,18],[-66,0,BG,16],[-36,-24,BW,14],[36,24,BS2,13],[-36,24,BS2,13],[36,-24,BS2,13],[0,46,BW,10]]){const q=L(u,v);dot(b,q[0],q[1],r,.85)}
  for(const[u,v,y,cl,s]of[[66,0,16,[1,.6,.9],9],[-66,0,13,[.5,1,.6],6],[-36,-24,6.4,[1,.85,.4],6],[0,48,11,[1,.8,.45],5]]){const q=L(u,v);n=addGlow(n,q[0],y,q[1],...cl,s)}return n}
/* the thief: an old dusty bike, his face under a scarf, a red purse in his hand */
function mlThief(){if(MLA.tp)return MLA.tp;const p={n:'Chor',b:'raja',r:'jacket',c:'#e0242b'};MLA.tp=palMake(p).then(async p=>{const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
    const[j,t]=await Promise.all([fetch('data/chor.json').then(r=>r.json()),new T.TextureLoader().loadAsync('data/chor.webp')]);t.encoding=T.sRGBEncoding;t.flipY=false;t.anisotropy=4;
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(b(j.p)),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(b(j.uv)),2));g.setAttribute('suv',new T.BufferAttribute(new Float32Array(b(j.s)),3));g.setIndex(new T.BufferAttribute(new Uint16Array(b(j.i)),1));g.computeVertexNormals();
    const m=new T.MeshStandardMaterial({map:t,roughness:.75,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.22});m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 suv;varying vec3 vS;').replace('#include <uv_vertex>','#include <uv_vertex>\nvS=suv;');sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vS;').replace('#include <map_fragment>','vec4 a0=texture2D(map,vUv),a1=texture2D(map,vS.xy);diffuseColor*=mix(a0,a1,vS.z);')};
    const r=new T.Mesh(akRide(g),m);r.castShadow=true;p.body.add(r);p.akm=r;p.rider.visible=false;for(const q of p.mats)if(q.color)q.color.setRGB(.62,.62,.66);if(p.bar)p.bar.visible=false;return p}).catch(e=>{MLA.tp=null;throw e});return MLA.tp}
const MLR=[[0,43],[-80,43],[-80,-43],[0,-43],[80,-43],[80,43]];
function mlPick(){const[pu,pv]=mlL(P.x,P.z);let b=null;for(let i=0;i<MLR.length;i++){const a=MLR[i],c=MLR[(i+1)%MLR.length];for(let k=0;k<=1;k+=.1){const u=lerp(a[0],c[0],k),v=lerp(a[1],c[1],k),d=Math.hypot(u-pu,v-pv);if(d>24&&d<50&&(!b||Math.abs(d-34)<Math.abs(b.d-34)))b={u,v,i,d}}}return b}
function mlSpawn(){const s=mlPick();if(!s)return false;mlThief().then(p=>{if(MLA.ms!=='wait')return;const[pu,pv]=mlL(P.x,P.z),a=MLR[s.i],c=MLR[(s.i+1)%MLR.length],away=Math.hypot(c[0]-pu,c[1]-pv)>Math.hypot(a[0]-pu,a[1]-pv);const[x,z]=mlW(s.u,s.v),dir=away?1:-1,tgt=away?(s.i+1)%MLR.length:s.i;const t=MLR[tgt],w=mlW(t[0],t[1]);
    MLA.th=Object.assign(MLA.th||{},{p,on:1,x,z,px:x,pz:z,y:0,y0:0,h:Math.atan2(w[0]-x,w[1]-z),ph:0,v:6,lean:0,l0:0,roll:0,k:0,tg:tgt,dir,cut:0,t:0});p.g.visible=true;MLA.ms='run';MLA.ring=0;MLA.st=0;MLA.far=0;mlHud(1);const v=mlSnd(x,z,1.1);toast('CHOR! CHOR! Purse chheen ke bhaga, pakdo!',true,2600);sfx('menu',.6);trk('chor')}).catch(()=>{MLA.ms='';MLA.nx=20});MLA.ms='wait';return true}
function mlSnd(x,z,v){const b=MLA.chb;if(!AC||mute||!b||G.mode!=='play')return;const s=AC.createBufferSource(),g=AC.createGain(),d=Math.hypot(x-P.x,z-P.z);s.buffer=b;g.gain.value=v*clamp(1.4-d/90,.35,1.2);s.connect(g);g.connect(OUT);s.start()}
/* one step of the fair: build it, hum of the crowd, the thief */
function mlStep(dt){const d=Math.hypot(P.x-MLA.x,P.z-MLA.z);if(d<650&&!MLA.bd)mlBuild();MLA.vis=MLA.on&&d<620&&G.mode!=='menu';if(MLA.g)MLA.g.visible=MLA.vis;if(!MLA.on)return;MLA.t+=dt;MLA.U.t.value=MLA.t;MLA.U.s.value=ren.domElement.height;
  const k=TOD==='raat'?1:TOD==='shaam'?.75:.35;MLA.U.k.value=k;if(MLA.gp){MLA.gp.material.opacity=TOD==='raat'?.6:TOD==='shaam'?.3:0;MLA.gp.visible=TOD!=='din'}MLA.mat.emissiveIntensity=TOD==='raat'?.55:TOD==='shaam'?.35:.06;if(MLA.hm)MLA.hm.emissiveIntensity=MLA.mat.emissiveIntensity*.6;for(const m of MLA.ban||[])m.emissiveIntensity=MLA.mat.emissiveIntensity*.8;
  if(MLA.vis){if(MLA.wr){MLA.wr.rotation.z=-MLA.t*.11;const m=new T.Matrix4(),W=MLA.W0;for(let i=0;i<16;i++){const a=(i+.5)/16*Math.PI*2-MLA.t*.11;m.makeTranslation(Math.cos(a)*13.5,16+Math.sin(a)*13.5-.1,0);MLA.cab.setMatrixAt(i,m)}MLA.cab.instanceMatrix.needsUpdate=true}
    if(MLA.bs)MLA.bs.rotation.z=.95*Math.sin(MLA.t*Math.PI*2/7.5);if(MLA.cr){MLA.cr.rotation.y=MLA.t*.5;MLA.an.forEach((o,i)=>o.position.y=.8+.32*Math.sin(MLA.t*2.1+i*1.3))}}
  mlAmb(d);if(G.mode!=='play'||G.kind==='race'||G.kind==='dev'||TN.on)return mlStop();
  const inside=mlIn(P.x,P.z,4);if(!MLA.ms){if(inside&&!FL.on){MLA.nx-=dt;if(MLA.nx<0){if(!mlSpawn())MLA.nx=3}}return}
  const T_=MLA.th;if(!T_||!T_.on)return;T_.px=T_.x;T_.pz=T_.z;T_.ph=T_.h;T_.l0=T_.lean;T_.t+=dt;const dP=Math.hypot(P.x-T_.x,P.z-T_.z);
  if(MLA.ms==='run'){// ride the ring of lanes, sometimes cut through the middle
    const tg=MLR[T_.tg],w=mlW(tg[0],tg[1]),dx=w[0]-T_.x,dz=w[1]-T_.z,dd=Math.hypot(dx,dz);if(dd<5){if(!T_.cut&&(T_.tg===0||T_.tg===3)&&rnd()<.4){T_.cut=1;T_.tg=T_.tg===0?3:0}else{T_.cut=0;T_.tg=(T_.tg+T_.dir+MLR.length)%MLR.length}}
    const a=Math.atan2(dx,dz),da=wrap(a-T_.h);let want=dP<14?13.5:dP<35?11.5:9;if(Math.abs(da)>.6)want=Math.min(want,7.5);for(const p of MLA.P){const q=mlW(p.u+p.ox,p.v+p.oz),fx=q[0]-T_.x,fz=q[1]-T_.z,f=fx*Math.sin(T_.h)+fz*Math.cos(T_.h);if(f>0&&f<4&&Math.abs(fx*Math.cos(T_.h)-fz*Math.sin(T_.h))<1){want=Math.min(want,6);break}}
    T_.v=damp(T_.v,want,1.6,dt);const tr=clamp(da*2.6,-2.4,2.4);T_.h=wrap(T_.h+tr*dt);T_.x+=Math.sin(T_.h)*T_.v*dt;T_.z+=Math.cos(T_.h)*T_.v*dt;T_.lean=damp(T_.lean,clamp(-tr*T_.v*.045,-.55,.55),5,dt);T_.roll+=T_.v*dt/.29;
    // catching him: stay close
    const near=dP<5.5;MLA.ring=clamp(MLA.ring+(near?dt/5:-dt/10),0,1);if(near&&rnd()<dt*.8)sfx('blip',.25,1.4);if(MLA.ring>=1)mlFight()
    MLA.far=dP>95?MLA.far+dt:0;if(MLA.far>8||T_.t>90){MLA.ms='gone';MLA.st=0;toast('Chor bhaag gaya! Agli baar paas raho.',true,2400)}}
  else if(MLA.ms==='fight'){MLA.ft+=dt;const sh=Math.sin(P.h),ch=Math.cos(P.h),rl=(T_.x-P.x)*ch-(T_.z-P.z)*sh,ah=(T_.x-P.x)*sh+(T_.z-P.z)*ch,side=Math.sign(rl)||1,tx=P.x+ch*side*1.85+sh*.3,tz=P.z-sh*side*1.85+ch*.3,ax=tx+sh*4,az=tz+ch*4;
      if(!(T_.wbl>0)){const a=Math.atan2(ax-T_.x,az-T_.z),tr=clamp(wrap(a-T_.h)*3,-2.6,2.6);T_.h=wrap(T_.h+tr*dt);T_.lean=damp(T_.lean,clamp(-tr*T_.v*.04,-.5,.5),5,dt)}else T_.wbl-=dt;
      const want=Math.max(3.5,Math.abs(P.v)+clamp((.3-ah)*1.3,-4,4));T_.v=damp(T_.v,want,2.2,dt);T_.x+=Math.sin(T_.h)*T_.v*dt;T_.z+=Math.cos(T_.h)*T_.v*dt;T_.roll+=T_.v*dt/.29;
      // he hits back
      const f=T_.p.f;T_.cd-=dt;if(f&&T_.cd<0&&f.t<0&&f.hurt<0&&!FL.on){const q=rel(T_,ME);if(Math.abs(q[0])<2.4&&Math.abs(q[0])>.4&&Math.abs(q[1])<1.5){strike(T_,Math.abs(q[0])<1.7&&rnd()<.55?'kick':'arm',Math.sign(q[0]),q);T_.cd=rr(1,1.9);if(rnd()<.35)toast('Chor: '+pick(['Hat ja!','Chhod de mujhe!','Ye le!','Pakad ke dikha!']),false,1100)}else T_.cd=.15}
      if(T_.fl>0){MLA.ms='caught';MLA.st=0;mlCaught()}else if(FL.on){mlUnfight();MLA.ms='run';MLA.ring=0;T_.v=9;toast('Chor ne gira diya! Uth ke phir pakdo',true,2000)}else if(MLA.ft>28){mlUnfight();MLA.ms='run';MLA.ring=0;toast('Chor chhoot gaya, phir paas jao!',true,1800)}}
  else if(MLA.ms==='caught'){MLA.st+=dt;if(T_.fl>0)palFall(T_,dt);else{T_.v=damp(T_.v,0,3,dt);T_.x+=Math.sin(T_.h)*T_.v*dt;T_.z+=Math.cos(T_.h)*T_.v*dt;T_.lean=damp(T_.lean,0,4,dt);T_.roll+=T_.v*dt/.29}if(MLA.st<1.8)P.v*=Math.exp(-3.2*dt);if(MLA.st>3.2)mlStop(1)}
  else if(MLA.ms==='gone'){MLA.st+=dt;if(MLA.st>.5)mlStop(1)}
  mlHud()}
function mlFight(){const T_=MLA.th;MLA.ms='fight';MLA.ft=0;Object.assign(T_,{th_:1,fl:0,y:0,y0:0,vy:0,cd:1.4,wbl:0,fin:false,rgd:0,foe:null});if(T_.p.f){T_.p.f.hp=100;T_.p.f.calm=0;T_.p.f.t=-1}if(!RC.U.includes(T_))RC.U.push(T_);slowmo(.35,.5);toast('Pakad mein aaya! Ab LADAI — laat aur ghuse maaro!',false,2400);sfx('menu',.7);mlHud(1)}
function mlUnfight(){const i=RC.U.indexOf(MLA.th);if(i>=0)RC.U.splice(i,1);if(MLA.th)MLA.th.th_=0}
function mlCaught(){MLA.n++;store.set('lr-chor',MLA.n);const r=300;if(G.kind==='play')G.cash+=r;else purse(purse()+r);toast('Chor dhadaam! Purse wapas, inaam ₹'+r+' (kul '+MLA.n+' chor)',false,3200);sfx('good',.9);thump(.35);const T_=MLA.th;puff(T_.x,.6,T_.z,0,1,0,.4,1.2,3,1.2,.5);trk('chor_pakda')}
function mlStop(next){mlUnfight();if(MLA.th&&MLA.th.p&&MLA.th.p.g)MLA.th.p.g.visible=false;if(MLA.th)MLA.th.on=0;if(MLA.ms){MLA.ms='';MLA.nx=next?rr(14,22):8}mlHud(0)}
function mlDraw(al,dt){const T_=MLA.th;if(!T_||!T_.on||!T_.p||!T_.p.g)return;const p=T_.p,D=Math.hypot(T_.x-cam.position.x,T_.z-cam.position.z);p.g.visible=D<330;p.g.position.set(lerp(T_.px,T_.x,al),0,lerp(T_.pz,T_.z,al));p.g.rotation.y=T_.ph+wrap(T_.h-T_.ph)*al;p.tilt.rotation.z=lerp(T_.l0,T_.lean,al);p.fork.rotation.y=damp(p.fork.rotation.y,clamp(wrap(T_.h-T_.ph)*14,-.35,.35),6,dt);p.hf.spin.rotation.x=p.hr.spin.rotation.x=T_.roll;if(T_.fl>0||p.lie)palFallDraw(T_,al);
  const q=p.u.uRi.value,still=T_.v<1;q.set(damp(q.x,clamp(T_.v/17,.08,1),3,dt),clock%600,damp(q.z,still?1:0,8,dt),damp(q.w,clamp(T_.lean*-.3,-.3,.3),4,dt));p.u.uBd.value.set(clamp(-T_.lean*.14,-.09,.09),0,.05*clamp(T_.v/20,0,1));p.u.uSt.value.x=p.fork.rotation.y;p.hl.visible=p.tl.visible=false;if(p.bar)p.bar.visible=false;
  const f=clamp(D*.055,.5,3.4)*(TCH()?.62:1);p.tag.visible=D>3.5&&D<150;p.tag.scale.set(f*2.4,f*.525,1);p.tag.position.y=2.02+f*.3}
function mlMini(c){const T_=MLA.th;if(T_&&T_.on){c.beginPath();c.arc(T_.x,T_.z,8,0,7);c.fillStyle='#e0242b';c.fill();c.lineWidth=3;c.strokeStyle='#fff';c.stroke()}if(MLA.on){c.beginPath();c.arc(MLA.x,MLA.z,6,0,7);c.fillStyle='#ffb020';c.fill()}}
/* the circle that fills while you stay with him */
const MLV=new T.Vector3();
function mlHud(show){const b=$('mlhud');if(!b)return;if(show===0){b.hidden=true;return}if(show===1)b.hidden=false;const T_=MLA.th;if(!T_||!T_.on)return;MLV.set(T_.x,1.6,T_.z).project(cam);const r=$('mlring'),off=MLV.z>1||Math.abs(MLV.x)>1.05||Math.abs(MLV.y)>1.05;r.hidden=off;if(!off)r.style.transform=`translate(${((MLV.x*.5+.5)*innerWidth).toFixed(0)}px,${((.5-MLV.y*.5)*innerHeight).toFixed(0)}px)`;
  r.querySelector('circle.f').style.strokeDashoffset=(150.8*(1-MLA.ring)).toFixed(1);r.classList.toggle('near',Math.hypot(P.x-T_.x,P.z-T_.z)<5.5);const fh=MLA.ms==='fight'&&T_.p.f?clamp(T_.p.f.hp,0,100):-1,hb=$('mlhpw');hb.hidden=fh<0;if(fh>=0)$('mlhp').style.width=fh+'%';r.hidden=r.hidden||MLA.ms==='fight'||MLA.ms==='caught';$('mlt').textContent=MLA.ms==='fight'?'Z mukka · X laat':MLA.ms==='caught'?'Pakda gaya!':Math.round(Math.hypot(P.x-T_.x,P.z-T_.z))+' m · paas raho '+Math.ceil(5*(1-MLA.ring))+' sec'}
/* the hum of the fair, louder as you come in */
function mlAmb(d){if(!AC)return;const want=(G.mode==='play'||G.mode==='pause')&&!TN.on&&d<300&&!mute;if(!MLA.amb.length){if(!want)return;for(const[k,v]of[['mela_amb1',.55],['mela_amb2',.5]]){const e=new Audio('data/'+k+'.mp3');e.loop=true;e.preload='auto';let g=null;try{const n=AC.createMediaElementSource(e);g=AC.createGain();g.gain.value=0;n.connect(g);g.connect(LIM)}catch(x){}MLA.amb.push({e,g,v})}
    fetch('data/mela_chor.mp3').then(r=>r.arrayBuffer()).then(decA).then(b=>MLA.chb=b).catch(()=>{})}
  const k=want?clamp(1-(d-45)/230,0,1)*(G.mode==='pause'?.3:1):0;for(const a of MLA.amb){if(k>0&&a.e.paused)a.e.play().catch(()=>{});else if(k<=0&&!a.e.paused)a.e.pause();const v=a.v*k*k;if(a.g){if(Math.abs(a.g.gain.value-v)>.01)a.g.gain.setTargetAtTime(v,AC.currentTime,.4)}else a.e.volume=clamp(v,0,1)}}
setTimeout(()=>Object.assign(window.LR,{MLA,mlBuild,mlSpawn,mlW,mlL,meStrike,ME}),0);
setInterval(()=>{if(MLA.amb.length&&(G.mode==='menu'||G.mode==='over'||TN.on))for(const a of MLA.amb)if(!a.e.paused)a.e.pause();if(G.mode==='menu'&&MLA.ms)mlStop()},500);
