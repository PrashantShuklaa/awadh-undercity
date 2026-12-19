# AKKI's offer: in Race mode AKKI calls and offers three races at random places.
# Level 3 pays Rs 50,000, Level 2 Rs 1,00,000, Level 1 is against AKKI himself for his superbike "Aandhi 1000".
import shutil
J='/home/claude/game/game.js'; H='/home/claude/game/head.html'
s=open(J).read(); h=open(H).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70])
    s=s.replace(a,b)
D='/home/claude/game/data/'
shutil.copy(D+'eng_bijli.json',D+'eng_sb.json'); shutil.copy(D+'rider_hero_bijli.json',D+'rider_hero_sb.json')

# the bike and its per-bike tables
r("  bijli:{name:'Bijli 400',","  sb:{name:'Aandhi 1000 (AKKI wali)',top:1.5,acc:1.55,hd:1.15,tn:1.12,r:.31,rr:.315,head:.42,f:.76,b:-.70,hub:1,file:'akbike',m:['sb_body','sb_rider','sb_fork','sb_wf','sb_wr']},\n  bijli:{name:'Bijli 400',")
r("toofan:[.785,.65,.06,.885,-.845,.045]","toofan:[.785,.65,.06,.885,-.845,.045],sb:[.80,.99,.075,.955,-1.0,.045]")
r("const EXH={raja","const EXH={sb:[[.223,.513,-.88,.06],[-.223,.513,-.88,.06]],raja")
r("const INDP={raja","const INDP={sb:[.145,.8,-.925,.2,.84,.44,0,0],raja")
r("ERV={raja","ERV={sb:[1500,12000],raja")
r("bike.box.position.set(0,...({raja:[.79,-.6]","bike.box.position.set(0,...({sb:[.96,-.72],raja:[.79,-.6]")
r("let BK=BIKES[store.get('lr-bike')]?store.get('lr-bike'):'raja'","let BK=BIKES[store.get('lr-bike')]&&(store.get('lr-bike')!=='sb'||store.get('lr-sb'))?store.get('lr-bike'):'raja'")
r("$('bike').innerHTML=Object.entries(BIKES).map(","$('bike').innerHTML=Object.entries(BIKES).filter(([k])=>k!=='sb'||store.get('lr-sb')).map(")

r("async function needFight(){if(!FGT)FGT=await getJ('data/fight.json')}","async function needFight(){if(!FGT){const f=await getJ('data/fight.json');for(const t of['J','R'])for(const k in f[t])if(f[t][k].bijli&&!f[t][k].sb)f[t][k].sb=f[t][k].bijli;FGT=f}}")
r("for(const g in d)o[g]=unpack(d[g]);return o}","for(const g in d)o[g]=unpack(d[g]);if(o.r_bijli&&!o.r_sb)o.r_sb=o.r_bijli;return o}")
# AKKI rides in the Level 1 race, a little quicker than the rest
r("RC.U=PALS.slice(0,n)","RC.U=(RC.ak&&RC.ak.lv===1?[PALS[0],PALS[1],AKP]:PALS).slice(0,n)")
r("[0,.03,.012][u.k]","([0,.03,.012][u.k]+(u.p.ak?.045:0))")
r("for(const p of PALS)if(p.g){p.g.visible=false;","for(const p of[...PALS,AKP])if(p.g){p.g.visible=false;")
r("for(const p of PALS)if(p.g&&!RC.U.some(u=>u.p===p))","for(const p of[...PALS,AKP])if(p.g&&!RC.U.some(u=>u.p===p))")
r("function raceEnd(){","function raceEnd(){raceEnd_();akEnd()}\nfunction raceEnd_(){")
r("function raceAgain(){$('over').hidden=true;raceAsk(RC.i)}","function raceAgain(){$('over').hidden=true;if(AKL.lv){RC.ak={lv:AKL.lv,i:AKL.i,b:RC.bet};RC.bet=0;raceAsk(AKL.i);raceGo();akLabel();return}raceAsk(RC.i)}")
r("function raceNext(){$('over').hidden=true;","function raceNext(){AKL.lv=0;$('over').hidden=true;")

# the call comes a few seconds into Race mode
r("function raceStep(dt){if(G.kind!=='race'||RC.st==='off')return;","function raceStep(dt){if(G.kind!=='race'||RC.st==='off')return;akTick(dt);")
r("else if(kind==='race')raceSeek();","else if(kind==='race'){raceSeek();AKO.t=3.5;AKO.n=0}")

