H='/home/claude/game/head.html'; J='/home/claude/game/game.js'
h=open(H).read(); s=open(J).read()
h=h.replace('<div id="nblur"','''<div id="call" class="call" role="status" aria-live="polite" hidden><div class="cav" aria-hidden="true"></div><div class="cinfo"><b id="cname">AKKI</b><span id="cst">Calling…</span></div><i class="cwave" aria-hidden="true"><u></u><u></u><u></u><u></u></i></div><p id="csub" class="csub" hidden></p><div id="cflash" class="cflash" aria-hidden="true"></div><div id="cblk" class="cblk" aria-hidden="true"></div><button id="cskip" class="cskip" hidden>Skip</button><div id="nblur"''',1)
css='''<style>
.call{position:fixed;left:50%;top:max(14px,env(safe-area-inset-top));transform:translateX(-50%);z-index:8;display:flex;align-items:center;gap:12px;padding:9px 16px 9px 10px;border-radius:40px;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.05));border:1px solid rgba(255,255,255,.22);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 10px 30px rgba(0,0,0,.35);color:#fff;font-family:Outfit,system-ui,sans-serif;animation:cin .35s ease-out}
.call[hidden]{display:none}@keyframes cin{from{opacity:0;transform:translate(-50%,-12px)}}
.cav{width:42px;height:42px;border-radius:50%;flex:none;background:#2a1b10 url('data/akki_shop.webp') 72.6% 15%/1050% no-repeat;border:2px solid #ffc21a;box-shadow:0 0 0 3px rgba(255,194,26,.25)}
.call.ring .cav{animation:cr 1s ease-out infinite}@keyframes cr{0%{box-shadow:0 0 0 0 rgba(255,194,26,.7)}100%{box-shadow:0 0 0 14px rgba(255,194,26,0)}}.call.ring{animation:cin .35s ease-out,cs .5s ease-in-out .35s infinite alternate}@keyframes cs{from{transform:translateX(-50%) rotate(-1deg)}to{transform:translateX(-50%) rotate(1deg)}}.call.tip{transform:translateX(-50%) scale(.9)}
.cinfo b{display:block;font-weight:700;font-size:16px;letter-spacing:.08em}.cinfo span{display:block;font-size:12.5px;opacity:.8}
.cwave{display:flex;gap:3px;align-items:center;height:20px;margin-left:4px}.cwave u{width:3px;height:6px;border-radius:2px;background:#62d2ff;text-decoration:none;opacity:.4}.call.talk .cwave u{opacity:1;animation:cw .5s ease-in-out infinite alternate}.cwave u:nth-child(2){animation-delay:.12s!important}.cwave u:nth-child(3){animation-delay:.24s!important}.cwave u:nth-child(4){animation-delay:.36s!important}@keyframes cw{to{height:18px}}
.csub{position:fixed;left:50%;bottom:max(18%,120px);transform:translateX(-50%);z-index:8;margin:0;max-width:min(86vw,560px);text-align:center;font:600 clamp(16px,2.4vw,22px)/1.3 Outfit,system-ui,sans-serif;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.9),0 0 2px #000;padding:6px 14px;border-radius:12px;background:rgba(0,0,0,.35)}
.csub[hidden]{display:none}.dcin .csub{bottom:26vh}.csub em{font-style:normal;color:#ffc21a;font-weight:700;margin-right:6px}
.cflash{position:fixed;inset:0;z-index:7;pointer-events:none;opacity:0;background:radial-gradient(circle at 50% 55%,rgba(255,246,210,.95),rgba(255,194,26,.55) 35%,rgba(255,194,26,0) 70%)}
.cflash.on{animation:cf .9s ease-out}@keyframes cf{0%{opacity:0}10%{opacity:.5}100%{opacity:0}}
.cblk{position:fixed;inset:0;z-index:7;background:#000;opacity:0;pointer-events:none;transition:opacity .1s}.cblk.on{opacity:1}.cblk.out{transition:opacity .35s}
.cskip{position:fixed;right:max(14px,env(safe-area-inset-right));bottom:max(14px,env(safe-area-inset-bottom));z-index:9;min-height:40px;padding:6px 16px;border-radius:20px;background:rgba(0,0,0,.4);border:1px solid rgba(255,255,255,.3);color:#fff;font:600 14px Outfit,system-ui,sans-serif;box-shadow:none}.cskip[hidden]{display:none}
.dcall #dh,.dcall #hud #life,.dcall #map,.dcall #sys{opacity:0;pointer-events:none}
@media(prefers-reduced-motion:reduce){.call,.call.ring .cav,.call.talk .cwave u,.cflash.on{animation:none}}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
js=r"""
/* ---- the call: first giant lands, you cannot move, AKKI flips the switch ---- */
const CALL=[[0,'ring'],[2.0,'ans'],[4.0,'hero'],[6.9,'wait'],[8.22,'akki'],[8.45,'switch'],[10.0,'wake'],[10.7,'txt'],[12.4,'end']];let CHB=null,CHP=null;
function callLoad(){if(CHP||!AC)return CHP;CHP=fetch('data/call_hero.mp3').then(r=>r.arrayBuffer()).then(b=>AC.decodeAudioData(b)).then(b=>CHB=b).catch(()=>{CHP=null});return CHP}
function callVoice(){if(mute||!AC||!CHB)return false;try{const s=AC.createBufferSource(),g=AC.createGain();s.buffer=CHB;g.gain.value=1.1;s.connect(g).connect(AC.destination);s.start();CALLSRC=s;return true}catch(e){return false}}let CALLSRC=null;
function csay(t,p,r){try{if(mute||!window.speechSynthesis)return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t),V=speechSynthesis.getVoices();u.voice=V.find(v=>/en[-_]IN/i.test(v.lang))||V.find(v=>/^en/i.test(v.lang))||null;u.lang='en-IN';u.pitch=p;u.rate=r;u.volume=1;speechSynthesis.speak(u)}catch(e){}}
function callStart(){if(!TN.on||!TN.me||TN.call>0)return;callLoad();TN.call=1;TN.cT=0;TN.cs=-1;TN.ca=null;document.body.classList.add('dcall');const c=$('call');c.className='call ring';c.hidden=false;$('cname').textContent='AKKI';$('cst').textContent='Incoming call';$('cskip').hidden=false}
function ringTone(t0,n){for(let r=0;r<n;r++){const b=t0+r*1.0;[[1318.5,0],[987.8,.11],[1318.5,.22],[1568,.33],[1174.7,.5],[1318.5,.61]].forEach(([f,d])=>{tone(f,b+d,.16,'sine',.05);tone(f*2,b+d,.07,'sine',.012)})}}
function callAt(i){const k=CALL[i][1],c=$('call'),sb=$('csub');
  if(k==='ring'){ringTone(0,2)}
  else if(k==='ans'){c.className='call talk';$('cst').textContent='00:00';TN.ca=TN.cT;sb.innerHTML='<em>AKKI:</em>Kahan ho be?';sb.hidden=false;tone(1760,0,.05,'sine',.03)}
  else if(k==='hero'){sb.innerHTML='<em>King:</em>Damn it\u2026 I can\u2019t move my body!';sb.hidden=false;if(!callVoice())csay("Damn it! I can't move my body!",.85,.95)}
  else if(k==='wait'){sb.hidden=true}
  else if(k==='akki'){sb.innerHTML='<em>AKKI:</em>Switch!';sb.hidden=false;if(!CALLSRC)csay('Switch!',.7,1.0)}
  else if(k==='switch'){blackOut();sb.hidden=true}else if(k==='wake'){wakeUp()}else if(k==='txt'){sb.innerHTML='<em>SWITCH ON</em>Fly. Hook. Fight.';sb.hidden=false;$('call').className='call';$('cst').textContent='Call ended'}
  else callEnd()}
function callStep(dt){TN.cT+=dt;pwrStep(dt);if(TN.ca!=null&&TN.cs>=1&&TN.cs<7){const e=Math.floor(TN.cT-TN.ca);$('cst').textContent='00:'+String(e).padStart(2,'0')}while(TN.cs+1<CALL.length&&TN.cT>=CALL[TN.cs+1][0]){TN.cs++;callAt(TN.cs)}}
function callSkip(){if(!(TN.call>0))return;if(TN.cT<CALL[5][0]){try{speechSynthesis.cancel();if(CALLSRC)CALLSRC.stop()}catch(e){}CALLSRC=null;TN.cT=CALL[5][0];TN.cs=4;callAt(5)}else{TN.cT=Math.max(TN.cT,CALL[8][0]-.3)}}
function callEnd(){TN.call=0;try{if(CALLSRC)CALLSRC.stop()}catch(e){}CALLSRC=null;document.body.classList.remove('dcall');$('call').hidden=true;$('cskip').hidden=true;setTimeout(()=>{if(!TN.call)$('csub').hidden=true},1200)}
function callCam(dt){const f=TN.me,p=f.p,a=TN.cy-.28,hd=p.y+.72;cam.position.set(p.x+Math.sin(a)*1.6,hd+.18,p.z+Math.cos(a)*1.6);cam.lookAt(p.x,hd-.12,p.z);cam.fov=damp(cam.fov,40,4,dt);cam.updateProjectionMatrix()}
on('cskip',callSkip);
/* SWITCH: the screen goes black, his heart beats twice, his eyes open, he jerks upright and swings the sword */
function blackOut(){const b=$('cblk');b.classList.remove('out');b.classList.add('on');for(const t0 of[.15,.95]){tone(58,t0,.14,'sine',.32,40);tone(50,t0+.2,.16,'sine',.26,36)}TN.gas=1}
function wakeUp(){const b=$('cblk');b.classList.add('out');b.classList.remove('on');TN.wk=TN.cT;G.shake=Math.max(G.shake,.6);setTimeout(()=>{if(TN.on&&TN.me){tnSnd('slash');tnRing(TN.me.p,2.5,.4,0xdfe9ff,1)}},380);tone(140,0,.25,'sawtooth',.04,420)}
const PWU={m:null,t:-1};
function powerUp(){const f=$('cflash');f.classList.remove('on');void f.offsetWidth;f.classList.add('on');G.shake=Math.max(G.shake,.9);shot('n_start',1,1.05,null,0,.2);tone(110,0,.9,'sawtooth',.06,880);tone(660,.05,.6,'sine',.05,1320);TN.gas=1;TN.josh=Math.min(1,(TN.josh||0)+.5);
  if(!TN.me)return;const p=TN.me.p;for(let j=0;j<4;j++)setTimeout(()=>TN.on&&TN.me&&tnRing(TN.me.p,1.5+j*2.6,.55,j%2?0x62d2ff:0xffc21a,1),j*110);
  for(let i=0;i<46;i++){const a=Math.random()*6.283,r=1+Math.random()*3;tnSpark(p.x+Math.cos(a)*.4,p.y-.6+Math.random()*1.6,p.z+Math.sin(a)*.4,Math.cos(a)*r,3+Math.random()*7,Math.sin(a)*r,1,.8+Math.random()*.2,.25,.7+Math.random()*.5,1)}
  if(!PWU.m){const mt=new T.MeshBasicMaterial({color:0xffd257,transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide});PWU.m=new T.Mesh(new T.CylinderGeometry(.42,.68,14,24,1,true),mt);PWU.m.renderOrder=5;scene.add(PWU.m)}PWU.m.visible=true;PWU.t=0}
function pwrStep(dt){if(PWU.t<0||!PWU.m||!TN.me)return;PWU.t+=dt;const u=PWU.t/1.4,p=TN.me.p;PWU.m.position.set(p.x,p.y-1+7*Math.min(1,u*1.6),p.z);PWU.m.scale.set(1+u*.3,Math.min(1,u*3),1+u*.3);PWU.m.material.opacity=.5*Math.sin(Math.min(1,u)*Math.PI);if(u>=1){PWU.t=-1;PWU.m.visible=false}}
const TIP={t:0,cd:0,on:0,done:{},w:0};
function akTip(k,txt,rep){if(!TN.on||TN.call>0||!TN.cld||TIP.on||TIP.cd>0||(!rep&&TIP.done[k]))return false;TIP.done[k]=1;TIP.on=1;TIP.t=0;TIP.cd=11;TIP.txt=txt;TIP.k=k;const c=$('call');c.className='call ring tip';$('cst').textContent='Incoming call';c.hidden=false;$('csub').hidden=true;TIP.sh=0;ringTone(0,k==='win'?2:1);return true}
function tipStep(dt){TIP.cd=Math.max(0,TIP.cd-dt);if(TIP.on){TIP.t+=dt;const c=$('call'),sb=$('csub'),R=TIP.k==='win'?2:.9;
    if(TIP.t>=R&&!TIP.sh){TIP.sh=1;c.className='call talk tip';$('cst').textContent='00:01';sb.innerHTML='<em>AKKI:</em>'+TIP.txt;sb.hidden=false;tone(1760,0,.05,'sine',.03)}
    if(TIP.t>=R+(TIP.k==='win'?5.5:4.5)){TIP.on=0;TIP.sh=0;c.hidden=true;sb.hidden=true}return}
  if(!TN.on||!TN.me||TN.call>0||!TN.cld||TN.won)return;const me=TN.me;
  if(TN.wave>=1&&TN.wave<WAVES.length&&!TN.L.some(g=>!g.die&&!g.off)&&akTip('r'+(TN.wave+1),'Be ready for Round '+(TN.wave+1)+'!'))return;
  for(const g of TN.L){if(g.die||g.off||g.tipd)continue;const a=Math.abs(wrap(Math.atan2(g.x-me.p.x,g.z-me.p.z)-TN.cy)),d=Math.hypot(g.x-me.p.x,g.z-me.p.z);if(d<240&&a>2.0){g.tipd=1;if(akTip('back'+TN.t.toFixed(0),'Abe! Ek aur Danav hai\u2026 peeche dekh!',1))return}}
  if(TN.hp<35&&akTip('hp','Bhai sambhal! Thoda door ho ja, saans le.'))return;
  if(TN.gas<.05&&akTip('gas','Gas khatam! Zameen pe daud, gas bhar jaayegi.'))return}
function akWin(){if(!TN.on)return;TIP.on=0;TIP.cd=0;TN.call=0;AK.gift=1;AKS();akTip('win','Gazab bhai! Meri dukaan pe pahuncho\u2026 ek surprise hai.',1)}
"""
i=s.index("on('psnd',()=>$('bsound').click());"); s=s[:i]+js+s[i:]
# leaving the fight ends the call too
a="function tnOff(){"; assert s.count(a)==1; s=s.replace(a,"function tnOff(){if(TN.call>0)callEnd();")
open(H,'w').write(h); open(J,'w').write(s)
