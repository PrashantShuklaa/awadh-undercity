# AKKI rides a green, sharp sport bike now ("Sher 650"); that is the Race 3 prize. The red Aandhi stays for whoever has it.
J='/home/claude/game/game.js'
s=open(J).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80])
    s=s.replace(a,b)
r("  bijli:{name:'Bijli 400',","  ng:{name:'Sher 650 (AKKI ki hari)',top:1.45,acc:1.5,hd:1.15,tn:1.15,r:.30,rr:.305,head:.42,f:.72,b:-.66,hub:1,file:'akbike2',m:['ng_body','ng_rider','ng_fork','ng_wf','ng_wr']},\n  bijli:{name:'Bijli 400',")
r("sb:[.80,.99,.075,.955,-1.0,.045]","sb:[.80,.99,.075,.955,-1.0,.045],ng:[.772,.97,.06,1.03,-.86,.04]")
r("const EXH={sb:","const EXH={ng:[[.217,.605,-.84,.35]],sb:")
r("const INDP={sb:","const INDP={ng:[.135,.86,-.865,.19,.8,.44,0,0],sb:")
r("ERV={sb:","ERV={ng:[1600,12500],sb:")
r("({sb:[.96,-.72],","({ng:[1.0,-.62],sb:[.96,-.72],")
r("for(const k in f[t])if(f[t][k].bijli&&!f[t][k].sb)f[t][k].sb=f[t][k].bijli;","for(const k in f[t]){if(f[t][k].bijli&&!f[t][k].sb)f[t][k].sb=f[t][k].bijli;if(f[t][k].bijli&&!f[t][k].ng)f[t][k].ng=f[t][k].bijli}")
r("if(o.r_bijli&&!o.r_sb)o.r_sb=o.r_bijli;","if(o.r_bijli&&!o.r_sb)o.r_sb=o.r_bijli;if(o.r_bijli&&!o.r_ng)o.r_ng=o.r_bijli;")
r("\nlet BK=BIKES[store.get('lr-bike')]&&(store.get('lr-bike')!=='sb'||store.get('lr-sb'))?","\nconst bOwn=k=>k==='sb'?!!store.get('lr-sb'):k==='ng'?!!store.get('lr-ng'):true;\nlet BK=BIKES[store.get('lr-bike')]&&bOwn(store.get('lr-bike'))?")
r("filter(([k])=>k!=='sb'||store.get('lr-sb'))","filter(([k])=>bOwn(k))",2)
r("BK!=='sb'&&clock-(RB.tip??-99)>8","BK!=='sb'&&BK!=='ng'&&clock-(RB.tip??-99)>8")
r("taakat wali bike chahiye: AKKI ki Aandhi!","taakat wali bike chahiye: AKKI wali bike!")
r("if(!n.dyn||BK!=='sb'||Math.abs(P.v)<11)return false;","if(!n.dyn||BK!=='sb'&&BK!=='ng'||Math.abs(P.v)<11)return false;")
r("toast('Nakabandi uda di! Aandhi ki taakat!'","toast('Nakabandi uda di! '+(BK==='ng'?'Sher':'Aandhi')+' ki taakat!'")
# the AKKI offer block now speaks of the green bike
a=s.index("const AKL={lv:0,i:-1},AKP=");b=s.index("function palDown(u,side,",a)
seg=s[a:b]
for x,y in [("store.get('lr-sb')","store.get('lr-ng')"),("store.set('lr-sb',1)","store.set('lr-ng',1)"),("'AKKI ki bike: Aandhi 1000'","'AKKI ki hari bike: Sher 650'"),("'Aandhi 1000'","'Sher 650'"),("Aandhi 1000 tumhari","Sher 650 tumhari"),("Aandhi 1000 ab tumhari","Sher 650 ab tumhari"),("needBike('sb')","needBike('ng')"),("heroBike(rdOn,'sb')","heroBike(rdOn,'ng')"),("setBike('sb');$('bike').value='sb'","setBike('ng');$('bike').value='ng'"),("b:'sb'","b:'ng'"),("Meri Aandhi se jeet ke dikhao!","Meri hari Sher se jeet ke dikhao!"),("BIKES.sb","BIKES.ng"),("m('sb_body'),m('sb_fork'),w('sb_wf',","m('ng_body'),m('ng_fork'),w('ng_wf',"),("w('sb_wr',","w('ng_wr',")]:
    assert x in seg,(x)
    seg=seg.replace(x,y)
s=s[:a]+seg+s[b:]
open(J,'w').write(s)
H='/home/claude/game/head.html';h=open(H).read()
h=h.replace("%3Cpath d='M9 17l8-9h10l4 3h7l3 6-6 0-4-4H20z' fill='%23b0101b'/%3E","%3Cpath d='M9 17l8-9h10l4 3h7l3 6-6 0-4-4H20z' fill='%235ccf1e'/%3E")
h=h.replace("rgba(176,16,27,.45)","rgba(60,170,30,.42)")
open(H,"w").write(h)
