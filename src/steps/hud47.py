import re
H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
IC=dict(taar='M12 13V3M9 6l3-3 3 3M12 13c0 4.500-3 6.500-6.500 5M12 13c0 4.500 3 6.500 6.500 5M5.500 18 4 14.500M18.500 18l1.500-3.500',
 talwar='M20.500 3.500 9 15M20.500 3.500l-1 4L10.500 16.500M20.500 3.500l-4 1L7.500 13.500M6 12l6 6M8.500 15.500 4 20',
 chakri='M20 12a8 8 0 0 1-13.500 5.800M4 12A8 8 0 0 1 17.500 6.200M17.800 2.800v3.700h-3.700M6.200 21.200v-3.700h3.700M9 15l6-6',
 hawa='M3 8h9a2.800 2.800 0 1 0-2.800-2.800M3 12h14.500a2.800 2.800 0 1 1-2.800 2.800M3 16h7',
 horn='M4 10v4h3l9 4V6l-9 4H4ZM19 9a4.500 4.500 0 0 1 0 6',
 laat='M6.500 3.500h6V11l5.500 3c1.700 1 2.500 2 2.500 4v2h-14V3.500ZM6.500 16.500h13.500M12.500 8h-2.500M12.800 11h-2.800',
 jan='M9.500 14.500l5-5M8 11l-2.500 2.500a3.500 3.500 0 0 0 5 5L13 16M11 8l2.500-2.500a3.500 3.500 0 0 1 5 5L16 13',
 nit='M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-2.500 1.500-4 2.500-5.500.5 1.500 1.300 2 2 2C10 8 10.500 5 12 3Z',
 brk='M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16ZM10 9v6M14 9v6',
 drf='M5 20c0-7 8-5 8-12M11 20c0-6 8-4.500 8-12M10 6.500 13 3.500l3 3',
 go='M6 12.500l6-6 6 6M6 18.500l6-6 6 6', pause='M9 6v12M15 6v12',
 tanki='M8 6h8v14H8zM10 6V3.500h4V6M8 11h8', charkhi='M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16ZM12 4v16M5 8l14 8M19 8 5 16', kavach='M12 3l7 2.800V11c0 5-3 8-7 10-4-2-7-5-7-10V5.800L12 3Z')
svg=lambda k:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{IC[k]}"/></svg>'
for id_,k,n in(('dtt','taar','Taar'),('dta','talwar','Talwar'),('dtx','chakri','Chakri'),('dtg','hawa','Gas'),('horn','horn','Horn'),('lat','laat','Laat'),('jan','jan','Janjeer'),('nit','nit','Nitro'),('brk','brk','Brake'),('drf','drf','Drift'),('gas','go','Race')):
    r(f'<button id="{id_}">{n}</button>',f'<button id="{id_}" aria-label="{n}">{svg(k)}<span>{n}</span></button>')
