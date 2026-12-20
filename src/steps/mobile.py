# phones: 2-D joystick (up race, down brake, sideways steer), camera + fullscreen buttons, "phone ghumao", no zoom gestures, Low/Medium/High graphics
H='/home/claude/game/head.html'; h=open(H).read()
def hr(a,b,n=1):
    global h; assert h.count(a)==n,(a[:60],h.count(a)); h=h.replace(a,b)
CAM='<button id="cam" aria-label="Camera badlo"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3l2-2.5h6L17 8h3v11H4ZM12 16.5a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7Z"/></svg><span>Camera</span></button>'
hr('<div id="pedals"><button id="horn"','<div id="pedals">'+CAM+'<button id="horn"')
hr('<button id="bpause" aria-label="Pause">','<button id="bfs" aria-label="Fullscreen" hidden><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg><span>Full</span></button><button id="bpause" aria-label="Pause">')
hr('<option value="easy">Automatic</option></select></label></div>','<option value="easy">Automatic</option></select></label><label class="from" for="gfx"><span class="lb">Graphics</span> <select id="gfx" aria-label="Graphics"><option value="low">Low</option><option value="med">Medium</option><option value="high">High</option></select></label></div>')
_b=h.find('<body');_b=h.find('>',_b)+1;h=h[:_b]+'<div id="rot" role="alert"><div class="rc"><svg class="rph" viewBox="0 0 64 64" aria-hidden="true"><rect class="ph" x="22" y="10" width="20" height="36" rx="4"/><circle cx="32" cy="41" r="1.6"/><path class="ar" d="M50 40a20 20 0 0 1-14 14m0 0 5 1m-5-1 2-5"/></svg><b>Rotate your phone</b><span>Landscape mein khelo</span><button id="rotgo" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg>Full screen<small>Recommended</small></button></div></div>'+h[_b:]
_i=h.rfind('</style>')+8; h=h[:_i]+'''<style>
/* ===== phones ===== */
html,body{overscroll-behavior:none;-webkit-text-size-adjust:100%}
.touch,.touch *{-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}
.touch{-webkit-user-select:none;user-select:none}.touch canvas{touch-action:none}
#rot{display:none;position:fixed;inset:0;z-index:2147483000;align-items:center;justify-content:center;padding:20px;background:rgba(8,11,20,.38);-webkit-backdrop-filter:blur(2px);backdrop-filter:blur(2px)}
#rot .rc{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:18px 20px 16px;border-radius:20px;background:rgba(17,15,25,.82);border:1px solid rgba(255,255,255,.16);box-shadow:0 14px 40px rgba(0,0,0,.45);color:#fff;max-width:280px}
#rot b{font:800 19px "Baloo 2",system-ui,sans-serif}#rot span{font:500 13px system-ui,sans-serif;color:#b9c1d6}
#rot .rph{width:62px;height:62px;fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
#rot .rph circle{fill:#fff;stroke:none}#rot .rph .ar{stroke:#ffc21a}
#rot .rph .ph,#rot .rph circle{transform-origin:32px 28px;animation:rph 2s ease-in-out infinite}
@keyframes rph{0%,20%{transform:rotate(0)}55%,85%{transform:rotate(-90deg)}100%{transform:rotate(0)}}
#rot button{margin-top:8px;display:grid;grid-template-columns:auto auto;align-items:center;column-gap:8px;min-height:48px;padding:6px 20px;border-radius:999px;border:0;background:#ffc21a;color:#1b1300;font:800 16px "Baloo 2",system-ui,sans-serif;cursor:pointer}
#rot button svg{grid-row:span 2;width:20px;height:20px;fill:none;stroke:#1b1300;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#rot button small{grid-column:2;font:600 11px system-ui,sans-serif;opacity:.75;line-height:1;margin-top:-2px}
#rot button[hidden]{display:none}
@media (orientation:portrait){.touch #rot{display:flex}}
/* joystick: a round base that comes to the thumb */
.touch:not(.easy) #stick{width:150px;height:150px;border-radius:50%;left:calc(30px + env(safe-area-inset-left));bottom:calc(26px + env(safe-area-inset-bottom));background:rgba(255,253,246,.16);border:3px solid rgba(255,253,246,.55);box-shadow:inset 0 0 0 26px rgba(255,253,246,.06)}
.touch:not(.easy) #stick i{width:66px;height:66px;margin:-33px;background:rgba(255,253,246,.62);border:3px solid rgba(28,20,24,.7)}
.touch:not(.easy) #stick.on{background:rgba(255,253,246,.24)}
.touch:not(.easy) #stick::before,.touch:not(.easy) #stick::after{content:"▲";position:absolute;left:50%;transform:translateX(-50%);top:6px;font-size:13px;color:rgba(255,253,246,.8)}
.touch:not(.easy) #stick::after{content:"▼";top:auto;bottom:6px}
.touch:not(.easy) #pad{width:46%;height:62%}
.touch:not(.easy) #gas,.touch:not(.easy) #brk{display:none}
/* right thumb: big, see-through */
.touch #hud #pedals button{opacity:.78}.touch #hud #pedals button.dn{opacity:1}
.touch:not(.easy) #hud #pedals #gas,.touch:not(.easy) #hud #pedals #brk{display:none}
.touch:not(.easy) #hud #pedals #nit{right:calc(20px + env(safe-area-inset-right));bottom:22px;width:88px;height:88px}
.touch:not(.easy) #hud #pedals #drf{right:calc(124px + env(safe-area-inset-right));bottom:16px;width:74px;height:74px}
.touch:not(.easy) #hud #pedals #jan{right:calc(26px + env(safe-area-inset-right));bottom:132px;width:72px;height:72px}
.touch:not(.easy) #hud #pedals #lat{left:auto;right:calc(114px + env(safe-area-inset-right));bottom:108px;width:66px;height:66px}
.touch:not(.easy) #hud #pedals #horn{right:calc(212px + env(safe-area-inset-right));bottom:18px;width:56px;height:56px}
.touch #hud #pedals #cam{right:calc(34px + env(safe-area-inset-right));bottom:228px;width:50px;height:50px}
.touch.easy #hud #pedals #cam{right:auto;left:calc(20px + env(safe-area-inset-left));bottom:auto;top:calc(var(--st,12px) + 150px)}
@media(max-height:390px){.touch:not(.easy) #stick{width:128px;height:128px}.touch:not(.easy) #hud #pedals #nit{width:80px;height:80px}.touch:not(.easy) #hud #pedals #jan{bottom:116px;width:64px;height:64px}.touch:not(.easy) #hud #pedals #lat{bottom:98px;right:calc(104px + env(safe-area-inset-right));width:60px;height:60px}.touch:not(.easy) #hud #pedals #drf{right:calc(112px + env(safe-area-inset-right));width:68px;height:68px}.touch:not(.easy) #hud #pedals #horn{right:calc(194px + env(safe-area-inset-right));width:52px;height:52px}.touch #hud #pedals #cam{bottom:200px;width:46px;height:46px}}
/* short landscape phones: modes as a slim column so the pickers stay on screen */
@media(orientation:landscape) and (max-height:430px) and (max-width:700px){#menu{gap:6px!important;padding:8px max(12px,env(safe-area-inset-right)) 10px max(12px,env(safe-area-inset-left))!important;overflow-y:auto!important}#menu h1{font-size:26px!important}#menu header{display:block!important}#menu header p#mtag{font-size:12px!important;margin-top:2px!important}#modes{gap:5px!important;width:min(230px,38vw)!important;display:flex!important;flex-direction:column!important}#modes button{min-height:40px!important;padding:5px 12px!important}#modes button b{font-size:15px!important}#modes button span{display:none!important}#menu footer{display:flex!important;flex-wrap:wrap!important;gap:6px!important;align-items:center!important}#menu .picks{display:flex!important;flex-wrap:wrap!important;padding:4px!important;gap:4px!important;width:auto!important;max-width:100%!important}#menu footer{position:static!important;width:auto!important;max-width:100%!important;margin:0!important}#menu header .lk{margin-top:4px!important;min-height:30px!important}#menu .picks .lb{display:none!important}#menu .picks .from{padding:2px 6px!important;margin:0!important}#menu .picks select{font-size:13px!important;max-width:92px!important;min-height:36px!important}#menu #mdf button{padding:3px 7px!important;font-size:12.5px!important;min-height:36px!important}#menu .gorow{flex-wrap:nowrap!important;position:fixed!important;right:max(12px,env(safe-area-inset-right))!important;top:52px!important;bottom:auto!important;margin:0!important;gap:8px!important}#menu header p#mtag{display:none!important}#menu #start{min-width:0!important;min-height:46px!important;font-size:13px!important;padding:6px 12px!important;white-space:nowrap}#menu .kt{min-height:46px!important}#menu .credit{top:6px!important;bottom:auto!important;right:8px!important;font-size:10px!important}#menu .keys{display:none!important}}
.touch #hud #sys{display:flex!important;gap:8px;align-items:center}.touch #hud #sys #bfs:not([hidden]){display:grid;place-items:center;position:relative;width:36px;min-height:36px;height:36px;padding:0;border-radius:50%;background:var(--gl);border:1px solid var(--ln);color:#fff}.touch #hud #sys #bfs span{display:none}.touch #hud #sys #bfs svg{display:block;width:18px;height:18px;fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.touch:not(.easy) #hud #pedals #cam{right:calc(206px + env(safe-area-inset-right));bottom:96px}
@media(max-height:390px){.touch:not(.easy) #hud #pedals #cam{right:calc(186px + env(safe-area-inset-right));bottom:84px}}
.touch #paused .card{max-height:calc(100dvh - 20px);overflow-y:auto;-webkit-overflow-scrolling:touch}
@media(max-height:430px){.touch #paused .card{padding:10px 14px!important}.touch #paused h2{font-size:18px!important}.touch #paused p{margin-bottom:6px!important}.touch #paused .row{gap:6px!important}.touch #paused button{min-height:40px!important;padding-top:4px!important;padding-bottom:4px!important}}
.touch #radio{background:rgba(6,8,14,.30)!important;align-items:flex-start!important;padding-top:max(14px,env(safe-area-inset-top))!important}
.touch #radio .card{width:min(360px,64vw)!important;max-width:360px!important;max-height:calc(100dvh - 28px)!important;overflow:auto!important;padding:12px 14px 12px!important;border-radius:18px!important;background:rgba(17,15,25,.9)!important;color:#fff!important;border:1px solid rgba(255,255,255,.14)!important;box-shadow:0 14px 40px rgba(0,0,0,.5)!important;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
.touch #radh{font:800 18px/1.1 "Baloo 2",system-ui,sans-serif!important;color:#ffcf4a!important;margin:0 0 8px!important;letter-spacing:.02em}
.touch #radst{display:flex!important;flex-wrap:wrap!important;gap:6px!important;margin:0!important}
.touch #radst button{min-height:34px!important;padding:3px 12px!important;font:700 13px/1 "Baloo 2",system-ui,sans-serif!important;border-radius:999px!important;background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.2)!important;color:#fff!important;box-shadow:none!important}
.touch #radst button[aria-pressed=true]{background:#ffc21a!important;color:#1b1300!important;border-color:#ffc21a!important}
.touch #radnow{font:600 12.5px/1.3 system-ui,sans-serif!important;color:#cfd5e4!important;margin:8px 0 6px!important;min-height:0!important}.touch #radnow:not(:empty)::before{content:"♪ ";color:#ffc21a}
.touch #radio .vl{display:flex!important;align-items:center!important;gap:10px!important;font:600 12px system-ui,sans-serif!important;color:#9aa4bd!important;margin:0 0 8px!important;white-space:nowrap}.touch #radv{flex:1!important;width:auto!important}.touch #radv{height:26px!important;accent-color:#ffc21a!important}
.touch #radio .my{border-top:1px solid rgba(255,255,255,.14)!important;padding-top:8px!important;margin-bottom:10px!important}
.touch #radio .my .row{display:flex!important;gap:6px!important}.touch #radio .my button{min-height:34px!important;padding:3px 12px!important;font:700 13px/1 "Baloo 2",system-ui,sans-serif!important;border-radius:999px!important;background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.2)!important;color:#fff!important;box-shadow:none!important}
.touch #radio .my p{font-size:11px!important;line-height:1.3!important;color:#9aa4bd!important;margin:6px 0 0!important}
.touch #rclose{width:100%!important;min-height:38px!important;border-radius:12px!important;font:800 15px "Baloo 2",system-ui,sans-serif!important;background:#ffc21a!important;color:#1b1300!important;border:0!important;box-shadow:none!important;margin:0!important}
/* tap targets in the menu */
.touch #menu select{min-height:44px}.touch #modes button{min-height:52px}.touch #menu .gorow button{min-height:48px}
</style>'''+h[_i:]
open(H,'w').write(h)
s=open('/home/claude/game/game.js').read()
# graphics preset: Q at start, then the same steps the slow-frame ladder takes
r("const Q={pr:Math.min(devicePixelRatio||1,coarse?1.35:1.5),",
  "const GFX=(()=>{const v=store.get('lr-gfx');if(v==='low'||v==='med'||v==='high')return v;return coarse?((navigator.deviceMemory||4)>=6&&(navigator.hardwareConcurrency||4)>=8?'med':'low'):'high'})();const Q={pr:Math.min(devicePixelRatio||1,GFX==='high'?(coarse?1.35:1.5):GFX==='med'?(coarse?1.1:1.25):(coarse?.85:1)),")