r("function palDown(u,side,","""const AKL={lv:0,i:-1},AKP={n:'AKKI',b:'sb',r:'jacket',c:'#ffc21a',ak:1},AKO={t:-1,n:0,on:0,R:{}},AKW={3:50000,2:100000,1:0},rup=n=>'₹'+n.toLocaleString('en-IN');
function akTick(dt){if(AKO.t<0||RC.st!=='seek'||G.mode!=='play'||AKO.on||TN.on)return;AKO.t-=dt;if(AKO.t<0)akCall()}
function akCall(){AKO.on=1;AKO.n++;const c=$('call'),sb=$('csub');c.className='call ring';c.hidden=false;$('cname').textContent='AKKI';$('cst').textContent='Incoming call';if(AC&&!mute)ringTone(AC.currentTime+.05,2);
  setTimeout(()=>{if(G.kind!=='race'){c.hidden=true;AKO.on=0;return}c.className='call talk';$('cst').textContent='0:01';sb.innerHTML='<em>AKKI:</em> Bhai, ek offer hai! Race jeeto, inaam lo.';sb.hidden=false;
    setTimeout(()=>{c.hidden=true;sb.hidden=true;if(G.kind==='race'&&RC.st==='seek'&&G.mode==='play')akOpen();else AKO.on=0},2600)},2000)}
function akPick(lv){const L=RACES.map((q,i)=>i).filter(i=>RACES[i].lv===lv&&raceAt(i));return L.length?pick(L):RACES.findIndex(q=>q.lv===lv)}
function akOpen(){AKO.R={3:akPick(0),2:akPick(1),1:akPick(2)};const own=!!store.get('lr-sb');G.mode='pause';for(const k in keys)keys[k]=false;touch.gas=touch.brk=touch.drift=false;touch.dx=0;
  const card=lv=>{const q=RACES[AKO.R[lv]],prize=lv===1?(own?rup(200000):'AKKI ki bike: Aandhi 1000'):rup(AKW[lv]);return `<button class="akc l${lv}" data-lv="${lv}"><small>Level ${lv} · ${['','Sabse mushkil','Mushkil','Aasaan'][lv]}${lv===1?' · AKKI khud race karega':''}</small><b>${q.n} → ${q.to}</b><em>${lv===1&&!own?'<i class="akbk" aria-hidden="true"></i>':''}${prize}</em></button>`};
  $('akol').innerHTML=[3,2,1].map(card).join('');$('akof').hidden=false;sfx('powerup',.6);setTimeout(()=>$('akol').firstElementChild?.focus(),50)}
function akClose(){$('akof').hidden=true;AKO.on=0;if(G.mode==='pause')G.mode='play';window.focus()}
function akGo(lv){const i=AKO.R[lv];$('akof').hidden=true;if(i<0||!raceAt(i)){akClose();toast('Ye race abhi nahi lag sakti',true);return}const p=raceAt(i);RC.ak={lv,i,b:RC.bet};palMake(AKP).catch(()=>{});
  const k=$('cblk');k.classList.remove('out');k.classList.add('on');toast('AKKI ki race: '+RACES[i].n+' chal rahe hain…',false,2200);P.x=p[0];P.z=p[1];P.v=P.vx=P.vz=0;G.mode='pause';
  pend=()=>{RC.bet=0;raceAsk(i);raceGo();akLabel();k.classList.add('out');k.classList.remove('on');AKO.on=0;toast(lv===1?'AKKI: Mujhe hara ke dikha, bike teri!':'AKKI: Jeeto to '+rup(AKW[lv])+' tumhare!',false,2600)};settle()}
function akLabel(){const a=RC.ak,W=RC.W;if(!a||!W)return;setJob({type:'race',p:[W.x[W.n-1],W.z[W.n-1]],name:'AKKI race · '+(a.lv===1&&!store.get('lr-sb')?'Aandhi 1000':rup(a.lv===1?200000:AKW[a.lv]))+' · Pehla number chahiye'});mark.visible=false}
function akEnd(){const a=RC.ak;if(!a){AKL.lv=0;return}RC.ak=null;RC.bet=a.b;const won=RC.pos===1;AKL.lv=a.lv;AKL.i=a.i;setTimeout(()=>{$('again').textContent='AKKI se phir race'},0);
  if(won){let t;if(a.lv===1&&!store.get('lr-sb')){store.set('lr-sb',1);akBikes();t='Aandhi 1000 tumhari!';toast('AKKI: Gazab bhai! Aandhi 1000 ab tumhari. Chabi lo!',false,3600);sfx('powerup');AKL.lv=0;needBike('sb').then(()=>rdOn?.hero?heroBike(rdOn,'sb'):0).then(()=>{setBike('sb');$('bike').value='sb'}).catch(()=>{})}else{const w=a.lv===1?200000:AKW[a.lv];purse(purse()+w);t='+'+rup(w);toast('AKKI: Gazab bhai! '+rup(w)+' tumhare.',false,3000)}$('oh').textContent='AKKI ki race jeet gaye!';$('big').textContent=t}
  else{$('oh').textContent='AKKI ki race haar gaye (number '+RC.pos+')';$('big').textContent='Pehla number chahiye';toast(a.lv===1?'AKKI: Haha! Bike itni aasaani se nahi milegi.':'AKKI: Koi na bhai, phir try karna.',false,2800)}AKO.t=25}
function akBikes(){const v=$('bike').value;$('bike').innerHTML=Object.entries(BIKES).filter(([k])=>k!=='sb'||store.get('lr-sb')).map(([k,b])=>`<option value="${k}">${b.name}</option>`).join('');$('bike').value=BIKES[v]?v:BK}
$('akol').addEventListener('click',e=>{const b=e.target.closest('.akc');if(b){sfx('menu');akGo(+b.dataset.lv)}});on('akno',()=>{akClose();toast('AKKI: Theek hai, jab mann ho bata dena!',false,2000);AKO.t=60});
addEventListener('keydown',e=>{if(e.code==='Escape'&&!$('akof').hidden){e.stopImmediatePropagation();akClose();AKO.t=60}},true);
/* AKKI's bike stands by his stall until you win it */
function kmBike(G0){needBike('sb').then(()=>{if(store.get('lr-sb')||G0.sb)return;const B=BIKES.sb,g=new T.Group(),m=k=>{const o=new T.Mesh(MD[k],MAT);o.castShadow=o.receiveShadow=true;return o},w=(k,z,y)=>{const o=m(k);o.position.set(0,y,z);return o};g.add(m('sb_body'),m('sb_fork'),w('sb_wf',B.f,B.r),w('sb_wr',B.b,B.rr));g.position.set(2.75,0,1.5);g.rotation.set(0,1.75,.1,'YXZ');G0.add(g);G0.sb=g}).catch(()=>{})}
function palDown(u,side,""")
r("const sg=new T.Mesh(new T.PlaneGeometry(2.6,.5),new T.MeshBasicMaterial({map:kmSign()}));","kmBike(G0);const sg=new T.Mesh(new T.PlaneGeometry(2.6,.5),new T.MeshBasicMaterial({map:kmSign()}));")
r("const LR=window.LR={get pend(){return pend},","const LR=window.LR={get pend(){return pend},get AKO_(){return AKO},akOpen,akGo,akCall,get KMG_(){return KM.g},")
open(J,'w').write(s)

