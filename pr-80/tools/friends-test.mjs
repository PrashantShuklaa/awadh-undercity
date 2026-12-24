// node tools/friends-test.mjs [http://127.0.0.1:8787] : checks the friend rooms (code) with simulated players (needs `npx wrangler dev` in rooms/)
setTimeout(()=>{console.log('FAIL took longer than 90 s');process.exit(1)},9e4);
const B=(process.argv[2]||'http://127.0.0.1:8787').replace('http','ws'),wait=ms=>new Promise(r=>setTimeout(r,ms));let bad=0;
const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad++};
const code=()=>Array.from({length:4},()=>'ABCDEFGHJKMNPQRSTUVWXYZ'[Math.random()*23|0]).join('');
const join=async(h,n,x='')=>{const w=new WebSocket(`${B}/r/${h}?n=${encodeURIComponent(n)}&k=didi${x}`),c={w,n,in:[],id:0,host:0,close:0,send:o=>w.send(typeof o==='string'?o:JSON.stringify(o)),of:t=>c.in.filter(o=>o.t===t)};
  w.onclose=e=>{c.close=e.code};w.onmessage=e=>{const o=JSON.parse(e.data);if(o.t==='hi')c.id=o.id;if(o.host)c.host=o.host;c.in.push(o)};for(let i=0;i<60&&!c.id&&!c.close;i++)await wait(50);return c};
const until=async(f,ms=2500)=>{for(let i=0;i<ms/50&&!f();i++)await wait(50);return!!f()};

/* ---- what is passed on */
{const h=code(),a=await join(h,'Asha'),b=await join(h,'Bablu');ok(a.id===1&&b.id===2&&b.host===1,'two friends in a room');
  await until(()=>a.of('join').length);a.in.length=0;
  for(const t of['hi','join','bye','full','pong','xyz'])b.send({t,id:9,host:9,p:{id:9,n:'x',k:'<b>'},peers:[]});b.send('not json');b.send('[1]');b.send({t:'s',p:[1,2,3]});await until(()=>a.of('s').length);await wait(200);
  ok(a.in.length===1&&a.in[0].t==='s'&&a.in[0].i===2,'only known messages are passed on, with the number of the sender: '+a.in.map(o=>o.t).join(' '));
  a.in.length=0;b.send({t:'me',n:'Bab<i>lu',k:'<b>',av:{tp:3,mo:'<b>',zz:1}});await until(()=>a.of('me').length);const m=a.of('me')[0]||{};ok(m.n==='Babilu'&&m.k==='didi'&&m.av&&m.av.tp===3&&m.av.mo===-1&&!('zz'in m.av),'a changed name and look arrive clean');
  a.in.length=0;b.send({t:'rgo',r:1,n:1});b.send({t:'go',pl:1,n:1});b.send({t:'rcd',n:1});await wait(400);ok(!a.in.length,'a guest cannot start the race or the night');
  a.send({t:'rgo',r:1,n:2});await until(()=>b.of('rgo').length);ok(b.of('rgo').length===1,'the host can');
  await wait(1100);a.in.length=0;for(let i=0;i<100;i++)b.send({t:'r',p:[i,0,0,0,0,0,9]});await wait(700);ok(a.of('r').length>30&&a.of('r').length<=45,'100 messages at once: '+a.of('r').length+' arrive');
  await wait(1000);a.in.length=0;for(let i=0;i<30;i++){b.send({t:'s',p:[i]});b.send({t:'g',L:[]});await wait(66)}await wait(200);ok(a.of('s').length===30,'an honest phone loses nothing');
  a.w.close();b.w.close();await wait(200)}
/* ---- one host, the same for everybody */
{const h=code(),a=await join(h,'Asha'),b=await join(h,'Bablu');a.w.close();await until(()=>b.host===b.id);ok(b.host===b.id,'the host leaves: the next one is host');
  const c=await join(h,'Chhotu');await until(()=>b.of('join').length);ok(c.id===3&&c.host===b.id&&b.host===b.id&&b.of('join').at(-1).host===b.id,'somebody new comes: number '+c.id+', all say host '+c.host);
  c.in.length=0;b.send({t:'rgo',r:7,n:1});await until(()=>c.of('rgo').length);ok(c.of('rgo').length===1,'and his race reaches the new one');
  const u='&u=tele'+code(),d=await join(h,'Dolly',u),d2=await join(h,'Dolly',u);await wait(300);d.in.length=0;d.send({t:'s',p:[1]});b.send({t:'s',p:[2]});await until(()=>d2.of('s').length);ok(d2.id===d.id&&d2.of('hi')[0].peers.length===2&&!d.of('s').length&&d2.of('s').length===1,'the same phone again takes its old place, the dead connection is out');
  ok(!JSON.stringify([b.in,c.in,d2.in]).includes('tele'),'nobody sees the id of another phone');
  for(const x of[b,c,d2])x.w.close();await wait(300);const e=await join(h,'Esha');ok(e.id===1&&e.host===1,'an empty room starts again from 1');e.w.close();await wait(100)}
/*@E@*/
console.log(bad?bad+' FAILED':'all good');process.exit(bad?1:0);
