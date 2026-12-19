import re
h=open('/home/claude/game/head.html').read()
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:80]); h=h.replace(a,b)
i=h.index('<section id="menu">'); j=h.index('<div class="credit">Map data'); 
new='''<section id="menu">
  <div id="mfade" aria-hidden="true"></div>
  <header><h1>Lucknow Rush</h1><p id="mtag"></p></header>
  <div id="modes" role="group" aria-label="Mode chuno"><button id="dev" disabled aria-pressed="false"><b>Attack on Lucknow</b><span>Taar se udo, talwar se danav giraao, logon ko nikaalo</span></button><button id="play" disabled aria-pressed="false"><b>Delivery</b><span>Garam kebab time par pahunchao</span></button><button id="race" disabled aria-pressed="false"><b>Race</b><span>Dosto se shart lagao, jeeto</span></button><button id="tour" disabled aria-pressed="false"><b>Lucknow darshan</b><span>Mashhoor jagah ek ek karke dekho</span></button></div>
  <footer>
    <div class="picks"><div id="mdf" role="group" aria-label="Kitna mushkil"><button data-d="0" aria-pressed="false">Easy</button><button data-d="1" aria-pressed="false">Medium</button><button data-d="2" aria-pressed="false">Hard</button></div><label class="from" for="place"><span class="lb">Jagah</span> <select id="place" aria-label="Kahan se shuru"></select></label><label class="from" for="tod"><span class="lb">Samay</span> <select id="tod" aria-label="Samay"></select></label><label class="from" for="rider"><span class="lb">Rider</span> <select id="rider" aria-label="Rider"></select></label><label class="from nodev" for="bike"><span class="lb">Bike</span> <select id="bike" aria-label="Bike"></select></label><label class="from nodev" for="ctl"><span class="lb">Control</span> <select id="ctl" aria-label="Control"><option value="easy">Aasaan</option><option value="manual">Manual</option></select></label></div>
    <div class="gorow"><button id="start" class="go" disabled>Lucknow ban raha hai… 0%</button><p class="keys" id="keys"></p></div>
    <div id="bar"><i></i></div>
  </footer>
'''
h=h[:i]+new+h[j:]
css='''<style>
/* the menu: cards on the left, the chosen stage alive behind them */
#menu{display:grid;grid-template:auto 1fr auto/minmax(0,1fr);gap:clamp(10px,2.2vh,22px);padding:clamp(14px,3.4vh,38px) clamp(14px,3.6vw,48px)}
#menu::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(24,14,20,.62),rgba(24,14,20,.18) 46%,rgba(24,14,20,0) 62%),linear-gradient(0deg,rgba(24,14,20,.55),rgba(24,14,20,0) 34%);pointer-events:none}
#menu header,#modes,#menu footer{position:relative}#menu .credit{z-index:2;bottom:4px;right:8px}#menu #mfade{position:fixed;inset:0;background:#120b10;opacity:0;transition:opacity .22s;pointer-events:none;z-index:0}#mfade.on{opacity:1}#menu header,#modes,#menu footer{z-index:1}
#menu h1{font-size:clamp(44px,min(8.4vw,15vh),104px);line-height:.9}
#menu header p{margin:8px 0 0;display:block;background:none;border:0;padding:0;color:#fffdf6;font-size:clamp(16px,1.7vw,21px);font-weight:700;text-shadow:0 2px 0 rgba(28,20,24,.85),0 0 14px rgba(28,20,24,.7)}
#modes{align-self:center;display:flex;flex-direction:column;gap:9px;width:min(400px,100%)}
#modes button{position:relative;min-height:50px;justify-content:center;padding:7px 16px 8px;background:rgba(255,253,246,.93);color:var(--ink);box-shadow:0 3px 0 var(--ink);transition:transform .18s,background .18s;width:88%}
#modes button span{display:none}#modes b{font-size:19px}
#modes button[aria-pressed=true]{width:100%;color:#fff;transform:translateX(10px);min-height:70px;justify-content:center;box-shadow:0 4px 0 var(--ink),0 0 0 3px var(--gold)}#modes button[aria-pressed=true] span{display:block}#modes button[aria-pressed=true] b{font-size:25px}
#modes #dev[aria-pressed=true]{background:#d9480f}#modes #play[aria-pressed=true]{background:var(--red)}#modes #race[aria-pressed=true]{background:#b01468}#modes #tour[aria-pressed=true]{background:var(--teal)}#modes #play,#modes #race,#modes #tour,#modes #dev{background:rgba(255,253,246,.93)}
#menu footer{max-width:none!important}#menu .picks{margin:0;display:flex;flex-wrap:wrap;gap:9px;align-items:stretch}#menu .picks .from{margin:0;padding:2px 5px 2px 12px}
#mdf{display:flex;border:2px solid var(--ink);border-radius:8px;overflow:hidden;background:var(--plate)}#mdf button{border:0;border-radius:0;min-height:44px;padding:6px 15px;background:none}#mdf button+button{border-left:2px solid var(--ink)}#mdf button[aria-pressed=true]{background:#d9480f;color:#fff}
#menu:not([data-m=dev]) #mdf,#menu[data-m=dev] .nodev{display:none}
.gorow{display:flex;align-items:center;gap:16px;margin-top:12px}#start{min-width:270px;min-height:62px;font-size:24px}#start:disabled{filter:saturate(.45) brightness(.95);cursor:default}#menu .keys{margin:0;padding:0;background:none;border:0;color:#fffdf6;font-weight:600;font-size:15px;max-width:52ch;text-shadow:0 1px 0 rgba(28,20,24,.9),0 0 10px rgba(28,20,24,.8)}
#menu[data-m=dev] #start{background:#d9480f}#menu[data-m=race] #start{background:#b01468}#menu[data-m=tour] #start{background:var(--teal)}
@media(max-width:700px){#menu .picks .lb{display:none}#menu .picks .from{padding:2px}#menu .picks{display:grid;grid-template-columns:1fr 1fr;gap:7px}#menu .picks .from{width:auto}#menu .picks select{width:100%;max-width:none}#mdf{grid-column:1/-1}#mdf button{flex:1}#modes{align-self:end;display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%}#modes button,#modes button[aria-pressed=true]{width:100%;min-height:50px;transform:none;padding:6px 11px;justify-content:center}#modes b,#modes button[aria-pressed=true] b{font-size:17px;line-height:1.1}#modes button[aria-pressed=true] span{display:none}#menu::before{background:linear-gradient(0deg,rgba(24,14,20,.66),rgba(24,14,20,0) 56%),linear-gradient(180deg,rgba(24,14,20,.5),rgba(24,14,20,0) 26%)}.gorow{margin-top:9px}#start{width:100%;min-width:0;min-height:56px;font-size:21px}#menu .keys{display:none}#menu footer{padding-bottom:20px}}
@media(max-height:560px) and (min-width:701px){#menu{gap:6px;padding-block:8px 22px}#menu h1{font-size:36px}#menu header{display:flex;align-items:baseline;gap:14px}#menu header p{margin:0;font-size:15px}#menu .credit{top:auto;bottom:0;font-size:11px}#modes{gap:5px;width:290px}#modes button,#modes button[aria-pressed=true]{min-height:40px;padding:3px 12px}#modes b{font-size:16px}#modes button[aria-pressed=true] b{font-size:18px}#modes button[aria-pressed=true] span{display:none}#menu .keys{display:none}.gorow{margin-top:0}#start{min-height:46px;font-size:17px;min-width:0;white-space:nowrap;padding:6px 14px}#menu footer{display:flex;gap:9px;align-items:center;flex-wrap:nowrap}#menu .picks{gap:6px;flex-wrap:nowrap}#menu .picks .lb{display:none}#menu .picks .from{padding:2px}#menu .picks select{max-width:108px;font-size:14px}#mdf button{padding:4px 9px;font-size:14px}}
</style>
'''
k=h.index('<style>\n#road{font-size'); 
# last word on styles: after every other rule of the head part
e=h.rindex('</style>')+len('</style>')
h=h[:e]+'\n'+css+h[e:]
r('a landmark tour, free ride, four bikes','a landmark tour, a giant-fighting rescue mode called Attack on Lucknow, races, four bikes')
open('/home/claude/game/head.html','w').write(h)