# the offer sheet
assert h.count('<div id="nblur"')==1
h=h.replace('<div id="nblur"','''<div id="akof" class="akof" role="dialog" aria-modal="true" aria-labelledby="akoh" hidden><div class="akin"><div class="akhd"><i class="cav" aria-hidden="true"></i><div><b id="akoh">AKKI ka offer</b><span>Teen race, teen inaam. Ek chuno, entry free.</span></div></div><div id="akol"></div><button id="akno" class="akno">Baad mein</button></div></div><div id="nblur"''',1)
css='''<style>
.akof{position:fixed;inset:0;z-index:9;display:grid;place-items:center;background:rgba(6,8,12,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);font-family:Outfit,system-ui,sans-serif;color:#fff;padding:12px}
.akof[hidden]{display:none}
.akin{width:min(560px,94vw);max-height:92vh;overflow:auto;border-radius:22px;padding:16px;background:linear-gradient(180deg,rgba(255,255,255,.14),rgba(255,255,255,.05));border:1px solid rgba(255,255,255,.2);box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 20px 50px rgba(0,0,0,.5);animation:cin .3s ease-out}
.akhd{display:flex;align-items:center;gap:12px;margin-bottom:12px}.akhd .cav{width:50px;height:50px}.akhd b{display:block;font:700 20px Cinzel,serif;letter-spacing:.06em;color:#ffd257}.akhd span{font-size:13.5px;opacity:.8}
#akol{display:grid;gap:9px}
.akc{display:grid;gap:3px;text-align:left;padding:12px 14px;border-radius:16px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.07);color:#fff;font:inherit;cursor:pointer;min-height:44px}
.akc:hover,.akc:focus-visible{background:rgba(255,255,255,.14);outline:2px solid #ffd257;outline-offset:1px}
.akc small{font-size:12px;opacity:.75;letter-spacing:.03em}.akc b{font-size:16.5px;font-weight:700}.akc em{font-style:normal;font-weight:800;font-size:18px;color:#ffd257;display:flex;align-items:center;gap:8px}
.akc.l1{border-color:rgba(255,194,26,.6);background:linear-gradient(135deg,rgba(176,16,27,.45),rgba(255,194,26,.12))}.akc.l1 em{color:#fff}
.akbk{width:46px;height:24px;flex:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 46 24'%3E%3Ccircle cx='9' cy='17' r='6' fill='none' stroke='%23c9a13a' stroke-width='2.4'/%3E%3Ccircle cx='37' cy='17' r='6' fill='none' stroke='%23c9a13a' stroke-width='2.4'/%3E%3Cpath d='M9 17l8-9h10l4 3h7l3 6-6 0-4-4H20z' fill='%23b0101b'/%3E%3Cpath d='M20 8l6-3 8 3-3 3h-8z' fill='%23121216'/%3E%3C/svg%3E") center/contain no-repeat}
@media(min-width:640px){.akin{width:min(780px,96vw)}#akol{grid-template-columns:repeat(3,1fr)}.akc{align-content:start}}
@media(max-height:420px){.akin{padding:12px}.akhd{margin-bottom:8px}.akhd .cav{width:40px;height:40px}.akc{padding:10px 12px}}
.akno{margin-top:10px;width:100%;min-height:42px;border-radius:14px;background:transparent;border:1px solid rgba(255,255,255,.25);color:#fff;font:600 14px Outfit,system-ui,sans-serif;box-shadow:none}
</style>
'''
e=h.rindex('</style>')+8; h=h[:e]+'\n'+css+h[e:]
open(H,'w').write(h)
