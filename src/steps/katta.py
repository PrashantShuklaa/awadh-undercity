H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r('<div class="gorow">','<div class="gorow"><button id="katta" class="kt" aria-label="Katta Market, AKKI ki dukaan"><b>Katta Market</b><span id="ktj">₹500</span></button>')
r('<div id="nblur"','''<section id="kt" role="dialog" aria-modal="true" aria-labelledby="kth" hidden><div class="ktbg" aria-hidden="true"></div>
<div class="ktp"><header><div><h2 id="kth">Katta Market</h2><p>AKKI ki dukaan</p></div><b id="ktm" aria-live="polite">₹500</b></header>
<p id="ktsay" class="ktsay" aria-live="polite">Aao bhai! Kya chahiye aaj?</p>
<nav id="kttab" role="tablist" aria-label="Saaman"><button data-t="sw" role="tab" aria-selected="true">Talwarein</button><button data-t="up" role="tab" aria-selected="false">Belt aur Taar</button><button data-t="gas" role="tab" aria-selected="false">Gas</button></nav>
<div id="ktl" class="ktl" role="tabpanel"></div><button id="ktx" class="ktx">Wapas chalo</button></div></section>
<div id="nblur"''')
css='''<style>
#menu .kt{pointer-events:auto;display:flex;flex-direction:column;align-items:flex-start;gap:0;min-height:56px;padding:6px 16px 6px 46px;border-radius:12px;background:#2a1b10 url("data/akki_shop.webp") 86% 22%/320% no-repeat;color:#fff;border:2px solid #ffc21a;box-shadow:0 4px 0 var(--ink);position:relative;overflow:hidden;text-align:left}
#menu .kt::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(30,18,10,.25),rgba(30,18,10,.92) 34%);z-index:0}#menu .kt>*{position:relative;z-index:1}
#menu .kt b{font:800 17px/1.1 "Baloo 2",system-ui,sans-serif;color:#ffcf4a}#menu .kt span{font-size:13px;font-weight:700;opacity:.92}
#menu .kt::after{content:"";position:absolute;left:8px;top:50%;width:30px;height:30px;margin-top:-15px;border-radius:50%;background:url("data/akki_shop.webp") 72.6% 16%/1100% no-repeat;border:2px solid #ffc21a;z-index:1}
#kt{position:fixed;inset:0;z-index:15;background:#140c07;color:#fff;display:flex;font-family:"Baloo 2",system-ui,sans-serif}
#kt[hidden]{display:none}
.ktbg{position:absolute;inset:0;background:url("data/akki_shop.webp") 78% 30%/cover no-repeat}
.ktbg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,8,4,.96) 0,rgba(14,8,4,.86) 38%,rgba(14,8,4,0) 62%)}
.ktp{position:relative;display:flex;flex-direction:column;gap:9px;width:min(440px,52vw);height:100%;padding:max(14px,env(safe-area-inset-top)) 16px max(12px,env(safe-area-inset-bottom)) max(16px,env(safe-area-inset-left));box-sizing:border-box}
.ktp header{display:flex;align-items:center;justify-content:space-between;gap:10px}
.ktp h2{margin:0;font:400 34px/1 Modak,"Baloo 2",system-ui,sans-serif;color:#ffc21a;letter-spacing:.5px;text-shadow:0 3px 0 #5a2a08}
.ktp header p{margin:2px 0 0;font-size:13px;font-weight:700;opacity:.8}
#ktm{font-size:20px;font-weight:800;background:rgba(255,194,26,.15);border:1px solid rgba(255,194,26,.6);color:#ffd257;border-radius:20px;padding:2px 12px;white-space:nowrap}
.ktsay{margin:0;background:#fffdf6;color:#1c1418;border-radius:14px 14px 14px 4px;padding:7px 12px;font-size:14px;font-weight:700;line-height:1.3;position:relative}
.ktsay::before{content:"AKKI";display:block;font-size:10.5px;letter-spacing:1px;color:#c9203a}
.ktsay.bad{background:#ffe2e4}
#kttab{display:flex;gap:6px}#kttab button{flex:1;min-height:40px;border-radius:10px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);color:#fff;font:700 14px/1.1 "Baloo 2",system-ui,sans-serif;padding:4px 6px;box-shadow:none}#kttab button[aria-selected=true]{background:#ffc21a;color:#1c1418;border-color:#ffc21a}
.ktl{flex:1;overflow-y:auto;display:flex;flex-direction:column;gap:7px;padding-right:2px;overscroll-behavior:contain}
.kti{display:grid;grid-template-columns:44px 1fr auto;align-items:center;gap:10px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:8px 10px}
.kti.on{border-color:#ffc21a;background:rgba(255,194,26,.12)}
.kti i{width:44px;height:44px;border-radius:10px;display:grid;place-items:center;background:rgba(0,0,0,.35)}.kti i svg{width:32px;height:32px}
.kti b{display:block;font-size:15.5px;line-height:1.15}.kti small{display:block;font-size:12.5px;opacity:.78;line-height:1.25}
.kti .lv{display:flex;gap:3px;margin-top:3px}.kti .lv u{width:14px;height:5px;border-radius:3px;background:rgba(255,255,255,.2);text-decoration:none}.kti .lv u.f{background:#ffc21a}
.kti button{min-width:86px;min-height:40px;border-radius:10px;font:800 14px/1.1 "Baloo 2",system-ui,sans-serif;background:#d8243f;color:#fff;border:0;padding:4px 10px;box-shadow:0 3px 0 #5a0a18}
.kti button.ow{background:rgba(255,255,255,.12);box-shadow:none;border:1px solid rgba(255,255,255,.3)}.kti button:disabled{background:rgba(255,255,255,.06);color:rgba(255,255,255,.6);box-shadow:none;border:1px solid rgba(255,255,255,.15)}
.ktx{min-height:44px;border-radius:12px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);color:#fff;font:700 16px "Baloo 2",system-ui,sans-serif;box-shadow:none}
.kti.buy{animation:ktb .5s}@keyframes ktb{30%{transform:scale(1.03);box-shadow:0 0 24px rgba(255,194,26,.6)}}
.ktm-shake{animation:kts .4s}@keyframes kts{25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
@media(max-aspect-ratio:1/1){#kt{flex-direction:column;justify-content:flex-end}.ktbg{bottom:auto;height:46vh;background-size:auto 100%;background-position:86% 0}.ktbg::after{background:linear-gradient(0deg,#140c07 0,rgba(20,12,7,0) 40%)}.ktp{width:100%;height:auto;max-height:62vh;padding-top:0;background:#140c07}.ktp h2{font-size:30px}}
@media(max-height:480px){.ktp{gap:6px}.ktp h2{font-size:28px}.ktsay{font-size:13px;padding:5px 10px}.kti{padding:5px 8px}#kttab button{min-height:36px}}
@media(prefers-reduced-motion:reduce){.kti.buy,.ktm-shake{animation:none}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
js=r"""
/* ---- AKKI's Katta Market: money from Delivery/Darshan/Race buys swords, belt, taar, gas */
const AKD={sw:0,own:[0],belt:0,taar:0,tanki:0,cyl:0};
const AK=Object.assign({},AKD,store.get('lr-akki')||{});if(!Array.isArray(AK.own))AK.own=[0];
const AKS=()=>store.set('lr-akki',AK);
const SWD=[{n:'Lohe ki Talwar',c:0xe6eef6,e:0x8fd0ff,i:.10,d:1,p:0,t:'Saadi, par kaam ki'},{n:'Neeli Bijli',c:0xcfe6ff,e:0x2f8cff,i:.8,d:1.15,p:800,t:'Neeli chamak, 15% zyada vaar'},{n:'Sunehri Shamsheer',c:0xffe6a8,e:0xffae1a,i:.85,d:1.3,p:2000,t:'Sone jaisi, 30% zyada vaar'},{n:'Laal Aag',c:0xffc8bc,e:0xff2a14,i:.95,d:1.5,p:4000,t:'Jalti hui, 50% zyada vaar'},{n:'Hari Zehar',c:0xd2ffd8,e:0x22ff66,i:.95,d:1.7,p:7000,t:'Sabse kadak, 70% zyada vaar'}];
const AKSW=()=>SWD[AK.sw]||SWD[0];
const UPD={belt:{n:'Udaan Belt',t:'Har level: tez udaan, gas kam lage',p:[600,1500,3000]},taar:{n:'Taar',t:'Har level: 30 m lambi pakad',p:[500,1200,2500]},tanki:{n:'Gas Tanki',t:'Har level: daudne par gas jaldi bhare',p:[400,1000,2200]}};
const CYLP=150,CYLM=5;
const KSAY={hi:['Aao bhai! Kya chahiye aaj?','Danav ka kya haal hai? Nayi talwar dekhoge?','Katta Market mein sab milta hai bhai.'],buy:['Ye lo, ekdum kadak!','Chal ab Danav ki khair nahi.','Pakka maal hai bhai, chalaa ke dekho.'],poor:['Paise kam hain bhai! Pehle Delivery ya Race se kamao.','Udhaar band hai bhai, pehle kamaai karo.'],eq:['Haan ye wali lagao, jachti hai tumpe.','Badhiya choice.']};
const kpick=a=>a[(Math.random()*a.length)|0];
const kSvg={sw:c=>`<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M27 5 12 20l-2-2L25 3z" fill="#${c.toString(16).padStart(6,'0')}" stroke="#fff" stroke-width=".8"/><path d="M8 17l7 7M10 22l-5 5" stroke="#c9a46a" stroke-width="2.6" stroke-linecap="round"/></svg>`,belt:`<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="3" y="12" width="26" height="8" rx="3" fill="#8a5a2b"/><rect x="13" y="10" width="7" height="12" rx="2" fill="none" stroke="#ffd257" stroke-width="2"/><path d="M6 24c2 3 4 3 6 0M20 24c2 3 4 3 6 0" stroke="#62d2ff" stroke-width="2" fill="none"/></svg>`,taar:`<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M6 26C10 14 20 18 26 6" stroke="#dfe6ee" stroke-width="2" fill="none" stroke-dasharray="3 2"/><path d="M24 4l5 1-1 5" stroke="#ffd257" stroke-width="2.4" fill="none"/><circle cx="6" cy="26" r="3" fill="#8a5a2b"/></svg>`,tanki:`<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="10" y="8" width="12" height="20" rx="4" fill="#c99a3c"/><rect x="13" y="4" width="6" height="5" rx="1" fill="#8a6a2c"/><path d="M10 15h12" stroke="#fff3" stroke-width="2"/></svg>`,cyl:`<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="9" y="7" width="14" height="22" rx="6" fill="#62d2ff"/><rect x="13" y="3" width="6" height="5" rx="1" fill="#9aa7b4"/><path d="M13 15h6M16 12v6" stroke="#fff" stroke-width="2.4"/></svg>`};
let ktT='sw';
function ktJeb(){const v='₹'+purse().toLocaleString('en-IN');$('ktj').textContent=v;$('ktm').textContent=v}
function ktSay(t,bad){const e=$('ktsay');e.textContent=t;e.classList.toggle('bad',!!bad)}
function ktPay(p,el){if(purse()<p){ktSay(kpick(KSAY.poor),1);const m=$('ktm');m.classList.remove('ktm-shake');void m.offsetWidth;m.classList.add('ktm-shake');sfx('bad',.6);return false}purse(purse()-p);ktSay(kpick(KSAY.buy));sfx('coin');return true}
function ktList(){const L=$('ktl');let o='';
  if(ktT==='sw')SWD.forEach((w,i)=>{const own=AK.own.includes(i),on=AK.sw===i;o+=`<div class="kti${on?' on':''}" data-i="${i}"><i>${kSvg.sw(w.e)}</i><div><b>${w.n}</b><small>${w.t}</small></div>${on?'<button disabled>Lagi hai</button>':own?`<button class="ow" data-a="eq" data-i="${i}">Lagao</button>`:`<button data-a="sw" data-i="${i}">₹${w.p.toLocaleString('en-IN')}</button>`}</div>`});
  else if(ktT==='up')for(const k of['belt','taar','tanki']){const u=UPD[k],l=AK[k],mx=l>=u.p.length;o+=`<div class="kti" data-k="${k}"><i>${kSvg[k]}</i><div><b>${u.n}</b><small>${u.t}</small><span class="lv" aria-label="Level ${l} of ${u.p.length}">${u.p.map((_,j)=>`<u class="${j<l?'f':''}"></u>`).join('')}</span></div>${mx?'<button disabled>Full</button>':`<button data-a="up" data-k="${k}">₹${u.p[l].toLocaleString('en-IN')}</button>`}</div>`}
  else o+=`<div class="kti"><i>${kSvg.cyl}</i><div><b>Gas Cylinder</b><small>Agli ladaai poori gas se shuru, aur gas khatam ho to ek baar phir se full. Paas mein: ${AK.cyl}/${CYLM}</small></div>${AK.cyl>=CYLM?'<button disabled>Bhara hai</button>':`<button data-a="cyl">₹${CYLP}</button>`}</div>`;
  L.innerHTML=o;ktJeb()}
function ktOpen(){ktSay(kpick(KSAY.hi));ktList();$('kt').hidden=false;$('menu').hidden=true;$('kttab').querySelector('[aria-selected=true]').focus()}
function ktClose(){$('kt').hidden=true;$('menu').hidden=false;ktJeb();$('katta').focus()}
on('katta',ktOpen);on('ktx',ktClose);
$('kttab').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;ktT=b.dataset.t;for(const x of $('kttab').children)x.setAttribute('aria-selected',x===b);ktList()});
$('ktl').addEventListener('click',e=>{const b=e.target.closest('button[data-a]');if(!b)return;const a=b.dataset.a,row=b.closest('.kti');let ok=false;
  if(a==='eq'){AK.sw=+b.dataset.i;ok=true;ktSay(kpick(KSAY.eq))}
  else if(a==='sw'){const i=+b.dataset.i;if(ktPay(SWD[i].p)){AK.own.push(i);AK.sw=i;ok=true}}
  else if(a==='up'){const k=b.dataset.k;if(ktPay(UPD[k].p[AK[k]])){AK[k]++;ok=true}}
  else if(a==='cyl'){if(ktPay(CYLP)){AK.cyl++;ok=true}}
  if(ok){AKS();ktList();const n=$('ktl').querySelector(row.dataset.i!==undefined?`[data-i="${row.dataset.i}"]`:row.dataset.k?`[data-k="${row.dataset.k}"]`:'.kti');if(n)n.classList.add('buy')}});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('kt').hidden){e.preventDefault();ktClose()}});
/* money earned in Delivery and Darshan goes into the purse when the ride ends */
function bank(){if(G.bk||!(G.kind==='play'||G.kind==='tour'))return;G.bk=1;const c=Math.max(0,G.cash|0);if(c)store.set('lr-purse',purse()+c)}
setTimeout(ktJeb,0);
"""
i=s.index("on('psnd',()=>$('bsound').click());"); s=s[:i]+js+s[i:]
g("function finish(){G.mode='over';","function finish(){bank();G.mode='over';")
g("function menu(){raceOff();","function menu(){bank();ktJeb();raceOff();")
g("time:120,elapsed:0,cash:0,","time:120,elapsed:0,cash:0,bk:0,")
open(J,'w').write(s)
