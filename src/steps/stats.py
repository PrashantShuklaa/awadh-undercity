H='/home/claude/game/head.html'; h=open(H).read()
a='<p id="mtag"></p></header>'; assert h.count(a)==1
h=h.replace(a,'<p id="mtag"></p><button id="like" class="lk" aria-pressed="false" aria-label="Game pasand aaya? Like karo"><i aria-hidden="true">🤍</i> <span id="lkn">Pasand aaya?</span></button></header>')
a='</head>'; assert h.count(a)==1
h=h.replace(a,'''<style>
#menu header .lk{display:inline-flex;align-items:center;gap:6px;margin-top:9px;padding:5px 14px;min-height:34px;border-radius:999px;border:1.5px solid rgba(255,194,26,.75);background:rgba(11,16,32,.55);color:#fff;font:700 14px Outfit,system-ui,sans-serif;cursor:pointer;backdrop-filter:blur(4px)}
#menu header .lk i{font-style:normal;font-size:16px;line-height:1}
#menu header .lk.on{background:#c9203a;border-color:#ffd0d6}
#menu header .lk.pop i{animation:lkpop .5s}@keyframes lkpop{40%{transform:scale(1.7)}}
</style>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token":"b1c42b54d1b9488fa4d61f3cb64e681e"}'></script>
</head>''')
open(H,'w').write(h)
s=open('/home/claude/game/game.js').read()
r("function begin(kind){","function begin(kind){trk('start');trk('m_'+kind);")
r("function raceEnd_(){","function raceEnd_(){trk('race_done');if(RC.pos===1)trk('race_win');")
r("function akEnd(){const a=RC.ak;if(!a){AKL.lv=0;return}","function akEnd(){const a=RC.ak;if(!a){AKL.lv=0;return}trk(a.test?'ak_test':'ak_race');")
r("store.set('lr-ng',1)","store.set('lr-ng',1);trk('ak_ng')")
r("function palDown(u,side,",r'''const STATS='https://awadh-stats.rickycreation97.workers.dev',STON=(/(^|\.)github\.io$/.test(location.hostname)||!!window.LR_TRK)&&!navigator.webdriver&&!/bot|crawl|spider|slurp|Google-InspectionTool|Googlebot|HeadlessChrome|Lighthouse|PTST|facebookexternalhit|WhatsApp/i.test(navigator.userAgent);
const SU=(()=>{let u=store.get('lr-uid');if(typeof u!=='string'||!/^[a-z0-9]{8,40}$/.test(u)){u=(Math.random().toString(36).slice(2)+Date.now().toString(36)).replace(/[^a-z0-9]/g,'').slice(0,20);store.set('lr-uid',u)}return u})();
function trk(e){if(!STON)return;try{fetch(STATS+'/e',{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify({u:SU,e}),keepalive:true}).catch(()=>{})}catch(_){}}
const LK={me:store.get('lr-liked')?1:0,n:null};
function lkUi(){const b=$('like');if(!b)return;b.classList.toggle('on',!!LK.me);b.setAttribute('aria-pressed',LK.me?'true':'false');b.querySelector('i').textContent=LK.me?'❤️':'🤍';const n=LK.n?LK.n.toLocaleString('en-IN'):'';$('lkn').textContent=LK.me?(n||'Pasand hai'):('Pasand aaya?'+(n?' · '+n:''))}
setTimeout(()=>{trk('open');lkUi();if(STON)fetch(STATS+'/likes?u='+SU).then(r=>r.json()).then(d=>{if(typeof d.n==='number')LK.n=d.n;if(d.me){LK.me=1;store.set('lr-liked',1)}lkUi()}).catch(()=>{});
 $('like').addEventListener('click',()=>{const b=$('like');b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');if(LK.me)return;LK.me=1;store.set('lr-liked',1);if(LK.n!=null)LK.n++;lkUi();trk('like');
  if(STON)fetch(STATS+'/like',{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify({u:SU})}).then(r=>r.json()).then(d=>{if(typeof d.n==='number'){LK.n=d.n;lkUi()}}).catch(()=>{})})},0);
function palDown(u,side,''')

open('/home/claude/game/game.js','w').write(s)
