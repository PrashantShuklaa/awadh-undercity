H='/home/claude/game/head.html'; h=open(H).read()
a='<button id="tomenu">Menu</button></div></div></div>'; assert h.count(a)==1
h=h.replace(a,'<button id="tomenu">Menu</button></div><div class="shrow"><button id="shr" class="shr">📲 WhatsApp pe dost ko bhejo</button><button id="shr2" class="shr2" aria-label="Aur kahin share karo" hidden>🔗</button></div></div></div>')
a='</head>'; assert h.count(a)==1
h=h.replace(a,'''<style>
#over .shrow{display:flex;gap:8px;margin-top:12px}
#over .shr{flex:1;min-height:46px;border-radius:12px;border:2px solid #0d6b38;background:#25d366;color:#05301a;font:800 16px Outfit,system-ui,sans-serif;cursor:pointer}
#over .shr2{width:52px;min-height:46px;border-radius:12px;font-size:20px;cursor:pointer}
</style>
</head>''')
open(H,'w').write(h)
s=open('/home/claude/game/game.js').read()
r("function begin(kind){trk('start');","function begin(kind){SH.k='';trk('start');")
r("function raceEnd_(){trk('race_done');","function raceEnd_(){SH.k=RC.pos===1?'race_win':'race';trk('race_done');")
r("store.set('lr-ng',1);trk('ak_ng')","store.set('lr-ng',1);trk('ak_ng');SH.k='ng'")
r("function palDown(u,side,",r'''const SH={k:'',u:'https://sssricky97.github.io/awadh-undercity/'};
function shText(){const k=SH.k||(G.kind==='dev'?(TN.won?'dev_won':'dev'):G.kind);const m={
 ng:'Maine Awadh Undercity mein AKKI ko hara ke uski hari Sher 650 bike jeet li! 😎🏍️ Himmat hai to tum bhi jeet ke dikhao 👉',
 race_win:'Maine Awadh Undercity mein Lucknow ki street race jeet li! 🏍️🔥 Mujhe hara sakte ho? 👉',
 race:'Lucknow ki galiyon mein bike race, police chase aur maar-dhaad! 🏍️🚓 Free game, phone par khelo 👉',
 dev_won:'Maine Awadh Undercity mein danavon se Lucknow bacha liya! 👹⚔️ Tum bhi Raat-e-Qayamat khelo 👉',
 dev:'Rumi Darwaza par bade-bade danav aa gaye hain! 👹 Lucknow bachane chalo, free game 👉',
 play:'Lucknow mein delivery karke '+($('big').textContent||'')+' kamaye! 🍢🏍️ Tum kitna kamaoge? 👉'};
 return m[k]||'Lucknow ka apna 3D game: race, police chase aur danav ladaai! 🏍️👹 Free, phone par khelo 👉'}
setTimeout(()=>{if(navigator.share)$('shr2').hidden=false;
 on('shr',()=>{sfx('menu');trk('share');window.open('https://wa.me/?text='+encodeURIComponent(shText()+' '+SH.u),'_blank','noopener')});
 on('shr2',()=>{sfx('menu');trk('share');navigator.share({title:'Awadh Undercity',text:shText(),url:SH.u}).catch(()=>{})})},0);
function palDown(u,side,''')
open('/home/claude/game/game.js','w').write(s)
