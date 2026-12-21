/* ---- Sikke: knock danav down, earn coins, open new clothes in Apna Rider. First few of each kind are free */
const CN={get n(){return store.get('lr-coin')||0},set n(v){store.set('lr-coin',Math.max(0,Math.round(v)))}};
const CNF={tp:3,pt:3,ht:3,gl:2,gm:2},CNB={tp:40,pt:40,ht:60,gl:80,gm:50},CNS={tp:20,pt:20,ht:20,gl:25,gm:15};
function cnPrice(k,i){return i<CNF[k]?0:Math.round((CNB[k]+(i-CNF[k])*CNS[k])/10)*10}
function cnOwnAll(){let o=store.get('lr-own');if(!o){o={tp:[],pt:[],ht:[],gl:[],gm:[]};for(const k in o)if(AV[k]>=0)o[k].push(AV[k]);store.set('lr-own',o)}return o}
function avOwn(k,i){return i<0||cnPrice(k,i)===0||(cnOwnAll()[k]||[]).includes(i)}
function cnAdd(v){if(!v)return;CN.n=CN.n+v;TN.cn=(TN.cn||0)+v;cnHud()}
function cnHud(){const e=$('dcn');if(e)e.textContent='🪙 '+CN.n;const a=$('avcoin');if(a)a.textContent=CN.n}
function avLockTag(k,i){return avOwn(k,i)?'':`<span class="avlk">🔒${cnPrice(k,i)}</span>`}
/* a tap on a locked one: say what it costs, and buy it if there is enough */
function avBuy(k,i,b,list){const p=cnPrice(k,i),n=CN.n,nm=(list[i]||{}).n||'',bar=$('avbuy');bar.hidden=false;
  if(n>=p){bar.innerHTML=`<span><b>${nm}</b> · 🪙 ${p}</span><button id="avbk" type="button">Kharido</button>`;$('avbk').onclick=()=>{if(CN.n<p)return;CN.n=CN.n-p;const o=cnOwnAll();(o[k]=o[k]||[]).push(i);store.set('lr-own',o);sfx('powerup',.7);trk('cn_buy');bar.hidden=true;cnHud();b.classList.remove('lk');const t=b.querySelector('.avlk');if(t)t.remove();b.click()}}
  else bar.innerHTML=`<span><b>${nm}</b> · 🪙 ${p}</span><em>Aur ${p-n} sikke chahiye. Raat-e-Qayamat mein daanav giraao!</em>`;
  sfx('menu',.5)}
setTimeout(()=>{cnOwnAll();cnHud()},0);
