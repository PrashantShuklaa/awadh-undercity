# Raat-e-Qayamat only at night: in Battle the Time list shows Night and Storm Night; other modes keep all four.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)
r("if(U.ta.value)setTod(k).then(()=>store.set('lr-tod',k))","if(U.ta.value)setTod(k).then(()=>store.set(MN.k==='dev'?'lr-todd':'lr-tod',k))")
r("function mnSet(k){if(k===MN.k&&MN.s===k){return}MN.k=k;store.set('lr-mode',k);mnUi();mnScene(1)}",
  "function mnSet(k){if(k===MN.k&&MN.s===k){return}MN.k=k;store.set('lr-mode',k);mnUi();todMode(k);mnScene(1)}\nfunction todMode(k){const dev=k==='dev',S=$('tod'),nt=v=>v==='raat'||v==='toofan';for(const o of S.options){o.hidden=dev&&!nt(o.value);o.disabled=dev&&!nt(o.value)}const d=store.get('lr-todd'),t=store.get('lr-tod'),want=dev?(nt(d)?d:'raat'):(TODS[t]?t:'din');if(todKey()!==want&&U.ta.value){S.value=want;setTod(want).catch(()=>{S.value=todKey()})}else S.value=todKey()}")
r("$('tod').value=todKey();nakaInit();","$('tod').value=todKey();todMode(MN.k);nakaInit();")
open(J,'w').write(s)
