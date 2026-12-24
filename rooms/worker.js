import{Hall,Lobby,look}from'./hall.js';
import{Player,Board,yodha}from'./yodha.js';
export{Hall,Lobby,Player,Board};
// Awadh Undercity: rooms for 2-4 friends. A room is a code; the Durable Object relays each player's state to the others.
const OK=/^https:\/\/((?:sssricky97|prashantshuklaa)\.github\.io|[a-z0-9-]+\.claudeusercontent\.com|claude\.ai|localhost(:\d+)?)$|^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/;
const KEYS=['hero','didi','aunty','uncle','jacket'],MAX=4;
const clean=s=>String(s||'').replace(/[<>&"'\\]/g,'').slice(0,12).trim();
/* what friends may tell each other; hi, join, bye, full and pong only ever come from here. HOST: only from the one who started the room */
const PASS=new Set(['s','g','hit','me','go','end','rgo','rdy','rcd','r','rf','call','kw','come']),HOST=new Set(['g','go','end','rgo','rcd']);
export class Room{
  constructor(ctx,env){this.ctx=ctx;this.C=new Map()}
  info(){return this.ctx.getWebSockets().map(w=>w.deserializeAttachment()).filter(Boolean)}
  host(){const L=this.info().map(a=>a.id);return L.length?Math.min(...L):0}
  cast(o,skip){const s=JSON.stringify(o);for(const w of this.ctx.getWebSockets())if(w!==skip)try{w.send(s)}catch(e){}}
  async fetch(req){
    const u=new URL(req.url),pair=new WebSocketPair(),[c,s]=Object.values(pair),uid=String(u.searchParams.get('u')||'').replace(/[^\w-]/g,'').slice(0,24);
    /* the same phone again: its old connection is dead, it keeps its number */
    const old=uid&&this.ctx.getWebSockets().find(w=>w.deserializeAttachment()?.u===uid),mine=old&&old.deserializeAttachment();
    if(mine){old.serializeAttachment(null);try{old.close(4003,'again')}catch(e){}this.cast({t:'bye',i:mine.id,host:this.host()||mine.id})}
    const now=this.info();this.ctx.acceptWebSocket(s);
    if(now.length>=MAX){s.serializeAttachment(null);s.send(JSON.stringify({t:'full'}));s.close(4001,'full');return new Response(null,{status:101,webSocket:c})}
    /* a number is never given twice, so the lowest one is always the longest here: the host */
    const nx=now.length||mine?Math.max(+(await this.ctx.storage.get('nx'))||1,...now.map(a=>a.id+1)):1,id=mine?mine.id:nx;if(!mine)await this.ctx.storage.put('nx',nx+1);
    const av=look(u.searchParams.get('av'));
    const me={id,n:clean(u.searchParams.get('n'))||('Rider '+id),k:KEYS.includes(u.searchParams.get('k'))?u.searchParams.get('k'):'hero',av},pub=a=>({id:a.id,n:a.n,k:a.k,av:a.av});
    s.serializeAttachment({...me,u:uid});const host=this.host();
    const st=(await this.ctx.storage.get('go'))||null;
    s.send(JSON.stringify({t:'hi',id,host,peers:now.map(pub),go:now.length?st:null}));
    if(!now.length)await this.ctx.storage.delete('go');
    this.cast({t:'join',p:me,host},s);
    return new Response(null,{status:101,webSocket:c})}
  async webSocketMessage(ws,msg){
    if(typeof msg!=='string'||msg.length>6000)return;const a=ws.deserializeAttachment();if(!a)return;
    /* an honest phone sends about 25 a second */
    const now=Date.now(),f=this.C.get(a.id)||{c:0,t:now};this.C.set(a.id,f);if(now-f.t>1000){f.t=now;f.c=0}if(++f.c>45)return;
    let o;try{o=JSON.parse(msg)}catch(e){return}if(!o||typeof o!=='object')return;o.i=a.id;
    if(o.t==='ping'){ws.send(JSON.stringify({t:'pong',c:o.c}));return}
    if(o.t==='me'){a.n=clean(o.n)||a.n;if(KEYS.includes(o.k))a.k=o.k;a.av=look(JSON.stringify(o.av||null))||a.av;ws.serializeAttachment(a);this.cast({t:'me',i:a.id,n:a.n,k:a.k,av:a.av},ws);return}
    if(!PASS.has(o.t)||HOST.has(o.t)&&a.id!==this.host())return;
    if(o.t==='go')await this.ctx.storage.put('go',o);
    if(o.t==='end')await this.ctx.storage.delete('go');
    this.cast(o,ws)}
  async webSocketClose(ws){this.left(ws)}
  async webSocketError(ws){this.left(ws)}
  left(ws){const a=ws.deserializeAttachment();if(!a)return;this.C.delete(a.id);ws.serializeAttachment(null);try{ws.close(1000,'bye')}catch(e){}this.cast({t:'bye',i:a.id,host:this.host()},ws)}
}
export default{async fetch(req,env){
  const u=new URL(req.url),o=req.headers.get('Origin');
  const m=u.pathname.match(/^\/r\/([A-Za-z0-9]{4,6})$/);
  if(m){if(req.headers.get('Upgrade')!=='websocket')return new Response('websocket only',{status:426});if(o&&!OK.test(o))return new Response('no',{status:403});
    return env.ROOM.get(env.ROOM.idFromName(m[1].toUpperCase())).fetch(req)}
  /* public rooms: /q answers which room to join, /h/ID is that room (hall.js) */
  const q=u.pathname==='/q',h=u.pathname.match(/^\/h\/([A-Z0-9]{6})$/);
  if(q||h){if(o&&!OK.test(o))return new Response('no',{status:403});
    if(q){const r=await env.LOBBY.get(env.LOBBY.idFromName('lobby')).fetch('https://l/pick?last='+encodeURIComponent(u.searchParams.get('last')||'')+(u.searchParams.get('peek')?'&peek=1':''));return new Response(r.body,{headers:{'content-type':'application/json','cache-control':'no-store','Access-Control-Allow-Origin':o||'*'}})}
    if(req.headers.get('Upgrade')!=='websocket')return new Response('websocket only',{status:426});
    const to=new URL(req.url);to.searchParams.set('h',h[1]);return env.HALL.get(env.HALL.idFromName(h[1])).fetch(new Request(to,req))}
  /* profiles, boards, league, races, reminder (yodha.js) */
  const y=u.pathname.match(/^\/y\/([a-z]+)$/);
  if(y){if(o&&!OK.test(o))return new Response('no',{status:403});const H={'content-type':'application/json','cache-control':'no-store','Access-Control-Allow-Origin':o||'*'};
    try{return new Response(JSON.stringify(await yodha(req,env,y[1])),{headers:H})}catch(e){return new Response('{"err":"server"}',{status:500,headers:H})}}
  return new Response('Awadh Undercity rooms: ok',{headers:{'Access-Control-Allow-Origin':'*'}})}};
