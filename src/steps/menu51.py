H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r('family=Baloo+2:wght@500;700;800&family=Modak&display=swap','family=Baloo+2:wght@500;700;800&family=Modak&family=Cinzel:wght@700;900&family=Outfit:wght@400;500;600;700&display=swap')
r('<span class="lb">Jagah</span>','<span class="lb">Places</span>'); r('<span class="lb">Samay</span>','<span class="lb">Time</span>')
r('<label class="from" for="place">','<label class="from" for="place">'); 
r('<div id="mdf" role="group" aria-label="Kitna mushkil">','<div class="from fdf"><span class="lb">Level</span><div id="mdf" role="group" aria-label="Level">'); r('<button data-d="2" aria-pressed="false">Hard</button></div>','<button data-d="2" aria-pressed="false">Hard</button></div></div>')
r('<span class="lb">Bike</span>','<span class="lb">Bike</span>'); 
# words
g("din:{n:'Dopahar',","din:{n:'Day',"); g("shaam:{n:'Shaam',","shaam:{n:'Evening',"); g("raat:{n:'Raat',","raat:{n:'Night',"); g("n:'Toofan (Dev wali raat)'","n:'Storm Night'")
g("hero:'Hero (aap khud)'","hero:'King'")
g("t:'Tang galiyan, garam order, ghadi chal rahi hai',go:'Delivery shuru karo'","t:'Garam order. Tang galiyan. Ghadi chalu.',go:'Start Delivery'")
g("t:'Dost taiyaar hain, shart lagao aur nikal lo',go:'Race par chalo'","t:'Shart lagao. Gali jeeto.',go:'Start Race'")
g("t:'Danav aa rahe hain. Udo, lado, sheher bachao',go:'Ladaai shuru karo'","t:'Aaj raat Lucknow tumhare bharose hai.',go:'Start Battle'")
g("t:'Nawabon ka sheher, ek ek jagah aaram se',go:'Darshan shuru karo'","t:'Nawabon ka shehar, aaram se.',go:'Start Tour'")
g("'W A S D se daudo, Space dabaye rakho: udo, Z talwar, X chakri, Shift gas, Q agla danav.':'W A S D ya arrow keys se chalao. Space drift, H horn, C camera, P pause.'",
  "'WASD Run · Space Fly · Z Sword · X Spin · Shift Gas · Q Next target':'WASD / Arrows Ride · Space Drift · H Horn · C Camera · P Pause'")
