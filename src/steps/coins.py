# Sikke (coins.js): danav kills and wins pay coins; most Apna Rider clothes cost coins
H='/home/claude/game/head.html';h=open(H).read()
def hr(a,b):
    global h; assert h.count(a)==1,a[:60]; h=h.replace(a,b)
hr('<div class="card avc"><h2>Apna Rider</h2>','<div class="card avc"><h2>Apna Rider <span class="avcn">🪙 <b id="avcoin">0</b></span></h2><p class="avcnh">Daanav giraao, sikke kamao, naye kapde kholo</p><div id="avbuy" class="avbuy" role="status" hidden></div>')
hr('<span id="dkl"></span>','<span id="dkl"></span><span id="dcn"></span>')
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
#avs h2 .avcn{float:right;font-size:16px;color:#8a5a00;background:#fff3c4;border:1px solid #f1d27a;border-radius:999px;padding:2px 10px}
#avs .avcnh{margin:-4px 0 8px;font-size:12px;color:#6b5a44}
#avs .avbuy{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 8px;padding:8px 10px;border-radius:12px;background:#fff3c4;border:1px solid #f1d27a;color:#2b2118;font-size:14px}
#avs .avbuy span{flex:1}#avs .avbuy em{flex-basis:100%;font-style:normal;font-size:13px;color:#8a3b00}
#avs .avbuy button{font:800 14px Outfit,system-ui,sans-serif;padding:8px 14px;border-radius:10px;border:0;background:linear-gradient(180deg,#ffd54a,#ffb300);color:#1b1200}
#avs .avrow .th{position:relative}#avs .avrow .th.lk i{filter:grayscale(.85) brightness(.85);opacity:.7}
#avs .avlk{position:absolute;left:2px;right:2px;bottom:2px;font:800 10px/1.4 Outfit,system-ui,sans-serif;color:#fff;background:rgba(20,12,4,.72);border-radius:6px;text-align:center}
#dcn{margin-left:8px;color:#ffd54a;font-weight:800}
</style>'''+h[_i:]
open(H,'w').write(h)
s=open('/home/claude/game/game.js').read()
J=open('/home/claude/imp50/coins.js').read()
r("function palDown(u,side,",J+"\nfunction palDown(u,side,")
r('<button class="th" data-i="${i}" aria-pressed="${AV[key]===i}" aria-label="${g.n}" title="${g.n}"><i style="${th(base+i)}"></i></button>','<button class="th${avOwn(key,i)?\'\':\' lk\'}" data-i="${i}" aria-pressed="${AV[key]===i}" aria-label="${g.n}${avOwn(key,i)?\'\':\', \'+cnPrice(key,i)+\' sikke\'}" title="${g.n}"><i style="${th(base+i)}"></i>${avLockTag(key,i)}</button>')
r("E.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;sfx('menu',.6);AV[key]=+b.dataset.i;","E.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;const ii=+b.dataset.i;if(!avOwn(key,ii)){avBuy(key,ii,b,list);return}$('avbuy').hidden=true;sfx('menu',.6);AV[key]=+b.dataset.i;")
r("if(me){TN.josh=Math.min(1,TN.josh+.12);","if(me){cnAdd(g.boss||g.dr||g.sc>=.3?40:10);TN.josh=Math.min(1,TN.josh+.12);")
r("tnSnd('ghanta');tnBan('Fateh mubarak!','Qayamat tal gayi');","tnSnd('ghanta');tnBan('Fateh mubarak!','Qayamat tal gayi');cnAdd(100);",2)
r("function tnBegin(){","function tnBegin(){TN.cn=0;setTimeout(cnHud,0);")
r("[['Round',TN.wave+' / '+WAVES.length],","[['Round',TN.wave+' / '+WAVES.length],['Sikke mile','+'+(TN.cn||0)+' 🪙 (kul '+CN.n+')'],")
open('/home/claude/game/game.js','w').write(s)
