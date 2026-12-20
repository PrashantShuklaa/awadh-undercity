// Awadh Undercity: simple, privacy-friendly counters (no names, no IPs stored)
const OK_ORIG=/^https:\/\/(sssricky97\.github\.io|[a-z0-9-]+\.claudeusercontent\.com|claude\.ai)$/;
const day=()=>new Date(Date.now()+5.5*3600e3).toISOString().slice(0,10); // IST day
const cors=o=>({'Access-Control-Allow-Origin':o&&OK_ORIG.test(o)?o:'https://sssricky97.github.io','Access-Control-Allow-Methods':'GET,POST,OPTIONS','Access-Control-Allow-Headers':'Content-Type','Vary':'Origin'});
const J=(d,h,s=200)=>new Response(JSON.stringify(d),{status:s,headers:{...h,'Content-Type':'application/json','Cache-Control':'no-store'}});
const id=v=>typeof v==='string'&&/^[a-z0-9]{8,40}$/.test(v)?v:null;
const evn=v=>typeof v==='string'&&/^[a-z0-9_]{1,24}$/.test(v)?v:null;
async function bump(db,d,name,n=1){await db.prepare('INSERT INTO ev(day,name,n) VALUES(?1,?2,?3) ON CONFLICT(day,name) DO UPDATE SET n=n+?3').bind(d,name,n).run()}
async function likes(db){const r=await db.prepare('SELECT COUNT(*) c FROM likes').first();return r?r.c:0}
export default{async fetch(req,env){
 const u=new URL(req.url),h=cors(req.headers.get('Origin')),db=env.DB;
 if(req.method==='OPTIONS')return new Response(null,{headers:h});
 try{
 if(u.pathname==='/e'&&req.method==='POST'){
  const b=await req.json().catch(()=>({}));const uid=id(b.u),ev=evn(b.e);if(!uid||!ev)return J({ok:0},h,400);
  const d=day();
  if(ev==='open'){const r=await db.prepare('INSERT OR IGNORE INTO vis(day,sid) VALUES(?1,?2)').bind(d,uid).run();
   if(r.meta.changes){await bump(db,d,'players');const cc=(req.cf&&req.cf.country||'XX').replace(/[^A-Z]/g,'').slice(0,2)||'XX';await bump(db,d,'cc_'+cc.toLowerCase())}
   const dev=/Mobi|Android|iPhone/i.test(req.headers.get('User-Agent')||'')?'d_phone':'d_pc';if(r.meta.changes)await bump(db,d,dev)}
  await bump(db,d,ev);return J({ok:1},h)}
 if(u.pathname==='/like'&&req.method==='POST'){
  const b=await req.json().catch(()=>({}));const uid=id(b.u);if(!uid)return J({ok:0},h,400);
  const r=await db.prepare('INSERT OR IGNORE INTO likes(uid,day) VALUES(?1,?2)').bind(uid,day()).run();
  return J({ok:1,n:await likes(db),me:1,new:!!r.meta.changes},h)}
 if(u.pathname==='/likes'){const uid=id(u.searchParams.get('u'));let me=0;if(uid)me=!!(await db.prepare('SELECT 1 FROM likes WHERE uid=?1').bind(uid).first());return J({n:await likes(db),me},h)}
 if(u.pathname==='/dash'){
  if(!env.DASH_KEY||u.searchParams.get('k')!==env.DASH_KEY)return new Response('Galat chaabi',{status:403});
  const rows=(await db.prepare("SELECT day,name,n FROM ev WHERE day>=date('now','-30 day') ORDER BY day").all()).results;
  const tot=(await db.prepare('SELECT name,SUM(n) n FROM ev GROUP BY name').all()).results;
  const lk=(await db.prepare('SELECT day,COUNT(*) n FROM likes GROUP BY day').all()).results;
  const all=(await db.prepare('SELECT COUNT(DISTINCT sid) n FROM vis').first()).n;
  return new Response(page({rows,tot,lk,likes:await likes(db),all,today:day()}),{headers:{'Content-Type':'text/html;charset=utf-8','Cache-Control':'no-store','X-Robots-Tag':'noindex'}})}
 return new Response('Awadh Undercity stats',{headers:h});
 }catch(e){return J({ok:0,err:String(e).slice(0,200)},h,500)}
}};
function page(D){return `<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Awadh Undercity – Dashboard</title>
<style>body{margin:0;font:15px/1.4 system-ui,sans-serif;background:#0b1020;color:#f3efe6}main{max-width:760px;margin:auto;padding:18px}h1{font-size:22px;margin:4px 0 2px}.s{color:#9aa3b8;font-size:13px;margin:0 0 16px}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.c{background:#161d33;border:1px solid #27304d;border-radius:12px;padding:12px}.c b{display:block;font-size:28px;color:#ffc21a;font-variant-numeric:tabular-nums}.c span{color:#b7bfd2;font-size:13px}
h2{font-size:16px;margin:22px 0 8px}.bars{display:flex;align-items:flex-end;gap:3px;height:130px;background:#161d33;border-radius:12px;padding:10px 10px 22px;position:relative}.bars i{flex:1;background:#ffc21a;border-radius:3px 3px 0 0;min-height:2px;position:relative}.bars i em{position:absolute;bottom:-18px;left:50%;transform:translateX(-50%);font-style:normal;font-size:10px;color:#8b93a8}
table{width:100%;border-collapse:collapse;background:#161d33;border-radius:12px;overflow:hidden}td{padding:7px 10px;border-top:1px solid #222b45}td:last-child{text-align:right;font-variant-numeric:tabular-nums;color:#ffc21a;font-weight:700}</style></head><body><main id="m"></main>
<script>const D=${JSON.stringify(D).replace(/</g,'\\u003c')};
const N={players:'Khiladi (alag log)',open:'Game khola',start:'Game shuru kiya',m_dev:'Raat-e-Qayamat',m_play:'Delivery',m_race:'Race',m_tour:'Lucknow darshan',race_done:'Race poori ki',race_win:'Race jeeti',ak_race:'AKKI race',ak_ng:'Hari bike jeeti',like:'Like dabaya',d_phone:'Phone se',d_pc:'Laptop/PC se'};
const T={};for(const r of D.tot)T[r.name]=r.n;const by={};for(const r of D.rows)(by[r.day]=by[r.day]||{})[r.name]=r.n;const td=by[D.today]||{};
const f=n=>(n||0).toLocaleString('en-IN'),esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]);
const days=[];for(let i=13;i>=0;i--){const d=new Date(Date.now()+5.5*36e5-i*864e5).toISOString().slice(0,10);days.push(d)}
const mx=Math.max(1,...days.map(d=>(by[d]||{}).players||0));
const cc=Object.entries(T).filter(([k])=>k.startsWith('cc_')).sort((a,b)=>b[1]-a[1]).slice(0,8);
const dn=new Intl.DisplayNames(['hi'],{type:'region'});
const row=k=>'<tr><td>'+esc(N[k]||k)+'</td><td>'+f(T[k])+'</td></tr>';
document.getElementById('m').innerHTML='<h1>Awadh Undercity – Dashboard</h1><p class="s">Aaj: '+D.today+' · har baar page kholne par naya data</p>'+
'<div class="g"><div class="c"><b>'+f(td.players)+'</b><span>Aaj ke khiladi</span></div><div class="c"><b>'+f(D.all)+'</b><span>Kul khiladi (ab tak)</span></div><div class="c"><b>'+f(D.likes)+'</b><span>❤️ Kul likes</span></div><div class="c"><b>'+f(td.start)+'</b><span>Aaj kitni baar khela</span></div></div>'+
'<h2>Pichhle 14 din ke khiladi</h2><div class="bars">'+days.map(d=>{const v=(by[d]||{}).players||0;return '<i style="height:'+(v/mx*100)+'%" title="'+d+': '+v+'"><em>'+d.slice(8)+'</em></i>'}).join('')+'</div>'+
'<h2>Kaunsa mode zyada chala (ab tak)</h2><table>'+['m_dev','m_race','m_play','m_tour'].map(row).join('')+'</table>'+
'<h2>Race aur AKKI</h2><table>'+['race_done','race_win','ak_race','ak_ng'].map(row).join('')+'</table>'+
'<h2>Phone ya PC</h2><table>'+['d_phone','d_pc'].map(row).join('')+'</table>'+
'<h2>Kahan se (desh)</h2><table>'+(cc.map(([k,n])=>{let nm=k.slice(3).toUpperCase();try{nm=dn.of(nm)||nm}catch{}return '<tr><td>'+esc(nm)+'</td><td>'+f(n)+'</td></tr>'}).join('')||'<tr><td>Abhi koi nahi</td><td>0</td></tr>')+'</table>';
</script></body></html>`}
