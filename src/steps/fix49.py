J='/home/claude/game/game.js'; s=open(J).read()
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# cars, autos and buses always see you when you are on the road, wait behind you and honk, never creep through you
g("if(D<24&&c.stuck<1.6)see(P.x,P.z,.35,.9);if(c.stuck>1.6)go=Math.min(go,c.stuck>3.5?2.2:1.3);",
  "let byP=0;if(D<26&&P.y-ground(P.x,P.z)<2.6){const g0=go;see(P.x,P.z,.55,1.1);byP=go<g0-.01&&go<1}if(!byP&&c.stuck>1.6)go=Math.min(go,c.stuck>3.5?2.2:1.3);if(byP){c.wp=(c.wp||0)+dt;if(c.wp>1.4&&D<16&&rnd()<dt*.5&&G.mode==='play')carHorn(c,.7)}else c.wp=0;")
g("c.stuck=c.v<.4?c.stuck+dt:Math.max(0,c.stuck-dt*2);","c.stuck=c.v<.4&&!byP?c.stuck+dt:Math.max(0,c.stuck-dt*2);")
# on foot in the fight the car does not drive through you either: it is held at your body
g("const dx=P.x-c.x,dz=P.z-c.z;if(!J.hi&&dx*dx+dz*dz<40){","const dx=P.x-c.x,dz=P.z-c.z;if(J.hi&&TN.on&&TN.me&&!TN.me.air&&dx*dx+dz*dz<40){const sn=Math.sin(c.h),cs=Math.cos(c.h),lf=dx*sn+dz*cs,ls=dx*cs-dz*sn,hw=c.m.w+.45,hl=c.m.l+.6;if(Math.abs(lf)<hl&&Math.abs(ls)<hw){const ol=hl-Math.abs(lf),os=hw-Math.abs(ls),f=TN.me;if(os<ol){const q=Math.sign(ls)||1;f.p.x+=cs*q*os;f.p.z-=sn*q*os}else if(lf>0&&c.v>.5){c.x-=sn*ol;c.z-=cs*ol;c.v=0}else{const q=Math.sign(lf)||1;f.p.x+=sn*q*ol;f.p.z+=cs*q*ol}}}\n    if(!J.hi&&dx*dx+dz*dz<40){")
# people step out of your way instead of walking through you
g("function stepFolk(dt){","function folkSep(){if(P.y-ground(P.x,P.z)>2.6)return;for(const p of folk){if(p.j&&p.j.k==='hit')continue;const dx=p.x-P.x,dz=p.z-P.z,d2=dx*dx+dz*dz,r=TN.on?.75:1.05;if(d2<r*r&&d2>1e-6){const d=Math.sqrt(d2),k=(r-d)/d;p.x+=dx*k;p.z+=dz*k}else if(d2<=1e-6)p.x+=r}}\nfunction stepFolk(dt){")
g("stepCars(dt);stepFolk(dt);stepCows(dt);gps(dt);","stepCars(dt);stepFolk(dt);folkSep();stepCows(dt);gps(dt);",2)
open(J,'w').write(s)
