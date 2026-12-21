# Doston ke saath (mp.js): rooms of 2-4 on the awadh-rooms worker, friends drawn in the fight
H='/home/claude/game/head.html'; h=open(H).read()
def hr(a,b):
    global h; assert h.count(a)==1,a[:60]; h=h.replace(a,b)
hr('Follow</span></a></header>','Follow</span></a><button id="mpb" class="lk mpb" type="button" aria-label="Doston ke saath khelo"><i aria-hidden="true">👥</i> <b>Doston ke saath</b></button></header>')
hr('<div id="paused" class="sheet" hidden>','''<div id="mps" class="sheet" hidden><div class="card mpc"><h2>👥 Doston ke saath</h2>
<div id="mp1"><p class="mph">2–4 dost ek saath ladenge. Ek room banata hai, baaki code se judte hain.</p>
<div class="mpr"><input id="mpn" maxlength="12" placeholder="Tumhara naam" aria-label="Tumhara naam" autocomplete="nickname" enterkeyhint="done"><button class="go" id="mpnew" type="button">Naya room</button></div>
<div class="mpor">ya dost ka code</div>
<div class="mpr mpj"><input id="mpc" maxlength="6" placeholder="ABCD" aria-label="Room code" autocapitalize="characters" autocomplete="off" spellcheck="false" enterkeyhint="go"><button id="mpjoin" type="button">Judo</button></div></div>
<div id="mp2" hidden><div class="mpcode">Room code<b id="mpcd"></b></div><button id="mpsh" class="mpsh" type="button">📲 Doston ko link bhejo</button>
<ul id="mpl"></ul><p id="mpwait" class="mph" hidden>Host ke "Yuddh shuru karo" dabane ka intezaar…</p><button class="go" id="mpgo" type="button" hidden>Yuddh shuru karo</button><button id="mpx" class="mpx" type="button">Room chhodo</button></div>
<p id="mpst" class="mpst" role="status"></p><button id="mpcl" class="mpcl" type="button">Band karo</button></div></div>
<div id="paused" class="sheet" hidden>''')
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
#menu header .lk.mpb{margin-left:8px;color:#1b1200;background:linear-gradient(180deg,#ffd54a,#ffb300);border-color:#ffe28a;font-weight:800}#menu header .lk.mpb b{font-weight:800}
#mps{z-index:40;background:rgba(10,8,14,.55)}
#mps .mpc{width:min(440px,94vw);max-height:94vh;overflow:auto;padding:16px 18px}
#mps h2{margin:0 0 8px}#mps .mph{margin:0 0 10px;font-size:14px;opacity:.8}
#mps .mpl{display:grid;gap:6px;font-weight:700;font-size:14px;margin-bottom:10px}
#mps input{font:600 16px Outfit,system-ui,sans-serif;padding:10px 12px;border-radius:10px;border:1px solid #cfc3ad;background:#fff;color:#221a12;min-width:0}
#mps .go{width:100%}
#mps .mpr{display:flex;gap:8px;align-items:stretch}#mps .mpr input{flex:1 1 auto;width:0}#mps .mpr .go,#mps .mpr button{width:auto;flex:none;margin:0;padding:10px 16px;white-space:nowrap}
#mps .mpor{margin:10px 0 6px}
#mps.kb{place-items:start center;padding-top:6px}#mps.kb .mpc{max-height:calc(var(--vvh,100vh) - 12px)}#mps.kb h2,#mps.kb .mph,#mps.kb .mpcl{display:none}
@media (max-height:520px){#mps{place-items:start center;padding:8px}#mps .mpc{padding:10px 14px;width:min(420px,94vw)}#mps h2{font-size:18px;margin-bottom:4px}#mps .mph{font-size:12px;margin-bottom:6px}#mps .mpcode b{font-size:30px}#mps #mpl li{padding:6px 10px}#mps .mpsh{margin:4px 0}#mps .mpcl{margin-top:2px}}
#mps .mpor{text-align:center;margin:12px 0 8px;font-size:13px;opacity:.7}
#mps .mpj{display:flex;gap:8px}#mps .mpj input{flex:1;text-transform:uppercase;letter-spacing:.25em;font-weight:800;text-align:center}
#mps .mpj button,#mps .mpsh,#mps .mpx,#mps .mpcl{font:800 15px Outfit,system-ui,sans-serif;padding:10px 16px;border-radius:12px;border:1px solid #d8cdb8;background:#f1ebe0;color:#2b2118;cursor:pointer}
#mps .mpcode{text-align:center;font-weight:700;font-size:13px;opacity:.85}#mps .mpcode b{display:block;font-size:44px;letter-spacing:.18em;color:#c98a00;line-height:1.1}
#mps .mpsh{width:100%;margin:8px 0}
#mps #mpl{list-style:none;margin:6px 0 10px;padding:0;display:grid;gap:6px}#mps #mpl li{display:flex;justify-content:space-between;gap:8px;padding:9px 12px;border-radius:10px;background:#f1ebe0;color:#2b2118}#mps #mpl li span{font-size:13px;opacity:.75}
#mps .mpx{width:100%;margin-top:8px;background:transparent}
#mps .mpst{margin:6px 0 0;font-weight:700;color:#b3261e;text-align:center}
#mps .mpst:empty{display:none}#mps .mpcl{display:block;margin:6px auto 0;background:transparent;border:0;text-decoration:underline}
</style>'''+h[_i:]
open(H,'w').write(h)
J=open('/home/claude/imp50/mp.js').read()
r("function palDown(u,side,",J+"\nfunction palDown(u,side,")
r("for(const f of[TN.me,...TN.U]){f.root.visible=","mpDraw(dt);for(const f of[TN.me,...TN.U,...mpF()]){f.root.visible=")
r("for(const r of[R,S]){r.g.setDrawRange(0,r.n*6);","mpTick();for(const r of[R,S]){r.g.setDrawRange(0,r.n*6);")
r("function tnOff(){qyOff();","function tnOff(){qyOff();mpHide();")
r("function tnBegin(){const L=TN.ls;TN.me=TN.all[L[0]];TN.U=L.slice(1).map(k=>TN.all[k]);","function tnBegin(){const L=TN.ls;TN.me=TN.all[L[0]];TN.U=L.slice(1).map(k=>TN.all[k]);if(MP.on&&MP.peers.size)TN.U=[];for(const k in TN.all){const f=TN.all[k];if(f!==TN.me&&!TN.U.includes(f)){f.root.visible=false;if(f.tag)f.tag.visible=false}}")
open('/home/claude/game/game.js','w').write(s)
# a long frame can reach Doom Raja's leap before the hero's perch is set: set it first
s=open('/home/claude/game/game.js').read()
r("function dmLeapPlan(){const E=QYS.E,","function dmLeapPlan(){if(!QYS.E)qyTele();const E=QYS.E||TN.me.p,")
open('/home/claude/game/game.js','w').write(s)
# Phase 2 hooks
s=open('/home/claude/game/game.js').read()
r("g.cd-=dt;\n  if(!g.tgt||g.tt<0){","g.cd-=dt;let h0=g.h;if(g.uid&&mpCli()){mpGFollow(g,dt)}else{\n  if(!g.tgt||g.tt<0){")
r("\n  g.x+=Math.sin(g.h)*g.v*dt;","}\n  g.x+=Math.sin(g.h)*g.v*dt;")
r("g.rc-=dt;const h0=g.h;","g.rc-=dt;h0=g.h;")
r("pick(TN.U.filter(u=>u.kn<=0))","pick([...TN.U,...mpF()].filter(u=>u.kn<=0))")
r("tnHurt(g,k,d,f)}","if(g.uid&&mpCli()){if(g.dr&&g.kv){drBlock(g,f);return}if(f===TN.me)mpSend({t:'hit',u:g.uid,k,d});g.u.hurt.value=1;gShove(g,f.p,(me?3.4:1.1)*(k.startsWith('knee')?.5:1))}else tnHurt(g,k,d,f)}")
r("const me=by===TN.me;g.u.hurt.value=1;gShove(g,by.p,(me?3.4:1.1)","const me=by===TN.me,mx=me||!!by.mp;g.u.hurt.value=1;gShove(g,by.p,(mx?3.4:1.1)")
r("g.blind=g.b0=(me?4.2:2)","g.blind=g.b0=(mx?4.2:2)")
r("g.kn[i]-=me?1:.34","g.kn[i]-=mx?1:.34")
r("g.stun=(me?7.5:5)","g.stun=(mx?7.5:5)")
r("g.arm[i]-=me?1:.2","g.arm[i]-=mx?1:.2")
r("function tnKill(g,by){g.die=.001;","function tnKill(g,by){g.die=.001;g.killer=by===TN.me?MP.id:by.mp?by.mp.id:MP.id;")
r("if(!TN.won){if(!tnBless().length){","if(!TN.won&&!mpCli()){if(!tnBless().length){")
r("for(const g of TN.L)if((g.qy||g.rsv)&&!g.die)qyG(g,dt);else tnGStep(g,dt*(g.die?1:slow));","mpGApply();for(const g of TN.L)if((g.qy||g.rsv)&&!g.die)qyG(g,dt);else tnGStep(g,dt*(g.die?1:slow));mpGTick();")
open('/home/claude/game/game.js','w').write(s)