css='''<style>
/* ===== premium menu: glass, quiet type, one gold action ===== */
#menu{--gl:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.05));--gb:rgba(255,255,255,.2);--gs:inset 0 1px 0 rgba(255,255,255,.22),0 10px 28px rgba(0,0,0,.28);font-family:Outfit,"Baloo 2",system-ui,sans-serif;color:#fff}
#menu::before{background:linear-gradient(90deg,rgba(10,7,12,.78),rgba(10,7,12,.35) 40%,rgba(10,7,12,0) 64%),linear-gradient(0deg,rgba(10,7,12,.72),rgba(10,7,12,0) 34%)!important}
#menu h1{font-family:Cinzel,Georgia,serif!important;font-weight:900;font-size:clamp(34px,min(6.4vw,11vh),82px)!important;line-height:.95;letter-spacing:.04em;text-transform:uppercase;-webkit-text-stroke:0!important;color:#e9edf2;background:linear-gradient(180deg,#ffffff 0,#dfe5ec 38%,#8d97a3 52%,#e3e8ee 70%,#a9b2bd 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 3px 0 rgba(0,0,0,.55)) drop-shadow(0 0 22px rgba(0,0,0,.45));text-shadow:none!important;margin:0}
#menu h1 .aw{font-family:Cinzel,Georgia,serif;font-weight:700;font-size:.34em!important;letter-spacing:.62em!important;color:#ffc21a;background:linear-gradient(180deg,#ffe9a6,#ffc21a 55%,#b8800a);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;text-shadow:none!important;margin:0 0 .18em .08em!important}
#menu header p#mtag{font-family:Outfit,system-ui,sans-serif!important;font-weight:400!important;font-style:italic;font-size:clamp(13px,1.35vw,17px)!important;letter-spacing:.02em;color:rgba(255,255,255,.82)!important;text-shadow:0 1px 8px rgba(0,0,0,.7)!important;background:none!important;border:0!important;padding:0!important;margin:8px 0 0!important}
#menu header p#mtag::before{content:"";display:inline-block;width:28px;height:1px;background:#ffc21a;vertical-align:middle;margin-right:10px}
#modes{gap:7px!important}
#modes button{background:var(--gl)!important;border:1px solid var(--gb)!important;-webkit-backdrop-filter:blur(14px) saturate(140%);backdrop-filter:blur(14px) saturate(140%);box-shadow:var(--gs)!important;color:#fff!important;border-radius:14px!important;min-height:52px!important;padding:9px 16px 9px 18px!important;position:relative;overflow:hidden;transition:background .2s,border-color .2s,transform .12s;font-family:Outfit,system-ui,sans-serif}
#modes button b{font:600 17px/1.15 Outfit,system-ui,sans-serif!important;letter-spacing:.01em}
#modes button span{font:400 12.5px/1.3 Outfit,system-ui,sans-serif!important;opacity:.78;display:none}
#modes button[aria-pressed=true]{background:linear-gradient(180deg,rgba(255,206,80,.26),rgba(255,170,20,.08))!important;border-color:rgba(255,206,80,.75)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.3),0 0 0 1px rgba(255,194,26,.25),0 10px 30px rgba(255,170,20,.18)!important}
#modes button[aria-pressed=true]::before{content:"";position:absolute;left:0;top:10px;bottom:10px;width:3px;border-radius:2px;background:#ffc21a}
#modes button[aria-pressed=true] span{display:block}
#modes button:active{transform:scale(.985)}
#menu footer{display:flex!important;flex-wrap:wrap;align-items:flex-end;gap:12px!important}
#menu .picks{display:flex!important;flex-wrap:wrap!important;gap:6px!important;align-items:stretch;padding:6px;border-radius:16px;background:var(--gl);border:1px solid var(--gb);-webkit-backdrop-filter:blur(14px) saturate(140%);backdrop-filter:blur(14px) saturate(140%);box-shadow:var(--gs);margin:0!important;grid-template-columns:none!important}
#menu .picks .from{display:flex!important;flex-direction:column;align-items:flex-start;justify-content:center;gap:1px;margin:0!important;padding:5px 10px 5px 12px!important;background:rgba(0,0,0,.18)!important;border:1px solid rgba(255,255,255,.08)!important;border-radius:11px!important;width:auto!important;min-width:0}
#menu .picks .lb{display:block!important;font:600 9.5px/1 Outfit,system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#ffc21a;opacity:.9}
#menu .picks select{appearance:none;-webkit-appearance:none;background:transparent url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%23fff' stroke-width='1.6' fill='none'/%3E%3C/svg%3E") right 2px center no-repeat!important;color:#fff!important;font:500 15px/1.2 Outfit,system-ui,sans-serif!important;border:0!important;padding:2px 18px 2px 0!important;min-height:28px!important;max-width:150px!important;width:auto!important;cursor:pointer}
#menu .picks select option{color:#1c1418;background:#fff}
#menu #mdf{border:0!important;background:rgba(255,255,255,.08)!important;border-radius:9px!important;overflow:hidden;display:flex;margin-top:3px}
#menu #mdf button{font:500 13.5px/1 Outfit,system-ui,sans-serif!important;color:rgba(255,255,255,.8)!important;background:none!important;border:0!important;min-height:28px!important;padding:4px 11px!important;box-shadow:none!important}
#menu #mdf button[aria-pressed=true]{background:#ffc21a!important;color:#1c1418!important;font-weight:700!important;border-radius:8px!important}
#menu:not([data-m=dev]) .fdf,#menu[data-m=dev] .picks .nodev{display:none!important}#menu[data-m=dev] .fdf #mdf{display:flex!important}
#menu .gorow{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
#menu #start{font:700 19px/1.1 Outfit,system-ui,sans-serif!important;letter-spacing:.06em;text-transform:uppercase;min-height:58px!important;min-width:220px!important;width:auto!important;padding:10px 26px!important;border-radius:16px!important;color:#1c1418!important;background:linear-gradient(180deg,#ffe9a6 0,#ffc21a 46%,#e39a00 100%)!important;border:1px solid rgba(255,240,190,.9)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 10px 30px rgba(255,170,20,.35),0 2px 0 #7a4c00!important;text-shadow:0 1px 0 rgba(255,255,255,.35)}
#menu #start:disabled{background:linear-gradient(180deg,rgba(255,255,255,.2),rgba(255,255,255,.08))!important;color:#fff!important;border-color:rgba(255,255,255,.25)!important;box-shadow:var(--gs)!important;text-transform:none;letter-spacing:.01em;font-size:16px!important;filter:none!important}
#menu #start:not(:disabled):active{transform:translateY(1px) scale(.99)}
#menu .keys{display:block!important;flex:0 1 300px;margin:0!important;padding:0!important;background:none!important;border:0!important;font:400 12.5px/1.4 Outfit,system-ui,sans-serif!important;letter-spacing:.03em;color:rgba(255,255,255,.62)!important;text-shadow:0 1px 6px rgba(0,0,0,.8)!important}
.touch #menu .keys{display:none!important}
#menu .kt{border-radius:16px!important;border:1px solid rgba(255,194,26,.75)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 10px 28px rgba(0,0,0,.3)!important;min-height:58px}
#menu .credit{font-family:Outfit,system-ui,sans-serif;background:rgba(0,0,0,.35)!important;color:rgba(255,255,255,.7)!important;border:0!important;border-radius:8px}#menu .credit a,#menu .credit button{color:#fff!important}
/* wide screens: modes as a slim column */
@media(min-width:701px){#modes{width:min(340px,40vw)!important;display:flex!important;flex-direction:column!important}}
/* short landscape phones */
@media(max-height:560px) and (min-width:701px){#menu{gap:6px!important;padding:10px max(14px,env(safe-area-inset-right)) 14px max(16px,env(safe-area-inset-left))!important}#menu h1{font-size:30px!important}#menu header{display:block!important}#menu header p#mtag{font-size:12.5px!important;margin-top:3px!important}#modes{gap:5px!important;width:250px!important}#modes button{min-height:40px!important;padding:6px 12px 6px 14px!important}#modes button b{font-size:15px!important}#modes button span{font-size:11px!important}
 #menu footer{flex-wrap:nowrap!important;gap:8px!important}#menu .picks{flex-wrap:nowrap!important;padding:4px;gap:4px!important}#menu .picks .from{padding:3px 8px!important}#menu .picks select{font-size:13.5px!important;max-width:96px!important;min-height:24px!important}#menu #mdf button{padding:3px 7px!important;font-size:12.5px!important;min-height:24px!important}#menu .gorow{flex-wrap:nowrap;margin-left:auto}#menu #start{min-width:0!important;min-height:50px!important;font-size:13px!important;padding:8px 12px!important;letter-spacing:.02em;white-space:nowrap}#menu .credit{top:8px!important;bottom:auto!important;right:10px!important}#menu .picks select{max-width:90px!important}#menu .picks .lb{font-size:8.5px}#menu .kt{min-height:50px!important;padding:4px 10px 4px 42px!important}#menu .kt b{font-size:14px!important}#menu .kt span{font-size:12px!important}}
/* tall phones */
@media(max-width:700px){#menu{padding:max(14px,env(safe-area-inset-top)) 14px max(16px,env(safe-area-inset-bottom))!important;gap:10px!important}#menu h1{font-size:38px!important}#modes{display:grid!important;grid-template-columns:1fr 1fr!important;gap:7px!important}#modes button{min-height:50px!important;padding:8px 12px!important}#modes button span{display:none!important}#modes button b{font-size:15.5px!important}
 #menu footer{flex-direction:column;align-items:stretch!important;gap:9px!important}#menu .picks{display:grid!important;grid-template-columns:1fr 1fr!important}#menu .picks .fdf{grid-column:1/-1}#menu .picks select{max-width:none!important;width:100%!important}#menu .gorow{display:grid;grid-template-columns:auto 1fr;gap:9px}#menu #start{min-width:0!important;font-size:16px!important}}
@media(prefers-reduced-motion:reduce){#modes button{transition:none}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h); open(J,'w').write(s)
