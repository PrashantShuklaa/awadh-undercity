H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# preview card inside the shop, and the button that appears near the stall
r('<div id="ktl" class="ktl" role="tabpanel"></div>','<div id="ktl" class="ktl" role="tabpanel"></div><p class="ktw">Dukaan: Aminabad, sadak ke kinare. Naqshe par sunehri bindu.</p>')
r('<div class="ktbg" aria-hidden="true"></div>','<div class="ktbg" aria-hidden="true"></div><div id="ktpv" class="ktpv" aria-live="polite"><canvas id="ktcv" width="300" height="220" aria-hidden="true"></canvas><b id="ktpn">Lohe ki Talwar</b><small id="ktpt"></small></div>')
r('<div id="nblur"','<button id="akb" class="akb" hidden><b>AKKI se milo</b><span>Katta Market</span></button><div id="nblur"')
css='''<style>
.ktw{margin:0;font-size:12px;opacity:.75}
.kti{cursor:pointer}.kti.sel{outline:2px solid #62d2ff;outline-offset:1px}
.ktpv{position:absolute;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));width:300px;border-radius:16px;background:rgba(10,8,14,.62);border:1px solid rgba(255,255,255,.18);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);padding:0 0 10px;text-align:center;color:#fff;overflow:hidden}
.ktpv canvas{display:block;width:300px;height:220px}.ktpv b{display:block;font-size:17px;color:#ffcf4a}.ktpv small{display:block;font-size:12.5px;opacity:.85;padding:0 10px;line-height:1.3}
@media(max-aspect-ratio:1/1){.ktpv{left:10px;right:auto;top:max(10px,env(safe-area-inset-top));bottom:auto;width:190px}.ktpv canvas{width:190px;height:140px}.ktpv b{font-size:14px}.ktpv small{font-size:11px}}
@media(max-height:480px) and (min-aspect-ratio:1/1){.ktpv{width:230px}.ktpv canvas{width:230px;height:150px}}
.akb{position:fixed;left:50%;bottom:30%;transform:translateX(-50%);z-index:6;display:flex;flex-direction:column;align-items:center;min-height:52px;padding:6px 22px;border-radius:16px;background:#2a1b10;border:2px solid #ffc21a;color:#fff;box-shadow:0 4px 0 #000,0 0 30px rgba(255,194,26,.45);animation:akp 1.4s ease-in-out infinite alternate}
.akb b{font:800 18px/1.1 "Baloo 2",system-ui,sans-serif;color:#ffcf4a}.akb span{font-size:12px;opacity:.85}.akb[hidden]{display:none}
.touch .akb{bottom:auto;top:calc(max(10px,env(safe-area-inset-top)) + 96px)}@media(max-height:480px){.akb{bottom:auto;top:64px}}
@keyframes akp{to{box-shadow:0 4px 0 #000,0 0 44px rgba(255,194,26,.8)}}
@media(prefers-reduced-motion:reduce){.akb{animation:none}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
js=r"""
/* ---- AKKI in 3D: his stall in Aminabad (Katta Market), and a turning preview of what he sells */
const KM={x:-406.22,z:828.36,y:-2.113,g:null,ak:null,ld:null,near:0,from:0};
function akLoad(){if(KM.ld)return KM.ld;const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
  KM.ld=Promise.all([fetch('data/akki.json').then(r=>r.json()),new T.TextureLoader().loadAsync('data/akki.webp')]).then(([j,t])=>{t.encoding=T.sRGBEncoding;t.flipY=false;t.anisotropy=4;
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(b(j.p)),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(b(j.uv)),2));g.setAttribute('suv',new T.BufferAttribute(new Float32Array(b(j.s)),3));g.setIndex(new T.BufferAttribute(new Uint16Array(b(j.i)),1));g.computeVertexNormals();
    const m=new T.MeshStandardMaterial({map:t,roughness:.72});m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 suv;varying vec3 vS;').replace('#include <uv_vertex>','#include <uv_vertex>\nvS=suv;');sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vS;').replace('#include <map_fragment>','vec4 a0=texture2D(map,vUv),a1=texture2D(map,vS.xy);diffuseColor*=mix(a0,a1,vS.z);')};
    return {g,m}}).catch(e=>{KM.ld=null;throw e});return KM.ld}
function kmSign(){const c=document.createElement('canvas');c.width=512;c.height=96;const x=c.getContext('2d');x.fillStyle='#1c1418';x.fillRect(0,0,512,96);x.strokeStyle='#ffc21a';x.lineWidth=6;x.strokeRect(5,5,502,86);x.fillStyle='#ffc21a';x.font='800 54px "Baloo 2",system-ui,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('KATTA MARKET',256,52);const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t}
function kmBuild(){if(KM.g)return;const G0=new T.Group(),Y=ground(KM.x,KM.z);G0.position.set(KM.x,Y,KM.z);G0.rotation.y=KM.y;
  const wood=new T.MeshStandardMaterial({color:0x6b4426,roughness:.85}),dark=new T.MeshStandardMaterial({color:0x2a1b12,roughness:.9}),bx=(w,h_,d,m,x,y,z)=>{const o=new T.Mesh(new T.BoxGeometry(w,h_,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;G0.add(o);return o};
  bx(3.2,1.0,.6,wood,0,.5,.75);bx(3.3,.06,.72,dark,0,1.03,.75);bx(3.4,2.6,.12,dark,0,1.3,-1.35);for(const x of[-1.62,1.62])bx(.1,2.8,.1,wood,x,1.4,1.1);
  const aw=new T.Mesh(new T.BoxGeometry(3.6,.08,2.8),new T.MeshStandardMaterial({color:0xc9203a,roughness:.8}));aw.position.set(0,2.85,-.05);aw.rotation.x=-.12;G0.add(aw);
  for(let i=-3;i<=3;i+=2){const st=new T.Mesh(new T.BoxGeometry(.42,.09,2.82),new T.MeshStandardMaterial({color:0xfff3d6,roughness:.8}));st.position.set(i*.45,2.86,-.05);st.rotation.x=-.12;G0.add(st)}
  const sg=new T.Mesh(new T.PlaneGeometry(2.6,.5),new T.MeshBasicMaterial({map:kmSign()}));sg.position.set(0,3.25,1.3);G0.add(sg);
  bx(3.0,.06,.35,wood,0,1.15,-1.15);bx(3.0,.06,.35,wood,0,1.95,-1.15);
  SWD.forEach((w,i)=>{const s_=new T.Mesh(new T.BoxGeometry(.06,1.1,.02),new T.MeshStandardMaterial({color:w.c,emissive:w.e,emissiveIntensity:i?1.6:.2,metalness:.8,roughness:.2}));s_.position.set(-1.1+i*.55,2.0,-1.26);s_.rotation.z=.08;G0.add(s_);const hd=new T.Mesh(new T.BoxGeometry(.26,.05,.05),dark);hd.position.set(-1.1+i*.55,1.42,-1.24);G0.add(hd)});
  for(let i=0;i<3;i++){const cy=new T.Mesh(new T.CylinderGeometry(.13,.13,.55,12),new T.MeshStandardMaterial({color:i?0xc99a3c:0x62d2ff,metalness:.6,roughness:.35}));cy.position.set(-1.2+i*.32,1.46,-1.1);G0.add(cy)}
  const bl=new T.Mesh(new T.SphereGeometry(.09,10,8),new T.MeshBasicMaterial({color:0xffe2a0}));bl.position.set(0,2.55,.3);G0.add(bl);
  scene.add(G0);KM.g=G0;
  akLoad().then(({g:ge,m})=>{const a=new T.Mesh(ge,m);a.castShadow=true;a.position.set(0,0,-.05);G0.add(a);KM.ak=a}).catch(()=>{})}
const kmD=()=>Math.hypot(P.x-KM.x,P.z-KM.z);
let kmTk=0;function kmStep(dt){kmTk-=dt;if(kmTk<=0){kmTk=.5;const d=kmD();if(d<420&&!KM.g)kmBuild();if(KM.g)KM.g.visible=d<700}
  if(KM.ak){const a=KM.ak,d=kmD();a.scale.y=1+.006*Math.sin(performance.now()*.0021);let w=0;if(d<22){w=wrap(Math.atan2(P.x-KM.x,P.z-KM.z)-KM.y);w=clamp(w,-1.0,1.0)}a.rotation.y=damp(a.rotation.y,w,3,dt)}
  // you cannot ride through the stall
  if(KM.g&&G.mode==='play'){const dx=P.x-KM.x,dz=P.z-KM.z,d=Math.hypot(dx,dz);if(d<2.2&&d>.01&&!TN.on){P.x=KM.x+dx/d*2.2;P.z=KM.z+dz/d*2.2;P.v*=.5}}
  const show=G.mode==='play'&&!TN.on&&!(RC.st==='go'||RC.st==='count'||RC.st==='bet')&&kmD()<8;if(show!==KM.near){KM.near=show;$('akb').hidden=!show;if(show)sfx('good',.4)}}
const KMQ={get p(){return[KM.x,KM.z]}};
on('akb',()=>{if(G.mode!=='play')return;pause(true);$('paused').hidden=true;KM.from=1;ktOpen()});
addEventListener('keydown',e=>{if((e.key==='e'||e.key==='E')&&KM.near&&G.mode==='play'){e.preventDefault();$('akb').click()}});
/* the turning preview of a thing in the shop */
const PV={r:null,s:null,c:null,o:null,on:0,k:''};
function pvInit(){if(PV.r)return;const cv=$('ktcv');PV.r=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true});PV.r.setPixelRatio(Math.min(2,devicePixelRatio||1));PV.r.setSize(cv.clientWidth||300,cv.clientHeight||220,false);PV.r.outputEncoding=T.sRGBEncoding;PV.r.toneMapping=T.ACESFilmicToneMapping;
  PV.s=new T.Scene();PV.s.add(new T.HemisphereLight(0xfff3e0,0x30201a,1.1));const d=new T.DirectionalLight(0xffffff,1.4);d.position.set(2,3,4);PV.s.add(d);const d2=new T.DirectionalLight(0x8fd0ff,.6);d2.position.set(-3,1,-2);PV.s.add(d2);
  PV.c=new T.PerspectiveCamera(32,(cv.clientWidth||300)/(cv.clientHeight||220),.05,20);PV.c.position.set(0,.15,3.1);PV.c.lookAt(0,0,0)}
function pvSword(w,lv){const g0=new T.Group(),sh=new T.Shape();sh.moveTo(-.06,0);sh.lineTo(.06,0);sh.lineTo(.045,1.25);sh.lineTo(0,1.45);sh.lineTo(-.045,1.25);sh.closePath();
  const bg=new T.ExtrudeGeometry(sh,{depth:.012,bevelEnabled:true,bevelThickness:.008,bevelSize:.012,bevelSegments:1});bg.translate(0,0,-.006);
  const bl=new T.Mesh(bg,new T.MeshStandardMaterial({color:w.c,metalness:.9,roughness:.18,emissive:w.e,emissiveIntensity:Math.max(.25,w.i*1.4)}));g0.add(bl);
  const gd=new T.Mesh(new T.BoxGeometry(.42,.06,.09),new T.MeshStandardMaterial({color:0x8a8f96,metalness:.9,roughness:.3}));g0.add(gd);
  const hd=new T.Mesh(new T.CylinderGeometry(.035,.04,.36,10),new T.MeshStandardMaterial({color:0x2a1b12,roughness:.7}));hd.position.y=-.2;g0.add(hd);
  const pm=new T.Mesh(new T.SphereGeometry(.055,12,10),new T.MeshStandardMaterial({color:w.e,emissive:w.e,emissiveIntensity:1}));pm.position.y=-.4;g0.add(pm);
  if(w.i>.5){const gl=new T.Mesh(new T.PlaneGeometry(.5,1.7),new T.MeshBasicMaterial({color:w.e,transparent:true,opacity:.18,blending:T.AdditiveBlending,depthWrite:false}));gl.position.y=.72;g0.add(gl)}
  g0.position.y=-.5;g0.rotation.z=-.5;return g0}
function pvBelt(lv){const g0=new T.Group(),br=new T.MeshStandardMaterial({color:0x7a4a22,roughness:.7}),gold=new T.MeshStandardMaterial({color:0xd4a843,metalness:.85,roughness:.3});
  const t=new T.Mesh(new T.TorusGeometry(.55,.07,8,40),br);t.scale.set(1,1,.6);t.rotation.x=Math.PI/2;g0.add(t);const bk=new T.Mesh(new T.BoxGeometry(.2,.16,.05),gold);bk.position.set(0,0,.34);g0.add(bk);
  for(const sd of[-1,1]){const j=new T.Mesh(new T.CylinderGeometry(.08,.1,.32,14),new T.MeshStandardMaterial({color:0x9aa7b4,metalness:.8,roughness:.3}));j.position.set(sd*.42,-.05,-.22);g0.add(j);
    const f=new T.Mesh(new T.ConeGeometry(.07,.28,12),new T.MeshBasicMaterial({color:lv>0?0x62d2ff:0x445566,transparent:true,opacity:.85}));f.position.set(sd*.42,-.34,-.22);f.rotation.x=Math.PI;g0.add(f)}
  g0.rotation.x=.35;return g0}
function pvTaar(lv){const g0=new T.Group(),m=new T.MeshStandardMaterial({color:0x9aa7b4,metalness:.85,roughness:.3});const rl=new T.Mesh(new T.CylinderGeometry(.22,.22,.18,24),m);rl.rotation.z=Math.PI/2;rl.position.set(-.55,-.35,0);g0.add(rl);
  const cv=new T.CatmullRomCurve3([new T.Vector3(-.55,-.35,0),new T.Vector3(-.1,0,.1),new T.Vector3(.3,.35,-.05),new T.Vector3(.62+.1*lv,.55,0)]);g0.add(new T.Mesh(new T.TubeGeometry(cv,40,.012,6),new T.MeshStandardMaterial({color:0xdfe6ee,metalness:.6,roughness:.3})));
  const hk=new T.Mesh(new T.ConeGeometry(.07,.24,4),new T.MeshStandardMaterial({color:0xffd257,metalness:.9,roughness:.25,emissive:0xffae1a,emissiveIntensity:.25*lv}));hk.position.set(.66+.1*lv,.6,0);hk.rotation.z=-.9;g0.add(hk);return g0}
function pvTank(blue){const g0=new T.Group(),m=new T.MeshStandardMaterial({color:blue?0x3ab0ff:0xc99a3c,metalness:.7,roughness:.3});const b=new T.Mesh(new T.CylinderGeometry(.32,.32,1.0,28),m);g0.add(b);for(const y of[-.5,.5]){const c=new T.Mesh(new T.SphereGeometry(.32,24,12,0,Math.PI*2,0,Math.PI/2),m);c.position.y=y;if(y<0)c.rotation.x=Math.PI;g0.add(c)}
  const v=new T.Mesh(new T.CylinderGeometry(.07,.09,.22,12),new T.MeshStandardMaterial({color:0x9aa7b4,metalness:.9,roughness:.2}));v.position.y=.92;g0.add(v);const ga=new T.Mesh(new T.CylinderGeometry(.12,.12,.04,20),new T.MeshStandardMaterial({color:0xfffdf6,emissive:0xffffff,emissiveIntensity:.2}));ga.rotation.x=Math.PI/2;ga.position.set(0,.2,.32);g0.add(ga);g0.scale.setScalar(.8);return g0}
function pvShow(k,i){pvInit();if(PV.o){PV.s.remove(PV.o);PV.o.traverse(o=>{if(o.geometry)o.geometry.dispose();if(o.material)o.material.dispose()})}
  let o,n,t;if(k==='sw'){const w=SWD[i];o=pvSword(w);n=w.n;t=w.t+' · Vaar x'+w.d.toFixed(2)}else if(k==='cyl'){o=pvTank(1);n='Gas Cylinder';t='Ladaai poori gas se, aur ek baar phir full'}else{const u=UPD[k],l=AK[k];o=k==='belt'?pvBelt(l):k==='taar'?pvTaar(l):pvTank(0);n=u.n+' · Level '+l+'/'+u.p.length;t=u.t}
  PV.o=o;PV.s.add(o);PV.k=k+i;$('ktpn').textContent=n;$('ktpt').textContent=t;if(!PV.on){PV.on=1;requestAnimationFrame(pvLoop)}}
function pvLoop(now){if($('kt').hidden){PV.on=0;return}requestAnimationFrame(pvLoop);if(PV.o){PV.o.rotation.y=now*.0008;PV.r.render(PV.s,PV.c)}}
"""
i=s.index("on('psnd',()=>$('bsound').click());"); s=s[:i]+js+s[i:]
# the shop opens from the stall too, and goes back to the ride; list rows choose what the preview shows
g("function ktClose(){$('kt').hidden=true;$('menu').hidden=false;ktJeb();$('katta').focus()}","function ktClose(){$('kt').hidden=true;if(KM.from){KM.from=0;pause(false)}else{$('menu').hidden=false;$('katta').focus()}ktJeb()}")
g("function ktOpen(){ktSay(kpick(KSAY.hi));ktList();$('kt').hidden=false;$('menu').hidden=true;","function ktOpen(){ktSay(kpick(KSAY.hi));ktList();$('kt').hidden=false;if(!KM.from)$('menu').hidden=true;pvShow('sw',AK.sw);")
g("$('ktl').addEventListener('click',e=>{const b=e.target.closest('button[data-a]');if(!b)return;","$('ktl').addEventListener('click',e=>{const rw=e.target.closest('.kti');if(rw){for(const x of $('ktl').children)x.classList.toggle('sel',x===rw);if(rw.dataset.i!==undefined)pvShow('sw',+rw.dataset.i);else if(rw.dataset.k)pvShow(rw.dataset.k,0);else pvShow('cyl',0)}const b=e.target.closest('button[data-a]');if(!b)return;")
g("ktT=b.dataset.t;for(const x of $('kttab').children)x.setAttribute('aria-selected',x===b);ktList()","ktT=b.dataset.t;for(const x of $('kttab').children)x.setAttribute('aria-selected',x===b);ktList();pvShow(ktT==='sw'?'sw':ktT==='up'?'belt':'cyl',ktT==='sw'?AK.sw:0)")
# AKKI and his stall live in the world, the map shows a gold dot to him
g("stepCars(dt);stepFolk(dt);folkSep();stepCows(dt);gps(dt);","stepCars(dt);stepFolk(dt);folkSep();kmStep(dt);stepCows(dt);gps(dt);",2)
g("for(const[q_,f_]of[[G.job,'#c9203a'],[WP,'#12a5b8']])if(q_){","for(const[q_,f_]of[[G.job,'#c9203a'],[WP,'#12a5b8'],[TN.on||kmD()>900?null:KMQ,'#ffc21a']])if(q_){")
open(J,'w').write(s)
s=open(J).read()
a="if(!KM.from)$('menu').hidden=true;pvShow('sw',AK.sw);"
assert s.count(a)==1
s=s.replace(a,a+"if(AK.gift){AK.gift=0;const i=SWD.findIndex((w,j)=>j>0&&!AK.own.includes(j));if(i>0){AK.own.push(i);AK.sw=i;ktSay('Surprise! Ye lo '+SWD[i].n+', tumhare liye muft. Gazab lade bhai!');pvShow('sw',i)}else{purse(purse()+1000);ktSay('Surprise! Ye lo ₹1,000 inaam. Gazab lade bhai!')}AKS();ktList()}")
open(J,'w').write(s)