r('<button id="bpause">Pause</button>',f'<button id="bpause" aria-label="Pause">{svg("pause")}<span>Pause</span></button>')
r('<button id="prad">Radio</button>','<button id="prad">Radio</button><button id="psnd">Sound on</button><button id="pfeel">Feel</button>')
css='''<style>
.ic{display:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#psnd,#pfeel{display:none}.touch #psnd,.touch #pfeel{display:block}
/* ---- the phone: quiet glass, icons for words, gauges round the buttons they belong to ---- */
.touch{--gl:rgba(14,12,20,.40);--ln:rgba(255,255,255,.34);--sl:max(12px,env(safe-area-inset-left));--sr:max(12px,env(safe-area-inset-right));--st:max(10px,env(safe-area-inset-top))}
.touch #hud{color:#fff}.touch #hud::before{content:"";position:absolute;inset:0 0 auto;height:132px;background:linear-gradient(rgba(10,8,14,.52),rgba(10,8,14,0));pointer-events:none}
.touch #hud .plate{background:var(--gl);border:1px solid rgba(255,255,255,.16);border-radius:9px;color:#fff}
.touch #map{width:84px;height:84px;top:var(--st);right:var(--sr);border:1.5px solid var(--ln);background:none}.touch #mapt{display:none}
.touch #hud #sys{top:var(--st)!important;right:calc(var(--sr) + 92px);display:block}.touch #sys button{display:none}.touch #hud #sys #bpause{display:grid;place-items:center;position:relative;width:36px;min-height:36px;height:36px;padding:0;border-radius:50%;background:var(--gl);border:1px solid var(--ln);color:#fff}.touch #bpause .ic{display:block;width:18px;height:18px;stroke-width:2.4}.touch #bpause span{display:none}.touch #bpause::after{content:"";position:absolute;inset:-8px}
.touch #hud #life{background:none!important;border:0;padding:0;gap:3px;left:50%!important;top:calc(var(--st) + 4px)!important;transform:translateX(-50%)}.touch #life svg{width:14px;height:13px;stroke:rgba(20,8,12,.55);stroke-width:1.2;fill:#ff4257}.touch #life svg.off{fill:rgba(255,255,255,.22);stroke:none;opacity:1}.touch #life.hit svg{transform:scale(1.3)}
.touch #toast{top:118px!important;left:50%!important;font-size:13.5px!important;font-weight:700;line-height:1.3;color:#fff;background:rgba(14,12,20,.66);border:1px solid rgba(255,194,26,.65);border-radius:17px;padding:5px 15px;max-width:min(78vw,420px)}.touch #toast.bad{background:rgba(120,14,32,.74);border-color:rgba(255,120,130,.7)}
/* round buttons */
.touch #hud #pedals button,.touch #dtch button{display:grid;place-items:center;background:var(--gl);border:1.5px solid var(--ln);color:#fff;opacity:1;padding:0;box-shadow:none;overflow:visible;transition:transform .09s,background .09s}
.touch #pedals .ic,.touch #dtch .ic{display:block;width:44%;height:44%;filter:drop-shadow(0 1px 2px rgba(0,0,0,.5))}
.touch #pedals span,.touch #dtch button span{position:absolute;left:50%;top:100%;transform:translate(-50%,5px);font-size:11px;font-weight:700;line-height:1;text-shadow:0 1px 3px #000;opacity:0;transition:opacity .5s;pointer-events:none}.touch.lbl #pedals span,.touch.lbl #dtch button span{opacity:1}
.touch #hud #pedals button.dn,.touch #dtch button.dn{transform:scale(.91);background:rgba(255,255,255,.30);filter:none}.touch #hud #pedals #drf.dn{transform:translateX(var(--x,0px)) scale(.93);background:rgba(255,112,44,.6)}
.touch #nit::before,.touch #dtt::before,.touch #dtx::before{content:"";position:absolute;inset:-6px;border-radius:50%;background:conic-gradient(var(--c) var(--n,0%),rgba(255,255,255,.17) 0);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3.5px));mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3.5px));pointer-events:none}
.touch #nit{--c:#54b4ff}.touch #nit.on{--c:#ff9a2e}.touch #hud #pedals #nit.on{background:rgba(255,120,20,.45);box-shadow:0 0 26px rgba(255,140,30,.6)}.touch #hud #pedals #nit.lo{opacity:.6}
.touch #dtt{--c:#62d2ff}.touch #dtt.low{--c:#ff4257;animation:lowg .7s infinite alternate}.touch #dtt.run{--c:#8dffcf}@keyframes lowg{to{box-shadow:0 0 22px rgba(255,66,87,.75)}}
.touch #dtx{--c:#ffb42e}.touch #dtch #dtx.full{background:rgba(255,150,20,.42);border-color:#ffd06b;box-shadow:0 0 24px rgba(255,170,40,.75)}
/* riding */
.touch #tl{left:var(--sl);top:var(--st);gap:4px;max-width:calc(50vw - 46px)}.touch #time{font-size:21px;line-height:1.15;padding:1px 9px}.touch #hud #time.low{background:rgba(190,20,44,.75)}.touch #hud #cash{font-size:13px;padding:0 9px;color:#ffd257}.touch #want{font-size:12px;padding:1px 8px}.touch #hud #want{background:rgba(23,71,224,.6)}.touch #hud #want.low{background:rgba(190,20,44,.75)}
.touch #hud #road{order:9;margin:0!important;background:none;border:0;padding:0 2px;font-size:11.5px;font-weight:600;max-width:100%;text-shadow:0 1px 3px #000}
.touch #job{font-size:12.5px;line-height:1.25;padding:4px 9px;max-width:190px}.touch #job small{font-size:11.5px;opacity:.85}.touch #heat{height:4px;border:0;background:rgba(255,255,255,.22);margin:4px 0 2px}.touch #heat i{background:#ff7a3c}.touch #hp{font-size:11.5px;margin-top:3px}.touch #hp b{height:5px;border:0;background:rgba(255,255,255,.22)}.touch #rlist{margin-top:2px}.touch #rlist li{font-size:12px;line-height:1.35}.touch #rlist i{width:7px;height:7px;border:0}
.touch #hud #dest{font-size:12.5px;padding:0 0 0 9px;max-width:100%;position:static}.touch #dest i{font-size:11.5px}.touch #hud #destx{min-height:32px;min-width:32px;font-size:18px}
.touch #nav{width:30px;height:35px;top:calc(var(--st) + 26px)}.touch #nav svg{fill:#ffc21a;stroke:rgba(20,12,16,.75);stroke-width:2.5;filter:drop-shadow(0 2px 4px rgba(0,0,0,.4))}
.touch #hud #rpos{background:none;border:0;font-size:14px;padding:0;top:calc(var(--st) - 3px);gap:3px;text-shadow:0 1px 4px #000}.touch #rpos b{font:800 28px/1.1 "Baloo 2",system-ui,sans-serif;color:#ffc21a}.touch #rcd{font-size:84px;-webkit-text-stroke-width:2px}.touch:not(.easy) #al{display:none}
.touch.touch #hud #speed,.touch.touch.mission.going #hud #speed{left:50%;right:auto;top:auto!important;bottom:104px;transform:translateX(-50%);background:none;border:0;padding:0;font-size:12px;font-weight:700;text-align:center;text-shadow:0 1px 4px rgba(0,0,0,.8)}.touch #kmh{font-size:34px;font-weight:800;line-height:.9;margin-right:2px}.touch #gear{background:none;border:1.5px solid rgba(255,255,255,.6);font-size:12px;border-radius:5px;margin-left:6px;vertical-align:.35em;min-width:1.5em;padding:1px 0}.touch #nbw{display:none}.touch #speed.fast #kmh{color:#ffb42e}
.touch:not(.easy) #hud #speed{left:calc(var(--sl) + 60px)!important;bottom:122px}
.touch #al,.touch #ar{width:38px;height:48px;opacity:.5}.touch #al path,.touch #ar path{stroke:rgba(0,0,0,.35);stroke-width:3}
.touch #stick{width:132px;height:60px;border:1.5px solid var(--ln);background:var(--gl)}.touch #stick i{width:46px;height:46px;margin:-23px;border:0;background:rgba(255,255,255,.8)}
.touch #hud #pedals #gas{width:80px;height:80px}.touch #hud #pedals #brk{width:60px;height:60px}.touch.easy #hud #pedals #brk{width:68px;height:68px}.touch.easy #hud #pedals #nit{width:78px;height:78px;right:22px;bottom:32px}.touch:not(.easy) #hud #pedals #nit{width:58px;height:58px;right:28px;bottom:136px}.touch.easy #hud #pedals #drf{width:62px;height:62px;right:118px;bottom:26px}.touch:not(.easy) #hud #pedals #drf{width:58px;height:58px}.touch #hud #pedals #horn{width:44px;height:44px}.touch #hud #pedals #lat,.touch #hud #pedals #jan{width:58px;height:58px}
.touch.easy #hud #pedals #gas{display:none}
.touch #paused,.touch #bet{background:rgba(8,6,12,.45)}.touch #paused .card,.touch #bet .card{background:rgba(20,17,27,.90);color:#fff;border:1px solid rgba(255,255,255,.16);border-radius:18px;padding:16px 18px;max-width:330px}.touch #paused h2,.touch #bet h2{font:800 21px/1.2 "Baloo 2",system-ui,sans-serif;color:#ffcf4a;margin:0 0 2px}.touch #paused p,.touch #bet p{font-size:13.5px;margin:0 0 10px;opacity:.9}.touch #paused .row{display:grid;grid-template-columns:1fr 1fr;gap:8px}.touch #paused #resume{grid-column:1/-1}.touch #paused button,.touch #bet button:not([aria-pressed=true]){background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.2);color:#fff;font-size:14.5px;border-radius:11px;box-shadow:none}.touch #bet button{font-size:14.5px;border-radius:11px}.touch #paused #resume,.touch #bet #betgo{background:#d8243f;border:0;min-height:46px;font-size:16px;box-shadow:none}.touch #paused .from{font-size:13.5px;margin-top:12px!important}.touch #paused select{background:rgba(255,255,255,.12);color:#fff;font-size:14px;max-width:200px}.touch #paused option{color:#1c1418}.touch #betc{border:0;font-size:14px}
/* the fight */
.touch.devyudh #hud #life{left:var(--sl)!important;transform:none}
.touch #hud #dst{left:var(--sl);top:calc(var(--st) + 22px);width:132px;background:none;border:0;padding:0;text-shadow:0 1px 3px rgba(0,0,0,.9)}
.touch #dst{display:flex;flex-direction:column}.touch #dhp{order:-1;display:block;margin-bottom:5px}.touch #dhp span,.touch #dgas,.touch #djosh{display:none}.touch #dhp b{display:block;width:112px;height:5px;border:0;border-radius:3px;background:rgba(255,255,255,.24);box-shadow:0 0 0 1px rgba(0,0,0,.28)}.touch #dhpb{background:linear-gradient(90deg,#34d17b,#a4f06a)}.touch #dhp.low #dhpb{background:#ff4257}
.touch #dwv{font-size:12.5px;font-weight:800;color:#ffc21a;line-height:1.3}.touch #dkl{font-size:12px;margin:0;line-height:1.3}.touch #drs{font-size:12px;margin:0;color:#8affb9;line-height:1.3}
.touch #dpw{gap:5px;margin-top:5px;flex-wrap:nowrap}.touch #dpw span{background:var(--gl)!important;border:1px solid rgba(255,255,255,.22);border-radius:9px;padding:2px 6px 2px 4px;gap:3px;font-size:11px}.touch #dpw em{display:none}.touch #dpw .ic{display:block;width:12px;height:12px;stroke-width:2.2;color:#ffd257}.touch #dpw b{background:none;color:#fff;padding:0}#dpw em{font-style:normal}
.touch #hud #dhint{left:50%;right:auto;top:auto!important;bottom:236px;transform:translateX(-50%);width:max-content;max-width:min(76vw,400px)!important;background:rgba(14,12,20,.62);border-radius:15px;font-size:12.5px!important;font-weight:600;line-height:1.35;padding:5px 14px;text-align:center;opacity:0;transition:opacity .4s}.touch #hud #dhint.on{opacity:1}
.touch #dban{top:21%;padding:7px 0 8px;background:linear-gradient(90deg,rgba(12,9,16,0),rgba(12,9,16,.62) 26%,rgba(12,9,16,.62) 74%,rgba(12,9,16,0))}.touch #dban b{font:800 21px/1.15 "Baloo 2",system-ui,sans-serif!important;-webkit-text-stroke:0;color:#ffcf4a}.touch #dban span{background:none;border:0;color:#fff;font-size:12.5px;font-weight:600;padding:0}
.touch #hud #dwarn{inset:0;transform:none;padding-top:31vh;text-align:center;font:800 17px/1 "Baloo 2",system-ui,sans-serif;color:#fff;-webkit-text-stroke:0;text-shadow:0 0 12px #ff2238,0 1px 3px #000;box-shadow:inset 0 0 70px rgba(255,30,50,.62)}
.touch #dcmb{right:calc(var(--sr) + 2px);top:112px;font-size:11px;font-weight:700;-webkit-text-stroke:0;text-shadow:0 1px 4px #000}.touch #dcmb b{font:800 27px/.95 "Baloo 2",system-ui,sans-serif}
.touch #dfx i{font-size:13px;-webkit-text-stroke:0;text-shadow:0 1px 3px #000,0 0 2px #000}.touch #dfx i.pf{font:800 16px/1 "Baloo 2",system-ui,sans-serif;color:#ffcf4a}
.touch #daim::before{left:-22px;top:-22px;width:44px;height:44px;border-width:2px;box-shadow:0 0 0 1px rgba(0,0,0,.35)}.touch #daim::after{left:-2.5px;top:-2.5px;width:5px;height:5px;box-shadow:none}.touch #daim.now::before{border-width:4px;box-shadow:0 0 18px #ff5a1e}.touch #daim.lk::before{box-shadow:0 0 0 1px rgba(0,0,0,.4)}.touch #daimt{top:26px;font-size:11px;font-weight:700;background:none!important;color:#fff;text-shadow:0 1px 3px #000}
.touch #dfp b{left:-7px;top:-7px;width:14px;height:14px;border-width:1.5px}.touch #dfp span{top:11px;font-size:11px;background:none;color:#bff6ff;text-shadow:0 1px 3px #000}
.touch #dbars b{left:-22px;top:-2px;width:44px;height:4px;border:0;border-radius:2px;background:rgba(0,0,0,.5)}.touch #dbars .boss b{left:-42px;width:84px;height:5px}.touch #dbars .off b{display:none}.touch #dbars .off::after{content:"";left:-6px;top:-6px;width:12px;height:12px;transform:none;padding:0;border:2px solid #fff;border-radius:50%;background:#ff3046;box-shadow:0 0 12px #ff3046}
.touch #dstk{left:calc(var(--sl) + 10px);bottom:34px;width:104px;height:104px;border:1.5px solid var(--ln);background:var(--gl)}.touch #dstk i{width:42px;height:42px;margin:-21px;border:0;background:rgba(255,255,255,.8)}
.touch #dtt span,.touch.easy #nit span{transform:translate(-50%,9px)!important}.touch #dtt{right:calc(var(--sr) + 6px);bottom:32px;width:84px;height:84px}.touch #dta{right:calc(var(--sr) + 108px);bottom:28px;width:66px;height:66px}.touch #dtx{right:calc(var(--sr) + 88px);bottom:108px;width:56px;height:56px}.touch #dtg{right:calc(var(--sr) + 14px);bottom:134px;width:50px;height:50px}
.touch .dcin #hud::before{display:none}
@media(max-height:480px){.touch #hud #toast{top:52px!important}.touch #hud #dhint{bottom:18px;max-width:calc(100vw - 420px)!important}.touch.touch #hud #speed,.touch.touch.mission.going #hud #speed{bottom:30px!important;left:33%!important}.touch.touch:not(.easy) #hud #speed{left:36%!important}.touch #dban{top:92px}.touch #dcmb{top:104px}.touch #hud #dwarn{padding-top:160px}.touch #tl{max-width:230px}.touch #nav{top:calc(var(--st) + 24px)}.touch.easy #hud #pedals #drf{right:124px;bottom:30px}.touch.easy #hud #pedals #horn{right:214px;bottom:34px}.touch #dstk{bottom:22px}.touch #dtt{bottom:24px}.touch #dta{bottom:20px}.touch #dtx{bottom:100px}.touch #dtg{bottom:126px}.touch #al,.touch #ar{bottom:124px}}
@media(prefers-reduced-motion:reduce){.touch #dtt.low{animation:none}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
# ---- script
g("function useTouch(){","const TCH=()=>document.body.classList.contains('touch');\nfunction useTouch(){")
g("""const c=mc,S=124,k=G.kind==='tour'?.62:.9;c.setTransform(1,0,0,1,0,0);c.fillStyle='#d9d2c4';c.fillRect(0,0,248,248);""","""const c=mc,S=124,k=G.kind==='tour'?.62:.9,dk=TCH();c.setTransform(1,0,0,1,0,0);if(dk)c.clearRect(0,0,248,248);c.fillStyle=dk?'rgba(16,15,24,.66)':'#d9d2c4';c.fillRect(0,0,248,248);""")
g("area(C.parks,'#a9bd84');area(C.river,'#8fb6c4');area(C.solid,'#b9774d');","area(C.parks,dk?'rgba(70,130,80,.42)':'#a9bd84');area(C.river,dk?'rgba(60,130,170,.6)':'#8fb6c4');area(C.solid,dk?'rgba(214,160,110,.6)':'#b9774d');")
g("c.strokeStyle=q<2?'#ffffff':'#fbf8f0';c.lineWidth=[14,12,10,6,5][q];","c.strokeStyle=dk?q<2?'rgba(226,232,246,.85)':'rgba(170,180,200,.62)':q<2?'#ffffff':'#fbf8f0';c.lineWidth=[14,12,10,6,5][q];")
g("c.strokeStyle='#1b8fa0';c.lineWidth=7/k*.9;","c.strokeStyle=dk?'#ffc21a':'#1b8fa0';c.lineWidth=7/k*.9;")
g("$('dwv').textContent='Lehar '+Math.max(1,TN.wave)+' / '+WAVES.length;$('dkl').textContent=L?L+' Danav bache':TN.won?'Jeet gaye!':TN.wave?'Agli lehar aa rahi hai…':'Danav aane mein '+Math.max(1,Math.ceil(TN.nx))+' sec';","const th=TCH();$('dwv').textContent=th?'Lehar '+Math.max(1,TN.wave)+'/'+WAVES.length:'Lehar '+Math.max(1,TN.wave)+' / '+WAVES.length;$('dkl').textContent=L?L+(th?' Danav':' Danav bache'):TN.won?'Jeet gaye!':TN.wave?th?'Agli lehar…':'Agli lehar aa rahi hai…':th?'Danav '+Math.max(1,Math.ceil(TN.nx))+' sec mein':'Danav aane mein '+Math.max(1,Math.ceil(TN.nx))+' sec';if(th){const a=$('dtt');a.style.setProperty('--n',(TN.gas*100).toFixed(1)+'%');a.classList.toggle('low',TN.gas<.2||!!TN.me.dry);a.classList.toggle('run',!TN.me.air&&(TN.me.rt||0)>.1&&TN.gas<1);$('dtx').style.setProperty('--n',(TN.josh*100).toFixed(1)+'%')}")
g("if(h.textContent!==t)h.textContent=t}const ds=","if(h.textContent!==t){h.textContent=t;TN.ht=TN.t}h.classList.toggle('on',TN.t-(TN.ht??0)<7)}const ds=")
g("const t=RS.saved+' log bachaye, '+RS.nm+' ki taraf';","const t=th?RS.saved+' log bachaye':RS.saved+' log bachaye, '+RS.nm+' ki taraf';")
g("hudT=.1;if(CH)wanted();","hudT=.1;if(TCH())document.body.classList.toggle('lbl',G.mode==='play'&&G.elapsed<14);if(CH)wanted();")
g('<span class="p-${k}">${PWR[k][1]}<b>','<span class="p-${k}"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="${PWI[k]}"/></svg><em>${PWR[k][1]}</em><b>')
g("function pwUi(){","const PWI="+repr({'tanki':IC['tanki'],'charkhi':IC['charkhi'],'dhaar':IC['talwar'],'kavach':IC['kavach']})+";\nfunction pwUi(){")
g("x=clamp(s.b?x<innerWidth/2?innerWidth:0:x,44,innerWidth-44);y=clamp(y,90,innerHeight*.6)","{const t=TCH(),m=t?16:44;x=clamp(s.b?x<innerWidth/2?innerWidth:0:x,m,innerWidth-m);y=clamp(y,t?Math.min(150,innerHeight*.34):90,innerHeight*(t?.52:.6))}")
g("clamp(s.x,96,innerWidth-110)","clamp(s.x,TCH()?52:96,innerWidth-(TCH()?52:110))")
g("const f=clamp(D*.055,.5,3.4);","const f=clamp(D*.055,.5,3.4)*(TCH()?.62:1);")
g("const k=clamp(d*.075,.45,4.6);f.tag","const k=clamp(d*.075,.45,4.6)*(TCH()?.60:1);f.tag")
g("w=clamp(d*.075,1.1,5.4);s.position","w=clamp(d*.075,1.1,5.4)*(TCH()?.58:1);s.position")
# names: a dot of the friend's colour and white letters, no box
g("$('jan').textContent=$('djan')","$('jan').setAttribute('aria-label',WPN[RD][1]);$('jan').lastElementChild.textContent=$('djan')")
for v in('p','f'):
    a="x.font='800 60px \"Baloo 2\",system-ui,sans-serif';const w=Math.min(500,x.measureText(%s.n).width+52);"%v; i=s.index(a); j=s.index("x.fillText(%s.n,256,56);"%v,i)
    assert j-i<700; s=s[:i]+"nameTag(x,%s.n,%s.c);"%(v,v)+s[j+len("x.fillText(%s.n,256,56);"%v):]
g("const TCH=()=>","/* a name above a head */\nfunction nameTag(x,n,c){x.font='700 56px \"Baloo 2\",system-ui,sans-serif';x.textBaseline='middle';const w=Math.min(440,x.measureText(n).width),l=256-(w+36)/2;x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=10;x.shadowOffsetY=2;x.fillStyle=c;x.beginPath();x.arc(l+11,56,11,0,7);x.fill();x.fillStyle='#fff';x.textAlign='left';for(let i=0;i<2;i++)x.fillText(n,l+36,59,440)}\nconst TCH=()=>")
g("$('bsound').textContent=mute?'Sound off':'Sound on'});","$('bsound').textContent=$('psnd').textContent=mute?'Sound off':'Sound on'});on('psnd',()=>$('bsound').click());on('pfeel',()=>{pause(false);$('feel').hidden=false});")
open(J,'w').write(s)
