# solid 3D parts for Rumi: buds ("momos"), balustrades, arch openings cut into walls, minarets
def bud(mm,x,y,z,s=1.,ang=0.,plane='xz'):
    k=len(mm.v)
    mm.lathe(0,0,0,[(.07*s,0),(.08*s,.1*s),(.27*s,.28*s),(.22*s,.48*s),(.07*s,.62*s),(.001,.72*s)],'#ffffff',6)
    ca,sa=math.cos(ang),math.sin(ang)
    for i in range(k,len(mm.v)):
        X_,Y_,Z_=mm.v[i]
        if plane=='xz': X_,Z_=X_*ca+Z_*sa,-X_*sa+Z_*ca
        else: Y_,Z_=Y_*ca+Z_*sa,-Y_*sa+Z_*ca
        mm.v[i]=[x+X_,y+Y_,z+Z_]
def obox(mm,p0,p1,z0,z1,w):
    L=math.dist(p0,p1); d=((p1[0]-p0[0])/L,(p1[1]-p0[1])/L); pr=(-d[1]*w/2,d[0]*w/2)
    B=[(p0[0]-pr[0],p0[1]-pr[1]),(p1[0]-pr[0],p1[1]-pr[1]),(p1[0]+pr[0],p1[1]+pr[1]),(p0[0]+pr[0],p0[1]+pr[1])]
    v=[(a,b,z0) for a,b in B]+[(a,b,z1) for a,b in B]
    mm.add(v,[(4,5,6,7),(3,2,1,0)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],'#ffffff')
def balus(mm,p0,p1,z,h=1.0,buds=True,bs=.9):
    L=math.dist(p0,p1)
    if L<.3: return
    obox(mm,p0,p1,z,z+.2,.36); obox(mm,p0,p1,z+h-.16,z+h,.4)
    n=max(1,int(L/.55))
    for i in range(n):
        t=(i+.5)/n; x=p0[0]+(p1[0]-p0[0])*t; y=p0[1]+(p1[1]-p0[1])*t; mm.lathe(x,y,z+.2,[(.08,0),(.11,.3),(.06,.5),(.07,h-.36)],'#ffffff',4)
    if buds:
        nb=max(1,int(L/1.15))
        for i in range(nb): t=(i+.5)/nb; bud(mm,p0[0]+(p1[0]-p0[0])*t,p0[1]+(p1[1]-p0[1])*t,z+h,bs)
def ring(pts,z,mm,h=1.0,closed=True,**k):
    for i in range(len(pts)-(0 if closed else 1)): balus(mm,pts[i],pts[(i+1)%len(pts)],z,h,**k)
def archp(cu,z0,w,h,n=8):
    r=w*.8; hs=z0+h-.742*w; cl=cu-w/2+r; a1=math.acos(-(r-w/2)/r)
    L=[(cu-w/2+.0,z0)]+[(cl+r*math.cos(a),hs+r*math.sin(a)) for a in np.linspace(math.pi,a1,n)]
    R=[(2*cu-x,z) for x,z in L[::-1]]
    return Polygon(L+R[1:]).buffer(0)
def facade(g,p0,p1,z0,z1,nout,holes=(),opens=(),dep=.8,c=.95,back=.3,odep=None):
    L=math.dist(p0,p1); d=((p1[0]-p0[0])/L,(p1[1]-p0[1])/L)
    P=lambda u,z,o=0:(p0[0]+d[0]*u-nout[0]*o,p0[1]+d[1]*u-nout[1]*o,z)
    ok=(d[1]*nout[0]-d[0]*nout[1])>0
    pg=sbox(0,z0,L,z1)
    for h in list(holes)+list(opens): pg=pg.difference(h)
    V_,T_=tess(pg); T_=T_ if ok else [t[::-1] for t in T_]; plas(g,[P(u,z) for u,z in V_],T_,c,6.)
    for h,dd,bk in [(h,dep,1) for h in holes]+[(h,odep or dep,0) for h in opens]:
        cc=list(h.exterior.coords); nn=len(cc); v=[P(u,z) for u,z in cc]+[P(u,z,dd) for u,z in cc]
        f=[(i,i+1,nn+i+1,nn+i) for i in range(nn-1)]; plas(g,v,f+[q[::-1] for q in f],c*.62,3.)
        if bk:
            vv,tt=tess(h); tt=tt if ok else [t[::-1] for t in tt]; plas(g,[P(u,z,dd) for u,z in vv],tt,back,3.)
def arcade(L,z0,h,n,w,margin=.4):
    sp=(L-2*margin)/n; return [archp(margin+sp*(i+.5),z0,min(w,sp*.72),h) for i in range(n)]
def minaret(mm,x,y,top=30.5,r=.82):
    mm.lathe(x,y,0,[(r*1.35,0),(r*1.35,1.2),(r*1.1,1.5),(r,1.8),(r*.96,top-5)],'#ffffff',14)
    for zz in np.arange(5,top-5,4.2): mm.lathe(x,y,zz,[(r*.98,0),(r*1.28,.12),(r*1.28,.32),(r*.98,.45)],'#ffffff',14)
    z=top-5; mm.lathe(x,y,z,[(r*.96,0),(r*1.1,.6),(r*1.6,1.3),(r*1.75,1.45),(r*1.75,1.6),(.001,1.6)],'#ffffff',14)
    z+=1.6
    for k in range(6): a=k*math.pi/3; mm.cyl(x+r*1.25*math.cos(a),y+r*1.25*math.sin(a),z,.09,.08,1.25,'#ffffff',6)
    mm.cyl(x,y,z+1.25,r*1.55,r*1.55,.22,'#ffffff',12)
    mm.lathe(x,y,z+1.47,[(r*1.3,0),(r*1.42,.25),(r*1.3,.55),(r*.95,.85),(r*.5,1.08),(r*.15,1.2),(.001,1.24)],'#ffffff',14)
    mm.lathe(x,y,z+2.7,[(.06,0),(.1,.12),(.04,.3),(.07,.42),(.001,.6)],'#ffffff',6)
