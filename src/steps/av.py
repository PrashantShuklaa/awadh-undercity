# Apna Rider (av.js): name, rider, jacket/shirt colour, topi, chashma, gamchha
H='/home/claude/game/head.html'; h=open(H).read()
def hr(a,b):
    global h; assert h.count(a)==1,a[:60]; h=h.replace(a,b)
hr('<label class="from" for="rider"><span class="lb">Rider</span> <select id="rider" aria-label="Rider"></select></label>','<label class="from" for="rider"><span class="lb">Rider</span> <select id="rider" aria-label="Rider"></select></label><button id="avb" class="from avb" type="button"><span class="lb">Apna rider</span><b>Sajao ✨</b></button>')
hr('<div id="paused" class="sheet" hidden>','''<div id="avs" class="sheet" hidden><div class="card avc"><h2>Apna Rider</h2><div class="avw"><div class="avpw"><canvas id="avpv" aria-label="Rider ko ungli se ghumao, do ungliyon se zoom karo"></canvas><div class="avpb"><button id="avsp" type="button" aria-label="Ghoomna rok/chalu">⏸</button><button id="avzo" type="button" aria-label="Chhota karo">−</button><button id="avzi" type="button" aria-label="Bada karo">+</button></div><p class="avt">Ungli se ghumao · do ungli se zoom · double tap se wapas</p></div><div class="avf">
<label class="avl">Naam<input id="avn" maxlength="12" placeholder="Apna naam likho" autocomplete="nickname"></label>
<div class="avl">Rider<div id="avr" class="avrow"></div></div>
<div class="avl">👕 Shirt / jacket<div id="avj" class="avrow"></div></div>
<div class="avl">👖 Lower / pant<div id="avs2" class="avrow"></div></div>
<div class="avl">🧢 Topi<div id="avt" class="avrow"></div></div>
<div class="avl">🕶️ Chashma<div id="avc" class="avrow"></div></div>
<div class="avl">🧣 Gamchha<div id="avg" class="avrow"></div></div>
<p class="avh">Ye sab Raat-e-Qayamat mein tumhare upar dikhega. Doston ke saath khelne mein yahi naam dikhega.</p>
</div></div><button class="go" id="avok">Ho gaya</button></div></div>
<div id="paused" class="sheet" hidden>''')
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
#menu .avb{cursor:pointer;text-align:left;font:inherit;color:inherit}
#menu .avb b{display:block;font-weight:800;color:#ffc21a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:9em}
#avs{z-index:40;background:rgba(10,8,14,.55)}
#avs .avc{width:min(860px,96vw);max-height:94vh;overflow:auto;padding:16px 18px}
#avs h2{margin:0 0 10px}
#avs .avw{display:grid;grid-template-columns:minmax(150px,34%) 1fr;gap:16px;align-items:start}
#avs .avpw{position:sticky;top:0}#avs .avpb{position:absolute;right:8px;bottom:34px;display:flex;gap:6px}#avs .avpb button{width:34px;height:34px;border-radius:50%;border:1px solid rgba(255,255,255,.35);background:rgba(0,0,0,.45);color:#fff;font:800 17px Outfit,system-ui,sans-serif;cursor:pointer;line-height:1}#avs .avt{margin:6px 0 0;font-size:11px;opacity:.7;text-align:center}
#avpv{touch-action:none;cursor:grab;width:100%;aspect-ratio:3/4;border-radius:14px;background:radial-gradient(circle at 50% 35%,#4a3a52,#201a26);display:block}
#avs .avf{display:grid;gap:10px}
#avs .avl{display:grid;gap:6px;font-weight:700;font-size:14px}
#avs input{font:600 16px Outfit,system-ui,sans-serif;padding:9px 12px;border-radius:10px;border:1px solid #cfc3ad;background:#fff;color:#221a12}
#avs .avrow{display:flex;flex-wrap:wrap;gap:7px}
#avs .avrow button{font:700 13px Outfit,system-ui,sans-serif;padding:7px 12px;border-radius:999px;border:1px solid #d8cdb8;background:#f1ebe0;color:#2b2118;cursor:pointer;line-height:1.2}
#avs .avrow button[aria-pressed=true]{background:#ffc21a;color:#2a1a00;border-color:#ffc21a}
#avs .avrow .sw{flex:none;width:30px;height:30px;min-height:0;max-height:30px;font-size:0;line-height:0;box-sizing:border-box;padding:0;border-radius:50%;border:2px solid rgba(0,0,0,.18);background:var(--c)}
#avs .avrow .sw[aria-pressed=true]{background:var(--c);outline:3px solid #ffc21a;outline-offset:2px}
#avs .avrow .th{padding:2px;width:46px;height:46px;border-radius:10px;background:#fff}#avs .avrow .th i{display:block;width:64px;height:64px;transform:scale(.65);transform-origin:0 0;background-image:url(data/avthumb.webp);background-repeat:no-repeat}#avs .avrow .th[aria-pressed=true]{background:#fff;outline:3px solid #ffc21a;outline-offset:1px}
#avs .avh{margin:2px 0 0;font-size:12px;opacity:.75}
#avs #avok{margin-top:12px;width:100%}
@media (max-height:480px){#avs .avc{padding:10px 12px}#avs .avw{grid-template-columns:minmax(120px,28%) 1fr;gap:10px}#avs .avf{gap:6px}#avs .avrow .sw{width:26px;height:26px;max-height:26px}#avs h2{font-size:18px;margin-bottom:6px}}
@media (max-width:560px){#avs .avw{grid-template-columns:1fr}#avs .avpw{position:relative}#avpv{max-height:38vh;margin:auto;height:38vh}}
</style>'''+h[_i:]
open(H,'w').write(h)
J=open('/home/claude/imp50/av.js').read()
r("function palDown(u,side,",J+"\nfunction palDown(u,side,")
# clothes colour in the flying-body shader: chest and arms, not skin
r("FLYM.onBeforeCompile=s=>{b0(s);s.vertexShader=s.vertexShader.replace('attribute vec4 col;','attribute vec4 fb,fw;attribute float ff;uniform mat4 uK[15];uniform vec4 uW;attribute vec4 col;')",
  "FLYM.onBeforeCompile=s=>{b0(s);s.vertexShader=s.vertexShader.replace('attribute vec4 col;','attribute vec4 fb,fw;attribute float ff,hm;uniform mat4 uK[15];uniform vec4 uW,uHc,uHc2;varying float vCl,vPm,vHm;varying vec3 vRp,vRn;varying vec4 vBw;uniform vec4 uRg;float avB(float b){return (abs(b-1.)<.5||abs(b-3.)<.5||abs(b-4.)<.5||abs(b-6.)<.5||abs(b-7.)<.5||b<.5)?1.:0.;}float avI(float b,float a,float c){return (abs(b-a)<.5||abs(b-c)<.5)?1.:0.;}float avW(float a,float c){return avI(fb.x,a,c)*fw.x+avI(fb.y,a,c)*fw.y+avI(fb.z,a,c)*fw.z+avI(fb.w,a,c)*fw.w;}attribute vec4 col;')")
r("vec3 NN=normal;{vec3 q=transformed;mat4 S=uK[int(fb.x+.5)]*fw.x","vec3 NN=normal;vRp=position;vHm=hm;vRn=normal;vBw=vec4(avW(3.,4.),avW(6.,7.),avW(9.,10.),avW(12.,13.));vCl=(avB(fb.x)*fw.x+avB(fb.y)*fw.y+avB(fb.z)*fw.z+avB(fb.w)*fw.w)*smoothstep(uRg.x-.14,uRg.x-.08,position.y);vPm=(avW(0.,0.)+vBw.z+vBw.w)*(1.-step(uRg.x+.08,position.y));{vec3 q=transformed;float hx=hm>.5?uHc.x-.07:uHc.x;if(uHc.y>0.&&avW(2.,2.)>.5&&q.y>hx){q.y=hx+(q.y-hx)*uHc.y;q.x=uHc.z+(q.x-uHc.z)*uHc.w;q.z=uHc2.x+(q.z-uHc2.x)*uHc.w;}mat4 S=uK[int(fb.x+.5)]*fw.x")
r("s.fragmentShader=s.fragmentShader.replace('#ifdef RIDE\\ne+=','#ifdef FLY\\ne+=')};FLYM.customProgramCacheKey=()=>'flym'}",
  "s.fragmentShader=s.fragmentShader.replace('#ifdef RIDE\\ne+=','#ifdef FLY\\ne+=').replace('#include <common>','#include <common>\\nuniform sampler2D uGt;uniform vec4 uRg,uRg2,uRg3,uTf,uTb,uTc,uTs,uPf,uPb,uPc,uPs;uniform vec3 uSk,uHr,uFk;uniform vec4 uHc2;varying float vCl,vPm,vHm;varying vec3 vRp,vRn;varying vec4 vBw;').replace('diffuseColor.rgb=tx*vC.rgb;','if(vHm>.02&&uHc2.z>.5&&vRn.z>.25&&vRp.y<uRg.y+.2)tx=mix(tx,uFk*mix(.92,1.,vRn.y),smoothstep(.05,.6,vHm)*smoothstep(.25,.55,vRn.z));if(vHm>.5){{float an=atan(vRp.x,vRp.z-uHc2.x);tx=mix(tx,uHr*(.62+.45*sin(an*110.+sin(vRp.y*70.)*3.)+.15*sin(vRp.y*300.+an*13.))*(.85+.3*fract(sin(dot(floor(vRp*400.),vec3(12.9,78.2,37.7)))*43758.5)),smoothstep(.88,1.,vHm));}}if(uTs.y+uPs.y>0.){vec2 q=vRp.xy;bool fr=vRn.z>=0.;float J0=uRg.x,J2=uRg.y,lo=dot(tx,vec3(.3,.59,.11)),shd=mix(1.,clamp(lo/.30,.6,1.3),.35);vec4 G=vec4(0.);float use=0.,isk=0.;if(uTs.y>0.&&vCl>.05){float aP=vBw.x,aN=vBw.y,arm=aP+aN;vec2 Q=q;if(arm>.05){float sg=aP>aN?1.:-1.;vec2 S=vec2(sg*uRg.z,uRg.w),W=vec2(sg*uRg2.x,uRg2.y),d=normalize(W-S),n=vec2(-d.y,d.x);if(n.x*sg<0.)n=-n;Q=mix(q,vec2(sg*.2+dot(q-S,n)*sg,uRg.w-.03-max(dot(q-S,d),0.)),smoothstep(.15,.6,arm));}  float v=clamp((J2+.01-Q.y)/(J2+.01-(J0-.10)),0.,1.);float u=fr?uTc.x+(Q.x+.2)/.4*(uTc.y-uTc.x):uTc.z+(-Q.x+.2)/.4*(uTc.w-uTc.z);vec4 R=fr?uTf:uTb;float m0=fr?(uTc.x+uTc.y)*.5:(uTc.z+uTc.w)*.5;vec4 c=texture2D(uGt,R.xy+clamp(vec2(u,v),.003,.997)*R.zw);if(c.a<.5&&!(arm>.5&&uTs.x>.5&&Q.y<uRg.w-.08)){c=texture2D(uGt,R.xy+clamp(vec2(mix(m0,u,.8),v),.003,.997)*R.zw);if(c.a<.5)c=texture2D(uGt,R.xy+clamp(vec2(mix(m0,u,.6),v+.06),.003,.997)*R.zw);}  if(c.a>.5){G=c;use=vCl;}else if(arm>.5&&uTs.x>.5&&uTs.x<1.5&&Q.y<uRg.w-.08){G=vec4(uSk,1.);use=vCl;isk=1.;}}if(use<.5&&uPs.y>0.&&vPm>.3){float lP=vBw.z,lN=vBw.w,leg=lP+lN;vec2 Q=q;if(leg>.5){float sg=lP>lN?1.:-1.;vec2 S=vec2(sg*uRg2.z,J0),W=vec2(sg*uRg3.x,uRg2.w),d=normalize(W-S),n=vec2(-d.y,d.x);if(n.x*sg<0.)n=-n;Q=vec2(sg*uRg2.z+dot(q-S,n)*sg,J0-dot(q-S,d));}  float H=uRg2.z,v=clamp((J0+.07-Q.y)/(J0+.07-(uRg2.w+.02)),0.,1.);float u=fr?uPc.x+(Q.x+H)/(2.*H)*(uPc.y-uPc.x):uPc.z+(-Q.x+H)/(2.*H)*(uPc.w-uPc.z);vec4 R=fr?uPf:uPb;vec4 c=texture2D(uGt,R.xy+clamp(vec2(u,v),.003,.997)*R.zw);  if(c.a>.5){G=c;use=min(1.,vPm);}}if(use>0.)tx=mix(tx,G.rgb*mix(shd,1.,isk),clamp(use,0.,1.)*(1.-sk));}\\ndiffuseColor.rgb=tx*vC.rgb;')};FLYM.customProgramCacheKey=()=>'flym'}")
r("un={uK:{value:Array.from({length:15},()=>new T.Matrix4())},uW:{value:new T.Vector4()},uy:{value:tx}}","un={uK:{value:Array.from({length:15},()=>new T.Matrix4())},uW:{value:new T.Vector4()},uy:{value:tx},uGt:{value:null},uRg:{value:new T.Vector4(0,9,0,0)},uRg2:{value:new T.Vector4()},uRg3:{value:new T.Vector4()},uTf:{value:new T.Vector4()},uTb:{value:new T.Vector4()},uTc:{value:new T.Vector4()},uTs:{value:new T.Vector4()},uPf:{value:new T.Vector4()},uPb:{value:new T.Vector4()},uPc:{value:new T.Vector4()},uPs:{value:new T.Vector4()},uSk:{value:new T.Color()},uHc:{value:new T.Vector4()},uHc2:{value:new T.Vector4()},uHr:{value:new T.Color()},uFk:{value:new T.Color(.7,.5,.4)}}")
r("scene.add(f.tag)}return f}","scene.add(f.tag)}avHair(f);return f}")
r("f.gear.matrix.copy(K[0]);f.gear.matrixWorldNeedsUpdate=true;","f.gear.matrix.copy(K[0]);f.gear.matrixWorldNeedsUpdate=true;avPose(f);")
r("function show(){ // one finished picture","function show(){show0();if(AV.open)avDraw()}\nfunction show0(){ // one finished picture")

open('/home/claude/game/game.js','w').write(s)