r("const PRMIN=coarse?.62:.7,PRMAX=Q.pr;","let PRMIN=GFX==='low'?.55:coarse?.62:.7,PRMAX=Q.pr;")
r("if(fast>=10&&ups<2&&Q.pr<PRMAX-.01&&!level)","if(fast>=10&&ups<2&&Q.pr<PRMAX-.01&&level<=GLV[GFX])")
r("function palDown(u,side,",r'''const GLV={high:0,med:1,low:4};
function gfxStep(n){if(n===1){Q.trees=10;Q.men=Math.round(Q.men*.6);Q.cars=Math.round(Q.cars*.7);lastF=[1e9,1e9]}if(n===2){Q.ring=Math.max(1,Q.ring-1);scene.fog.density*=1.3}if(n===3){sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null}if(n===4)sun.castShadow=false}
function gfxTo(lv){while(level<lv){level++;gfxStep(level)}}
setTimeout(()=>{gfxTo(GLV[GFX]);$('gfx').value=GFX},0);
$('gfx').addEventListener('change',()=>{const v=$('gfx').value;store.set('lr-gfx',v);const p=Math.min(devicePixelRatio||1,v==='high'?(coarse?1.35:1.5):v==='med'?(coarse?1.1:1.25):(coarse?.85:1));PRMAX=p;PRMIN=v==='low'?.55:coarse?.62:.7;Q.pr=Math.min(Q.pr,p);if(v!=='low')Q.pr=p;size();if(GLV[v]>level){gfxTo(GLV[v]);toast('Graphics: '+$('gfx').selectedOptions[0].text)}else toast(GLV[v]<level?'Graphics '+$('gfx').selectedOptions[0].text+': poora asar game dobara kholne pe':'Graphics: '+$('gfx').selectedOptions[0].text);$('gfx').blur()});
/* phones: fullscreen, turn the phone, no zoom gestures */
const FSOK=!!(document.fullscreenEnabled||document.webkitFullscreenEnabled),fsEl=()=>document.fullscreenElement||document.webkitFullscreenElement;
let FSW=false;function goFS(on){FSW=!!on;try{if(on&&!fsEl()){const d=document.documentElement,p=d.requestFullscreen?d.requestFullscreen({navigationUI:'hide'}):d.webkitRequestFullscreen&&d.webkitRequestFullscreen();Promise.resolve(p).then(()=>screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape').catch(()=>{})).catch(()=>{})}else if(!on&&fsEl()){(document.exitFullscreen||document.webkitExitFullscreen).call(document)}}catch(e){}}
function fsLab(){const b=$('bfs');if(!b)return;b.hidden=!(FSOK&&document.body.classList.contains('touch'));$('rotgo').hidden=b.hidden;b.lastElementChild.textContent=fsEl()?'Chhota':'Full'}
document.addEventListener('fullscreenchange',fsLab);document.addEventListener('webkitfullscreenchange',fsLab);
on('bfs',()=>goFS(!fsEl()));$('rotgo').addEventListener('click',()=>{audioOn();goFS(true)});
document.addEventListener('pointerdown',e=>{if(FSW&&FSOK&&!fsEl()&&document.body.classList.contains('touch')&&!(e.target.closest&&e.target.closest('#bfs,#mypick,input,select')))goFS(true)},true);
addEventListener('touchstart',()=>setTimeout(fsLab,0),{once:true,passive:true});setTimeout(fsLab,0);
{const pr=()=>{if(document.body.classList.contains('touch')&&innerHeight>innerWidth&&G.mode==='play')pause(true)};addEventListener('resize',pr);addEventListener('orientationchange',()=>setTimeout(pr,200))}
document.addEventListener('gesturestart',e=>e.preventDefault());document.addEventListener('gesturechange',e=>e.preventDefault());
document.addEventListener('dblclick',e=>{if(document.body.classList.contains('touch'))e.preventDefault()});
document.addEventListener('touchmove',e=>{if(e.touches.length>1)e.preventDefault()},{passive:false});
{let lt=0;document.addEventListener('touchend',e=>{const n=Date.now();if(n-lt<320&&e.target.closest&&!e.target.closest('select,input,textarea'))e.preventDefault();lt=n},{passive:false})}
document.addEventListener('contextmenu',e=>{if(document.body.classList.contains('touch'))e.preventDefault()});
/* camera button */
{const c=$('cam');c.addEventListener('pointerdown',e=>{e.preventDefault();c.classList.add('dn');camMode=(camMode+1)%3;camSnap=true});for(const n of['pointerup','pointercancel'])c.addEventListener(n,()=>c.classList.remove('dn'))}
function palDown(u,side,''')
# joystick: 2-D, base jumps to the thumb, up = race, down = brake
r("const mv=e=>{if(e.pointerId!==id)return;const d=clamp((e.clientX-ox)/52,-1,1);touch.x=Math.abs(d)<.06?0:Math.sign(d)*Math.pow(Math.abs(d),1.35);nub.style.transform=`translateX(${d*42}px)`},up=e=>{if(e.pointerId!==id)return;id=null;touch.x=0;nub.style.transform=''};",
  "let oy=0;const stk=$('stick'),J=()=>!document.body.classList.contains('easy'),mv=e=>{if(e.pointerId!==id)return;const R=J()?52:52;let dx=(e.clientX-ox)/R,dy=(e.clientY-oy)/R;const m=Math.hypot(dx,dy);if(J()&&m>1){dx/=m;dy/=m}const d=clamp(dx,-1,1);touch.x=Math.abs(d)<.06?0:Math.sign(d)*Math.pow(Math.abs(d),1.35);if(J()){touch.jg=dy<-.28;touch.jb=dy>.34;touch.gas=touch.jg;touch.brk=touch.jb;nub.style.transform=`translate(${d*44}px,${clamp(dy,-1,1)*44}px)`}else nub.style.transform=`translateX(${d*42}px)`},up=e=>{if(e.pointerId!==id)return;id=null;touch.x=0;if(touch.jg||touch.jb){touch.gas=touch.brk=false;touch.jg=touch.jb=false}nub.style.transform='';stk.classList.remove('on');stk.style.left=stk.style.bottom=''};")
r("pad.addEventListener('pointerdown',e=>{if(id!==null)return;id=e.pointerId;ox=e.clientX;",
  "pad.addEventListener('pointerdown',e=>{if(id!==null)return;id=e.pointerId;ox=e.clientX;oy=e.clientY;if(J()){const b=pad.getBoundingClientRect(),w=stk.offsetWidth/2;const cx=clamp(e.clientX-b.left,w+6,b.width-w-6),cy=clamp(b.bottom-e.clientY,w+6,b.height-w-6);stk.style.left=(cx-w)+'px';stk.style.bottom=(cy-w)+'px';stk.classList.add('on')}")
# start: go fullscreen on touch phones that can (the Start tap is the gesture it needs)
r("function begin(kind){SH.k='';","function begin(kind){if(document.body.classList.contains('touch')&&FSOK&&store.get('lr-nofs')!==1)goFS(true);SH.k='';")
open('/home/claude/game/game.js','w').write(s)
