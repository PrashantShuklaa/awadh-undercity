# real recordings: start sound when the ride begins, scooter/bike loop and pass-bys in the traffic
s=open('/home/claude/game/game.js').read()
r("pend=()=>{Object.assign(G,{mode:'play',","pend=()=>{shot('estart',.65);Object.assign(G,{mode:'play',")
r("TRF.L=[['e_auto',1],['e_car',1],['e_bus',1]].map(([k])=>","TRF.L=[['e_auto',1],['e_car',1],['e_bus',1]].concat(VAR.e_bike?[['e_bike',1]]:[]).map(([k])=>")
r("B=[null,null,null],D=[60,60,80]","B=[null,null,null,null],D=[60,60,80,60]")
r("c.m.two||c.k==='auto'?0:1","c.m.two?(TRF.L.length>3?3:0):c.k==='auto'?0:1")
r("b=c.m.two?1.28:1,e=i===2?.8:i===1?.85:.82","b=i===3?1:c.m.two?1.28:1,e=i===3?.9:i===2?.8:i===1?.85:.82")
r("l=Math.abs(-dx*k+dz*s);","l=Math.abs(-dx*k+dz*s);if(c.m.two&&VAR.bpass&&c.v>4&&d>3&&d<28&&!(TRF.pb>clock)&&!(c.pb>clock)){const cv=-((s*c.v-P.vx)*dx+(k*c.v-P.vz)*dz)/d;if(cv>6&&d/cv>.9&&d/cv<1.4){c.pb=clock+8;TRF.pb=clock+2.5;at3('bpass',c.x,c.z,.95,{rate:rr(.94,1.08),ref:12})}}")
open('/home/claude/game/game.js','w').write(s)
