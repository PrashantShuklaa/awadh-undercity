# end card: a like button for those who have not liked yet, and after a battle "Doston ke saath khelo"
H='/home/claude/game/head.html';h=open(H).read()
a='<ul id="stats"></ul><div class="row"><button class="go" id="again">'
assert h.count(a)==1
h=h.replace(a,'<div class="ovx"><button id="olk" class="olk" type="button" hidden>🤍 Pasand aaya? Like karo</button><button id="omp" class="omp" type="button" hidden>👥 Doston ke saath khelo</button></div><ul id="stats"></ul><div class="row"><button class="go" id="again">')
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
#over .ovx{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:10px 0}
#over .ovx button{flex:1 1 180px;font:800 15px Outfit,system-ui,sans-serif;padding:11px 14px;border-radius:12px;cursor:pointer}
#over .olk{background:#fff0f4;color:#b0124a;border:2px solid #f5a3bf}#over .olk.on{background:#ffd6e4}
#over .omp{background:linear-gradient(180deg,#ffd54a,#ffb300);color:#1b1200;border:2px solid #e9a400}
</style>'''+h[_i:]
open(H,'w').write(h)
s=open('/home/claude/game/game.js').read()
r("if(G.kind==='dev')tnEnd();$('over').hidden=false;","if(G.kind==='dev')tnEnd();$('over').hidden=false;ovxUi();")
s=s.replace("const SH={k:'',u:'https://sssricky97.github.io/awadh-undercity/'};",'''const SH={k:'',u:'https://sssricky97.github.io/awadh-undercity/'};
function ovxUi(){const l=$('olk'),m=$('omp');l.hidden=!!LK.me;l.classList.remove('on');l.textContent='🤍 Pasand aaya? Like karo';m.hidden=!(G.kind==='dev'&&!MP.on)}
setTimeout(()=>{$('olk').addEventListener('click',()=>{if(!LK.me)$('like').click();const l=$('olk');l.classList.add('on');l.textContent='❤️ Shukriya!';trk('like_end')});
 $('omp').addEventListener('click',()=>{trk('mp_end');$('tomenu').click();setTimeout(()=>{if(G.mode==='menu')mpOpen()},400)})},0);''',1)
assert 'function ovxUi' in s
open('/home/claude/game/game.js','w').write(s)
