H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---- manual is the default; automatic only when chosen (new key, so old saved 'easy' does not stick)
g("let CTL=store.get('lr-ctl')==='manual'?'manual':'easy';","let CTL=store.get('lr-ctl2')==='easy'?'easy':'manual';")
g("store.set('lr-ctl',c);","store.set('lr-ctl2',c);")
r('<option value="easy">Aasaan</option><option value="manual">Manual</option>','<option value="manual">Manual</option><option value="easy">Automatic</option>')
g("$('bctl').textContent='Control: '+(e?'Aasaan':'Manual');","$('bctl').textContent='Control: '+(e?'Automatic':'Manual');")
# ---- nitro in two steps: first press 1x on half the tank, second press 2x on the rest
g("const A={off:0,","const NIB=()=>NI.on?NI.lv>1?1.75:1:0;const A={off:0,")
g("NI={f:.5,on:false,miss:0};","NI={f:.5,on:false,miss:0,lv:0,b:0};")
g("function nitro(){if(TN.on)return;if(G.mode!=='play')return;if(NI.on){NI.on=false;return}if(NI.f<.2){toast('Nitro bharne do',true,800);return}NI.on=true;G.shake=Math.max(G.shake,.34)}",
  "function nitro(){if(TN.on)return;if(G.mode!=='play')return;if(NI.on){if(NI.lv<2&&NI.f>.06){NI.lv=2;G.shake=Math.max(G.shake,.55);toast('Nitro 2x!',false,700);shot('n_start',.8,1.25,null,0,.16)}else{NI.on=false;NI.lv=0}return}if(NI.f<.2){toast('Nitro bharne do',true,800);return}NI.on=true;NI.lv=1;NI.b=Math.min(NI.f,.5);G.shake=Math.max(G.shake,.34)}")
