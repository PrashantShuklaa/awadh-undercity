# share from the menu and the pause card too (players rarely reach the result screen)
H='/home/claude/game/head.html'; h=open(H).read()
def hr(a,b):
    global h; assert h.count(a)==1,a[:60]; h=h.replace(a,b)
hr('<span id="lkn">Pasand aaya?</span></button></header>','<span id="lkn">Pasand aaya?</span></button><button id="shm" class="lk shm" aria-label="Dost ko bhejo"><i aria-hidden="true">📲</i> <span>Dost ko bhejo</span></button></header>')
hr('<button id="quit">Menu</button></div>','<button id="quit">Menu</button><button id="psh" class="psh">📲 Dost ko bhejo</button></div>')
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
#menu header .shm{margin-left:8px;background:#1f8f4e;border-color:#7be3a6}
#menu header .shm i{font-size:15px}
#paused .psh{background:#25d366;color:#05301a;border-color:#0d6b38;font-weight:800}
.touch #paused .psh{background:#25d366!important;color:#05301a!important}
</style>'''+h[_i:]
open(H,'w').write(h)
s=open('/home/claude/game/game.js').read()
r("function palDown(u,side,",r'''function shareGo(src){sfx('menu');trk('share');trk('share_'+src);const t=shText(),u=SH.u+'?s='+src;if(navigator.share&&document.body.classList.contains('touch')){navigator.share({title:'Awadh Undercity',text:t,url:u}).catch(()=>{})}else window.open('https://wa.me/?text='+encodeURIComponent(t+' '+u),'_blank','noopener')}
setTimeout(()=>{$('shm').addEventListener('click',()=>{SH.k='';shareGo('menu')});$('psh').addEventListener('click',()=>shareGo('pause'))},0);
function palDown(u,side,''')
open('/home/claude/game/game.js','w').write(s)
