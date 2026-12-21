# Instagram follow button: menu header and pause card -> instagram.com/goricky97
H='/home/claude/game/head.html'; h=open(H).read()
def hr(a,b):
    global h; assert h.count(a)==1,a[:60]; h=h.replace(a,b)
hr('<span>Dost ko bhejo</span></button></header>','<span>Dost ko bhejo</span></button><a id="igm" class="lk igm" href="https://www.instagram.com/goricky97/" target="_blank" rel="noopener" aria-label="Instagram pe follow karo"><i aria-hidden="true">📸</i> <span>Follow</span></a></header>')
hr('<button id="psh" class="psh">📲 Dost ko bhejo</button></div>','<button id="psh" class="psh">📲 Dost ko bhejo</button><a id="pig" class="pig" href="https://www.instagram.com/goricky97/" target="_blank" rel="noopener">📸 Insta pe follow karo</a></div>')
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
#menu header .igm{margin-left:8px;text-decoration:none;color:#fff;background:linear-gradient(45deg,#f9a33b,#e6406a 45%,#9b3fd1);border-color:#ffb3cd}
#menu header .igm i{font-size:15px}
#paused .pig{display:block;text-align:center;text-decoration:none;color:#fff;font-weight:800;background:linear-gradient(45deg,#f9a33b,#e6406a 45%,#9b3fd1);border:1px solid #ffb3cd;border-radius:10px;padding:10px 14px;margin-top:8px}
</style>'''+h[_i:]
open(H,'w').write(h)
r("function palDown(u,side,","setTimeout(()=>{for(const[i,k]of[['igm','insta_menu'],['pig','insta_pause']]){const e=$(i);if(e)e.addEventListener('click',()=>{sfx('menu');trk('insta');trk(k)})}},0);\nfunction palDown(u,side,")
# a Paul line or his call card must never cover the pause card: hide both while it is open, and subtitles never catch taps
h=open(H).read()
_i=h.rfind('</style>')+8
h=h[:_i]+'''<style>
.csub{pointer-events:none}
body.pzd #csub,body.pzd #call,body:has(#paused:not([hidden])) #csub,body:has(#paused:not([hidden])) #call{display:none!important}
</style>'''+h[_i:]
open(H,'w').write(h)
r("function palDown(u,side,","setTimeout(()=>{const P=$('paused');if(P){const f=()=>document.body.classList.toggle('pzd',!P.hidden);new MutationObserver(f).observe(P,{attributes:true,attributeFilter:['hidden']});f()}},0);\nfunction palDown(u,side,")

open('/home/claude/game/game.js','w').write(s)
