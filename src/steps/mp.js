/* ---- Doston ke saath: rooms of 2-4 riders. A room is a 4-letter code on our Cloudflare worker; each rider sends where he is and what he is doing, the others draw him */
const MP={on:0,ws:null,id:0,host:0,code:'',peers:new Map(),st:'',tx:0,go:null,want:null,URL:window.MP_URL||'wss://awadh-rooms.rickycreation97.workers.dev'};
const MPA='ABCDEFGHJKMNPQRSTUVWXYZ23456789',MPLINK='https://sssricky97.github.io/awadh-undercity/';
function mpCode(){let s='';for(let i=0;i<4;i++)s+=MPA[Math.random()*MPA.length|0];return s}
function mpAv(){return{tp:AV.tp,pt:AV.pt,ht:AV.ht,gl:AV.gl,gm:AV.gm}}
function mpSay(t){const e=$('mpst');if(e)e.textContent=t}
function mpJoin(code){code=String(code||'').toUpperCase().replace(/[^A-Z0-9]/g,'').slice(0,6);if(code.length<4){mpSay('Code 4 akshar ka hota hai');return}
  mpLeave(1);const n=($('mpn').value||AV.n||'').replace(/[<>&"]/g,'').slice(0,12).trim();if(!n){mpSay('Pehle apna naam likho');$('mpn').focus();return}AV.n=n;avSave();
  MP.code=code;MP.st='conn';mpSay('Jud rahe hain…');mpUi();
  let ws;try{ws=new WebSocket(MP.URL+'/r/'+code+'?n='+encodeURIComponent(n)+'&k='+RD+'&av='+encodeURIComponent(JSON.stringify(mpAv())))}catch(e){mpSay('Room se judna nahi hua');MP.st='';mpUi();return}
  MP.ws=ws;ws.onmessage=e=>{let o;try{o=JSON.parse(e.data)}catch(_){return}mpMsg(o)};
  ws.onclose=ev=>{if(MP.ws!==ws)return;const was=MP.on;MP.ws=null;MP.on=0;mpDrop();MP.st='';if(ev.code===4001)mpSay('Room bhara hua hai (4 log)');else mpSay(was?'Room se connection toot gaya':/claudeusercontent|claude\.ai/.test(location.host)?'Is test page pe room nahi chalta: asli game link pe kholo':'Room se judna nahi hua, internet check karo');mpUi();if(was&&TN.on)toast('Doston wala room chhoot gaya',true,2200)};
  ws.onerror=()=>{};trk('mp_join')}
function mpLeave(quiet){const w=MP.ws;MP.ws=null;MP.on=0;if(w)try{w.close(1000)}catch(e){}mpDrop();MP.st='';MP.code='';if(!quiet){mpSay('');mpUi()}}
function mpSend(o){if(MP.ws&&MP.ws.readyState===1)try{MP.ws.send(JSON.stringify(o))}catch(e){}}
function mpMsg(o){
  if(o.t==='hi'){MP.on=1;MP.id=o.id;MP.host=o.host;MP.st='room';for(const p of o.peers)mpPeer(p);mpSay('');mpUi();if(o.go)mpGo(o.go);return}
  if(o.t==='full'){mpSay('Room bhara hua hai (4 log)');return}
  if(o.t==='join'){mpPeer(o.p);toast(o.p.n+' room mein aa gaye 👋',false,1800);mpUi();return}
  if(o.t==='bye'){const p=MP.peers.get(o.i);if(p){mpKill(p);MP.peers.delete(o.i);toast(p.n+' chale gaye',false,1600)}const was=MP.host;MP.host=o.host||MP.host;if(was!==MP.host&&MP.host===MP.id&&TN.on)toast('Ab danav tumhare phone se chalenge',false,2000);mpUi();return}
  const p=MP.peers.get(o.i);
  if(o.t==='me'&&p){p.n=o.n||p.n;if(o.av)p.av=o.av;if(o.k&&o.k!==p.k){mpKill(p);p.k=o.k;p.f=null;mpLoad(p)}else if(p.f){p.f.rav=Object.assign({ver:(p.f.rav&&p.f.rav.ver||0)+1},p.av);mpTag(p)}mpUi();return}
  if(o.t==='go'){mpGo(o);return}
  if(o.t==='g'){if(o.i===MP.host){MP.gs=o;MP.gt=performance.now()}return}
  if(o.t==='hit'){mpHitIn(o);return}
  if(o.t==='s'&&p){const now=performance.now();p.buf.push({t:now,s:o});while(p.buf.length>8)p.buf.shift();p.seen=now}}
function mpPeer(p){if(MP.peers.has(p.id))return;const q={id:p.id,n:p.n,k:p.k,av:p.av||{},f:null,buf:[],seen:0};MP.peers.set(p.id,q);mpLoad(q)}
async function mpLoad(p){const k=p.k;try{const f=await tnMake(k);if(!MP.peers.has(p.id)||p.k!==k||p.f){scene.remove(f.root);if(f.tag)scene.remove(f.tag);return}f.root.visible=false;f.mp=p;f.rav=Object.assign({ver:1},p.av);p.f=f;mpTag(p)}catch(e){console.warn('mp rider',e)}}
function mpTag(p){const f=p.f;if(!f)return;f.n=p.n;if(!f.tag)return;const t=f.tag.material.map,c=t.image,x=c.getContext('2d');x.clearRect(0,0,c.width,c.height);nameTag(x,p.n,'#7be0ff');t.needsUpdate=true}
function mpKill(p){const f=p.f;if(!f)return;f.root.visible=false;scene.remove(f.root);if(f.tag){f.tag.visible=false;scene.remove(f.tag)}p.f=null}
function mpDrop(){for(const p of MP.peers.values())mpKill(p);MP.peers.clear()}
function mpHide(){for(const p of MP.peers.values())if(p.f){p.f.root.visible=false;if(p.f.tag)p.f.tag.visible=false}}
/* the host starts the fight for everyone: same place, same time of day, same mushkil */
function mpStart(){if(!MP.on||MP.id!==MP.host)return;const o={t:'go',pl:+$('place').value,tod:$('tod').value,df:TN.df,n:Date.now()};mpSend(o);mpGo(o,1)}
function mpGo(o,mine){if(MP.go&&MP.go.n===o.n)return;MP.go=o;$('mps').hidden=true;
  const run=()=>{try{if(MN.k!=='dev')mnSet('dev')}catch(e){}if(o.pl!=null&&$('place').querySelector('option[value="'+o.pl+'"]'))$('place').value=o.pl;if(o.df!=null)TN.df=o.df;
    const k=o.tod;const p=k&&k!==$('tod').value&&TODS[k]?($('tod').value=k,setTod(k).catch(()=>{})):Promise.resolve();p.then(()=>{if(TN.on)tnOff();begin('dev')})};
  if(G.mode==='play'||G.mode==='pause'){toast(mine?'Sab ke liye naya yuddh!':'Host ne yuddh shuru kiya!',false,1800);setTimeout(run,600)}else run();trk('mp_go')}
/* every frame in the fight: put each friend where his last messages say, a little in the past so it stays smooth */
function mpF(){const L=[];if(!MP.on)return L;const now=performance.now();for(const p of MP.peers.values())if(p.f&&p.buf.length&&now-p.seen<3000)L.push(p.f);else if(p.f){p.f.root.visible=false;if(p.f.tag)p.f.tag.visible=false}return L}
function mpDraw(dt){if(!MP.on)return;const now=performance.now(),rt=now-110;
  for(const p of MP.peers.values()){const f=p.f,B=p.buf;if(!f||!B.length)continue;let a=B[B.length-1],b=null;for(let i=B.length-1;i>0;i--)if(B[i-1].t<=rt){a=B[i-1];b=B[i];break}
    const s=(b||a).s,A=a.s.p;let x,y,z;if(b&&b.t>a.t){const w=clamp((rt-a.t)/(b.t-a.t),0,1),Q=b.s.p;x=lerp(A[0],Q[0],w);y=lerp(A[1],Q[1],w);z=lerp(A[2],Q[2],w)}else{const e=Math.min(.25,Math.max(0,(rt-a.t)/1000)),V=a.s.v;x=A[0]+V[0]*e;y=A[1]+V[1]*e;z=A[2]+V[2]*e}
    if(f.p.distanceToSquared(tA.set(x,y,z))>400)f.p.set(x,y,z);else f.p.set(damp(f.p.x,x,18,dt),damp(f.p.y,y,18,dt),damp(f.p.z,z,18,dt));f.pp.copy(f.p);f.v.set(s.v[0],s.v[1],s.v[2]);if(Math.hypot(s.v[0],s.v[2])<1.5)f.h=s.h;
    f.air=s.a;f.kn=s.k?.4:0;f.ds=s.d?.3:0;f.sl=s.s?.2:0;f.slm=s.s===2;f.ld=s.l?.2:0;f.at=s.at?{k:s.at[0],t:s.at[1],T:s.at[2]||1,m:s.at[3],pf:s.at[4],g:null}:null;
    s.hk.forEach((q,i)=>{const h=f.hk[i];if(q){if(!h.on){h.on=1;h.out=0;h.t=0}h.g=null;h.a.set(q[0],q[1],q[2]);h.s=q[3]}else if(h.on){h.on=0;h.out=1}})}}
function mpPack(){const f=TN.me,r=v=>Math.round(v*100)/100,a=f.at;
  return{t:'s',p:[r(f.p.x),r(f.p.y),r(f.p.z)],v:[r(f.v.x),r(f.v.y),r(f.v.z)],h:r(f.h),a:f.air?1:0,k:f.kn>0?1:0,d:f.ds>0?1:0,s:f.sl>0?(f.slm?2:1):0,l:f.ld>0?1:0,
    at:a?[a.k,r(a.t),r(a.T||1),a.m?1:0,a.pf?1:0]:0,hk:f.hk.map(h=>{if(!h.on||h.s<.15)return 0;const q=tnAnch(h);return h.on&&q?[r(q.x),r(q.y),r(q.z),r(Math.min(1,h.s))]:0}),hp:TN.hp|0}}
function mpTick(){if(!MP.on||!TN.on||!TN.me||G.mode!=='play')return;const now=performance.now();if(now-MP.tx<66)return;MP.tx=now;mpSend(mpPack())}
function mpUi(){const r=MP.st==='room'||MP.st==='conn';$('mp1').hidden=r;$('mp2').hidden=!r;$('mpcd').textContent=MP.code;
  const L=[{id:MP.id,n:AV.n||'Tum',k:RD,me:1},...MP.peers.values()].sort((a,b)=>a.id-b.id);
  $('mpl').innerHTML=MP.st==='room'?L.map(p=>`<li><b>${(p.n||'').replace(/[<>&]/g,'')}</b><span>${(RIDERS[p.k]||p.k)}${p.me?' · tum':''}${p.id===MP.host?' · host 👑':''}</span></li>`).join(''):'';
  const host=MP.on&&MP.id===MP.host;$('mpgo').hidden=!host;$('mpgo').disabled=!MP.peers.size;$('mpwait').hidden=!MP.on||host;
  $('mpgo').textContent=MP.peers.size?'Yuddh shuru karo ('+(MP.peers.size+1)+' log)':'Dost ka intezaar…';
  const b=$('mpb');if(b)b.querySelector('b').textContent=MP.on?'Room '+MP.code+' · '+(MP.peers.size+1)+' log':'Doston ke saath'}
function mpOpen(){$('mpn').value=AV.n||'';$('mps').hidden=false;mpUi();if(MP.want&&!MP.on){$('mpc').value=MP.want;if(AV.n){mpJoin(MP.want);MP.want=null}}}
setTimeout(()=>{
  const q=new URLSearchParams(location.search).get('room');if(q&&/^[A-Za-z0-9]{4,6}$/.test(q)){MP.want=q.toUpperCase();setTimeout(()=>{if(G.mode==='menu')mpOpen()},1200)}
  $('mpb').addEventListener('click',()=>{audioOn();sfx('menu');mpOpen()});
  {const S=$('mps'),fit=()=>{const v=window.visualViewport,h=v?v.height:innerHeight,kb=v&&innerHeight-v.height>120;S.style.setProperty('--vvh',h+'px');S.classList.toggle('kb',!!kb||S.contains(document.activeElement)&&document.activeElement.tagName==='INPUT'&&TCH())};
   if(window.visualViewport)visualViewport.addEventListener('resize',fit);for(const id of['mpn','mpc']){$(id).addEventListener('focus',()=>{fit();setTimeout(()=>{fit();$(id).scrollIntoView({block:'nearest'})},300)});$(id).addEventListener('blur',()=>setTimeout(fit,100))}
   $('mpn').addEventListener('keydown',e=>{if(e.key==='Enter')$('mpn').blur()})}
  $('mpnew').addEventListener('click',()=>{sfx('menu');mpJoin(mpCode())});
  $('mpjoin').addEventListener('click',()=>{sfx('menu');mpJoin($('mpc').value)});
  $('mpc').addEventListener('keydown',e=>{if(e.key==='Enter')mpJoin($('mpc').value)});
  $('mpgo').addEventListener('click',()=>{sfx('menu');mpStart()});
  $('mpx').addEventListener('click',()=>{sfx('menu');mpLeave()});
  $('mpcl').addEventListener('click',()=>{sfx('menu');$('mps').hidden=true});
  $('mpsh').addEventListener('click',async()=>{const u=MPLINK+'?room='+MP.code,t='Awadh Undercity mein mere saath lado! Room code: '+MP.code;try{if(navigator.share){await navigator.share({title:'Awadh Undercity',text:t,url:u});return}}catch(e){}try{await navigator.clipboard.writeText(t+' '+u);toast('Link copy ho gaya',false,1500)}catch(e){prompt('Ye link doston ko bhejo',u)}});
  $('rider').addEventListener('change',()=>{if(MP.on)mpSend({t:'me',n:AV.n,k:$('rider').value,av:mpAv()})});
  Object.assign(window.LR,{MP,mpJoin,mpStart,mpLeave,finish,mpT:{hit:i=>{const g=TN.L.filter(g=>!g.die)[i];if(g)tnHit(TN.me,g,'nape',false,10);return g&&g.uid}}})},0);
/* ---- Phase 2: one set of danav for everyone. The host's game runs them; the others are told where each one is and what it does, and send their blows to the host */
MP.gu=0;MP.gt=0;MP.gs=null;MP.gx=0;
const mpHost=()=>MP.on&&MP.id===MP.host&&MP.peers.size>0;
const mpCli=()=>MP.on&&MP.id!==MP.host&&!!MP.go;
const mpR1=v=>Math.round(v*10)/10,mpR2=v=>Math.round(v*100)/100;
function mpTid(t){if(!t)return 0;if(t===TN.me||TN.U.includes(t))return MP.id;return t.mp?t.mp.id:0}
function mpWho(id){if(id===MP.id)return TN.me;const p=MP.peers.get(id);return p&&p.f||null}
function mpGSend(){const L=[];for(const g of TN.L){if(g.off||g.qy||g.rsv)continue;if(!g.uid)g.uid=++MP.gu;const a=g.atk,r=g.roar;
    L.push([g.uid,mpR1(g.x),mpR1(g.y),mpR1(g.z),mpR2(g.h),mpR1(g.v),g.sc,Math.round(g.hp),Math.round(g.max),mpR2(g.stun),mpR2(g.blind),g.kn[0],g.kn[1],g.arm[0],g.arm[1],
      a?[a.k,a.s,mpR2(a.t),mpR2(a.T),a.hi||0,a.gp?[mpR1(a.gp.x),mpR1(a.gp.z)]:0,a.B?[mpR1(a.B.x),mpR1(a.B.z)]:0,mpTid(g.tgt)]:0,r?[mpR2(r.t),mpR2(r.T),r.en?1:0]:0,g.die?mpR2(g.die):0,g.dr?(g.kv?1:0):-1,g.killer||0,mpTid(g.tgt)])}
  mpSend({t:'g',L,w:TN.wave,won:TN.won?1:0})}
function mpGTick(){if(!mpHost()||!TN.on||G.mode!=='play')return;const now=performance.now();if(now-MP.gx<100)return;MP.gx=now;mpGSend()}
/* on a friend's phone: make TN.L match what the host sent */
function mpGApply(){const S=MP.gs;if(!S||!mpCli())return;MP.gs=null;const seen=new Set();
  for(const e of S.L){const[uid,x,y,z,h,v,sc,hp,max,stun,blind,k0,k1,a0,a1,A,R,die,kv,killer,tid]=e;seen.add(uid);let g=TN.L.find(o=>o.uid===uid&&!o.off);
    if(!g){let b=null,bd=90;for(const o of TN.L)if(!o.uid&&!o.off&&!o.die&&Math.abs(o.sc-sc)<.03){const d=Math.hypot(o.x-x,o.z-z);if(d<bd){bd=d;b=o}}
      if(b){g=b;g.rsv=0;g.qy=null}else{if(die)continue;g=tnGiant(sc,x,z);g.y=y}g.uid=uid;g.dri=null}
    g.ns={x,z,h,v};g.y=g.y||y;g.hp=hp;g.max=max;g.stun=stun;g.blind=blind;g.kn[0]=k0;g.kn[1]=k1;g.arm[0]=a0;g.arm[1]=a1;if(a0<=0)g.u.cut.value[4]=1;if(a1<=0)g.u.cut.value[6]=1;if(kv>=0)g.kv=kv;g.tgt=mpWho(tid)||TN.me;
    if(A){const[k,s,t,T_,hi,gp,B]=A;if(!g.atk||g.atk.k!==k||g.atk.s!==s||t<g.atk.t-.45)g.atk={k,s,t,T:T_,hit:new Set(),hi,gp:gp?{x:gp[0],z:gp[1]}:undefined,B:B?(rdAt(B[0],B[1])||{x:B[0],z:B[1]}):undefined};else if(Math.abs(g.atk.t-t)>.3)g.atk.t=t;g.atk.T=T_}else if(g.atk)g.atk=null;
    if(R){if(!g.roar)g.roar={t:R[0],T:R[1],n:0,en:R[2]}}else g.roar=null;
    if(die&&!g.die){g.atk=null;g.roar=null;tnKill(g,mpWho(killer)||{n:'Dost',p:g.mid.clone()});g.die=Math.max(g.die,die)}}
  for(const g of TN.L)if(!g.off&&!g.die&&((g.uid&&!seen.has(g.uid))||(!g.uid&&!g.qy&&!g.rsv))){g.off=1;g.m.visible=false}
  TN.L=TN.L.filter(g=>!g.off);if(S.w!=null)TN.wave=S.w;if(S.won&&!TN.won)mpWin()}
function mpGFollow(g,dt){const s=g.ns;if(!s)return;const age=Math.min(.4,(performance.now()-MP.gt)/1000),tx=s.x+Math.sin(s.h)*s.v*age,tz=s.z+Math.cos(s.h)*s.v*age,ex=tx-g.x,ez=tz-g.z;
  if(ex*ex+ez*ez>900){g.x=tx;g.z=tz}else{const k=1-Math.exp(-4*dt);g.x+=ex*k;g.z+=ez*k}g.h+=wrap(s.h-g.h)*(1-Math.exp(-8*dt));g.v=s.v;
  if(g.roar){tnRoarStep(g,dt);if(g.roar&&g.roar.t>g.roar.T+.3)g.roar=null}
  if(g.atk){const a=g.atk;a.t+=dt;const w=a.t/a.T;tnStrike(g,a,w);if(w>=1)g.atk=null}}
function mpWin(){const me=TN.me;TN.won=1;setTimeout(akWin,1500);TN.nx=0;tnPetals(tA.set(me.p.x,me.p.y+5,me.p.z),coarse?60:140,20);tnSnd('ghanta');toast('Lucknow bach gaya! Wah Ustaad!',false,3000);setTimeout(()=>{if(G.kind==='dev'&&TN.on&&G.mode==='play')finish()},8200)}
/* a friend's blow, on the host's danav */
function mpHitIn(o){if(!mpHost())return;const g=TN.L.find(q=>q.uid===o.u&&!q.off),p=MP.peers.get(o.i);if(!g||g.die||!p||!p.f)return;const k=['nape','eye','kneeL','kneeR','handL','handR'].includes(o.k)?o.k:'nape';tnHurt(g,k,clamp(+o.d||0,0,200),p.f)}
