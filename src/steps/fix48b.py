H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
g("BR.vis=1;for(const m of brPools())m.count=0;","BR.vis=1;if(brPools().some(m=>!m))return;for(const m of brPools())m.count=0;")
g("function frame(now){if(!LR.stop)requestAnimationFrame(frame);","function frame(now){if(!LR.stop)requestAnimationFrame(frame);try{frame_(now)}catch(e){oops(e)}}\n/* a mistake in one frame is shown small on screen and the game keeps running */\nconst OOPS=new Set();function oops(e){const m=String(e&&e.message||e).slice(0,120),w=((e&&e.stack||'').split('\\n')[1]||'').trim().replace(/^at /,'').replace(/\\(?(https?|blob):[^)]*?:(\\d+):\\d+\\)?/,'L$2').slice(0,60);console.error(e);if(OOPS.has(m))return;OOPS.add(m);const b=document.getElementById('oops');if(!b)return;b.textContent='Galti: '+m+(w?' ('+w+')':'');b.hidden=false;clearTimeout(oops.t);oops.t=setTimeout(()=>b.hidden=true,9000)}\naddEventListener('error',e=>oops(e.error||e.message));addEventListener('unhandledrejection',e=>oops(e.reason));\nfunction frame_(now){")
h=h.replace('<div id="nblur"','<div id="oops" role="status" hidden style="position:fixed;left:8px;bottom:8px;z-index:20;max-width:calc(100vw - 16px);background:rgba(150,10,30,.88);color:#fff;font:600 11px/1.3 system-ui,sans-serif;padding:3px 8px;border-radius:6px;pointer-events:none"></div><div id="nblur"',1)
assert 'id="oops"' in h
open(J,'w').write(s); open(H,'w').write(h)
s=open(J).read()
a="const LR=window.LR={"; assert s.count(a)==1
D=open('dbg.js').read().strip()
s=s.replace(a,a+D)
open(J,'w').write(s)
s=open(J).read()
a="const ready=()=>{const[ci,cj]=tij(P.x,P.z);for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const a=ci+i,b=cj+j;if(a>=0&&b>=0&&a<C.nx&&b<C.nz&&!TL[a+','+b])return false}return true};"
assert s.count(a)==1
s=s.replace(a,"/* ready = every tile that stream() would load around the bike is there (same circle, so a low quality ring can never wait for a tile nobody loads) */\nconst ready=()=>{const[ci,cj]=tij(P.x,P.z),rg=Math.max(1,Q.ring);for(let i=ci-rg;i<=ci+rg;i++)for(let j=cj-rg;j<=cj+rg;j++){if(i<0||j<0||i>=C.nx||j>=C.nz)continue;const d=Math.hypot(C.x0+(i+.5)*C.T-P.x,C.z0+(j+.5)*C.T-P.z);if(d<(rg+.45)*C.T&&!TL[i+','+j])return false}return true};")
open(J,'w').write(s)
s=open(J).read()
a="function settle(){const run=()=>{if(!pend)return;if(ready()){const f=pend;pend=null;f()}else setTimeout(run,30)};"
assert s.count(a)==1
s=s.replace(a,"function settle(){const t0=performance.now(),run=()=>{if(!pend)return;if(ready()||performance.now()-t0>15000){const f=pend;pend=null;f()}else{stream(P.x,P.z,2);setTimeout(run,30)}};")
open(J,'w').write(s)