g("if(NI.on){NI.f-=dt/3.4;if(NI.f<=0||ub)NI.on=false}","if(NI.on){const d=NI.lv>1?dt/2.4:dt/6.4;NI.f-=d;NI.b-=d;if(NI.f<=0||ub||NI.lv<2&&NI.b<=0){NI.on=false;NI.lv=0}}")
g("const boost=NI.on?1:0,top=F.top*BS.top/3.6*(1+.34*boost);","const boost=NIB(),top=F.top*BS.top/3.6*(1+.34*boost);")
g("I.nf=damp(I.nf||0,NI.on?1:0,5,dt);","I.nf=damp(I.nf||0,NI.on?NI.lv>1?1.7:1:0,5,dt);")
g("$('speed').classList.toggle('fast',NI.on)}","$('speed').classList.toggle('fast',NI.on);$('nit').classList.toggle('x2',NI.on&&NI.lv>1);const nb=$('nblur');nb.className=G.mode==='play'&&NI.on&&!calm?NI.lv>1?'b2':'b1':''}")
r('<div id="lap" aria-hidden="true"','<div id="nblur" aria-hidden="true"></div><div id="lay" role="dialog" aria-label="Button khiskao" hidden><p>Button ko ungli se pakad kar khiskao</p><div class="row"><button id="lyok" class="go">Save</button><button id="lyrs">Reset</button><button id="lyno">Chhodo</button></div></div>\n<div id="lap" aria-hidden="true"')
r('<button id="pfeel">Feel</button>','<button id="pfeel">Feel</button><button id="play2">Buttons khiskao</button>')
css='''<style>
#nblur{position:fixed;inset:0;pointer-events:none;opacity:0;transition:opacity .35s;-webkit-backdrop-filter:blur(1.8px);backdrop-filter:blur(1.8px);-webkit-mask:radial-gradient(ellipse 62% 58% at 50% 56%,transparent 45%,#000 100%);mask:radial-gradient(ellipse 62% 58% at 50% 56%,transparent 45%,#000 100%)}
#nblur.b1{opacity:.85}#nblur.b2{opacity:1;-webkit-backdrop-filter:blur(3.6px);backdrop-filter:blur(3.6px);-webkit-mask:radial-gradient(ellipse 55% 50% at 50% 56%,transparent 35%,#000 95%);mask:radial-gradient(ellipse 55% 50% at 50% 56%,transparent 35%,#000 95%)}
.touch #nit.x2{--c:#ff3d6e}.touch #hud #pedals #nit.x2{background:rgba(255,40,90,.45);box-shadow:0 0 30px rgba(255,60,110,.75)}#pedals #nit.x2{background:#ff2d6a}
#play2{display:none}.touch #play2{display:block;grid-column:1/-1}
#lay{position:fixed;left:50%;top:max(12px,env(safe-area-inset-top));transform:translateX(-50%);z-index:9;background:rgba(20,17,27,.92);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:10px 14px;text-align:center;width:max-content;max-width:94vw}
#lay p{margin:0 0 8px;font-size:13.5px;font-weight:700}#lay .row{gap:8px;justify-content:center;flex-wrap:nowrap}#lay button{min-height:40px;font-size:14px;padding:6px 14px;border-radius:10px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.2);color:#fff;box-shadow:none}#lay #lyok{background:#d8243f;border:0}
.lay #hud{pointer-events:none}.lay #hud .mv{pointer-events:auto!important;outline:2px dashed rgba(255,207,74,.9);outline-offset:4px;cursor:grab;animation:lyw 1.2s ease-in-out infinite alternate}.lay #hud .mv.drag{outline-style:solid;cursor:grabbing;animation:none}@keyframes lyw{to{outline-color:rgba(255,255,255,.4)}}.lay #toast,.lay #dhint,.lay #nblur{display:none}
@media(prefers-reduced-motion:reduce){#nblur{transition:none}.lay #hud .mv{animation:none}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
# ---- buttons the player can move and keep
js=r"""
/* ---- your own button places: pause, Buttons khiskao, drag, Save. One layout per control kind and per screen shape */
const LY={on:0,d:null,old:null};
const lyIds=()=>TN.on?['dtt','dta','dtx','dtg']:['horn','lat','jan','nit','brk','drf','gas'];
const lyKey=()=>'lr-lay-'+(TN.on?'dev':CTL)+(innerHeight>innerWidth?'-p':'-l');
function lyPut(id,c){const e=$(id);if(!c){for(const k of['left','top','right','bottom'])e.style.removeProperty(k);return}const w=e.offsetWidth||60,hh=e.offsetHeight||60;e.style.setProperty('left',(c[0]*innerWidth-w/2).toFixed(1)+'px','important');e.style.setProperty('top',(c[1]*innerHeight-hh/2).toFixed(1)+'px','important');e.style.setProperty('right','auto','important');e.style.setProperty('bottom','auto','important')}
function lyApply(){if(!document.body.classList.contains('touch'))return;const L=store.get(lyKey())||{};for(const id of['dtt','dta','dtx','dtg','horn','lat','jan','nit','brk','drf','gas'])lyPut(id,null);for(const id of lyIds())if(L[id])lyPut(id,L[id])}
function lyNow(){const L={};for(const id of lyIds()){const e=$(id);if(!e.offsetParent)continue;const b=e.getBoundingClientRect();L[id]=[+((b.left+b.width/2)/innerWidth).toFixed(4),+((b.top+b.height/2)/innerHeight).toFixed(4)]}return L}
function lyOpen(){LY.on=1;LY.old=store.get(lyKey())||null;$('paused').hidden=true;$('lay').hidden=false;document.body.classList.add('lay');for(const id of lyIds())$(id).classList.add('mv');toast('',false,1)}
function lyClose(keep){if(keep)store.set(lyKey(),lyNow());else{store.set(lyKey(),LY.old);lyApply()}LY.on=0;LY.d=null;document.body.classList.remove('lay');$('lay').hidden=true;for(const e of document.querySelectorAll('.mv'))e.classList.remove('mv','drag');$('paused').hidden=false;if(keep)toast('Button ki jagah save ho gayi',false,1300)}
addEventListener('pointerdown',e=>{if(!LY.on)return;const b=e.target.closest&&e.target.closest('.mv');if(!b)return;e.preventDefault();e.stopImmediatePropagation();const r=b.getBoundingClientRect();LY.d={b,id:e.pointerId,dx:e.clientX-(r.left+r.width/2),dy:e.clientY-(r.top+r.height/2)};b.classList.add('drag');try{b.setPointerCapture(e.pointerId)}catch{}},true);
addEventListener('pointermove',e=>{const d=LY.d;if(!LY.on||!d||e.pointerId!==d.id)return;e.preventDefault();e.stopImmediatePropagation();const r=d.b.getBoundingClientRect(),m=8;lyPut(d.b.id,[clamp(e.clientX-d.dx,r.width/2+m,innerWidth-r.width/2-m)/innerWidth,clamp(e.clientY-d.dy,r.height/2+m,innerHeight-r.height/2-m)/innerHeight])},true);
for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{const d=LY.d;if(!LY.on||!d||e.pointerId!==d.id)return;e.stopImmediatePropagation();d.b.classList.remove('drag');LY.d=null},true);
addEventListener('click',e=>{if(LY.on&&e.target.closest&&e.target.closest('.mv')){e.preventDefault();e.stopImmediatePropagation()}},true);
on('play2',lyOpen);on('lyok',()=>lyClose(1));on('lyno',()=>lyClose(0));on('lyrs',()=>{store.set(lyKey(),null);lyApply()});
addEventListener('resize',()=>setTimeout(lyApply,60));
"""
g("on('psnd',()=>$('bsound').click());",js.replace('\\','\\\\') and "on('psnd',()=>$('bsound').click());")
i=s.index("on('psnd',()=>$('bsound').click());"); s=s[:i]+js+s[i:]
# apply layout when control kind changes and when a ride or a fight starts; leave edit mode on resume
g("function setCtl(c){CTL=c;","function setCtl(c){CTL=c;setTimeout(()=>lyApply(),0);")
g("document.body.classList.add('devyudh');","document.body.classList.add('devyudh');setTimeout(lyApply,0);")
g("function tnOff(){","function tnOff(){setTimeout(lyApply,0);")
open(J,'w').write(s)
