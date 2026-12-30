"""Ejercicios. Cada función recibe t (0 = inicio, 1 = final) y ar (dibujar la flecha) y devuelve la escena."""
from kit import *
E={}
def ex(f):E[f.__name__]=f;return f
def line(sh,Y,back=0,neck=0,look=0):
    """Tronco recto con los hombros en sh y eje hacia la cabeza Y (dx,dy). back: curva del pecho, look: cabeza"""
    Y=nrm(V(*Y));X=V(Y[1],-Y[0]);p=Fr(add(sh,mul(Y,-.477),mul(X,.008)),X,Y);c=p.bend((0,1.10,0),back);return p,c,c.bend((0,1.54,0),look)
FL=lambda z:(XP,V(0,-1,0))
def hands_floor(s,x,zz,pole,y=.030):
    for i in(0,1):z=1-2*i;s.arm(i,V(x,y,z*zz),pole(z),V(1,0,-z*.10),DN,.06)
def toes(s,x,y=.186,zz=.085,hip=None):
    for i in(0,1):z=1-2*i;s.leg(i,V(x,y,z*zz),V(0,-1),V(.12,-1),XP)
def fin(s):s.head();s.pelvis();return s

@ex
def bandrow(t,ar):
    s=S();s.cam(26,13,.70,(.32,.45,0));u=ss(0,1,t);p=Fr(V(0,.150),V(1,0),UP).bend((0,.955,0),mix(10,-4,u));c=p.bend((0,1.10,0),mix(8,-3,u));sr=mix(.045,-.035,u)
    s.body(p,c,c.bend((0,1.54,0),-4),((sr,0),(sr,0)));g={}
    for i in(0,1):
        z=1-2*i;s.leg(i,V(.795,.098,z*.075),UP,V(.10,1),XN);g[i]=mix(V(.60,.52,z*.10),V(.150,.335,z*.185),u);s.grab(i,g[i],mix(V(1,-.10,-z*.10),V(1,.12,-z*.06),u),V(0,0,-z),V(-.5,-1,z*.55))
    for z,i in((1,0),(-1,1)):
        for y in(.0,.022):s.band(PURPLE,[add(g[i],V(.0,-y+.010)),V(.893,.150+y,z*.085)],.0065)
    for y in(.150,.172):s.band(PURPLE,[V(.893,y,.085),V(.900,y,0),V(.893,y,-.085)],.0065)
    s.mat(-.36,1.02);fin(s)
    for m in('dorsal','romboides','biceps'):s.m(m)
    if ar:s.arrow(V(.56,.72,.12),V(.18,.66,.12))
    return s

def tower(s):
    s.cap(METAL,V(0,2.12,-.50),V(0,2.12,.50),.016)
    for z in(-.40,.40):s.box(METAL,V(-.62,1.09,z),V(.026,1.09,.026));s.box(METAL,V(-.31,2.12,z),V(.31,.018,.018));s.box(METAL,V(-.30,.025,z),V(.46,.025,.028))
    s.box(METAL,V(-.62,.40,0),V(.02,.02,.40));s.box(METAL,V(-.62,2.12,0),V(.02,.02,.40))
@ex
def tchinband(t,ar):
    s=S();s.cam(48,5,1.36,(-.16,1.24,0));u=ss(0,1,t);y=mix(.10,.585,u);x=mix(-.02,-.10,u);p=Fr(V(x-.01,.955+y),V(1,mix(0,-.10,u)),UP);c=p.bend((0,1.10,0),mix(0,-10,u));up=mix(.045,.0,u)
    s.body(p,c,c.bend((0,1.54,0),mix(-8,-4,u)),((0,up),(0,up)));tower(s)
    for i in(0,1):z=1-2*i;s.grab(i,V(0,2.12,z*.165),V(mix(.05,.30,u),1),V(-1,mix(0,.3,u),0),V(1,-.6,z*.35))
    h=p.w(0,.925,0);s.leg(1,add(h,V(.02,-.82,-.10)),XP,V(.55,-.83),V(.83,.55));s.leg(0,add(h,V(-.17,-.60,.10)),XP,V(-.35,-.93),V(1,-.35))
    kn=s.lg[0][1];w=add(kn,V(-.055,-.050,0))
    for z in(-.055,.055):s.band(GREEN,[V(0,2.105,.085+z*.25),add(kn,V(.045,.045,z)),add(w,V(0,0,z*.85))],.0085)
    s.band(GREEN,[add(w,V(0,0,-.047)),add(w,V(-.004,-.012,0)),add(w,V(0,0,.047))],.0085);s.cyl(GREEN,V(0,2.12,.085),ZP,.026,.022,.006)
    fin(s)
    for m in('dorsal','biceps'):s.m(m)
    if ar:s.arrow(V(0,1.30,.70),V(0,1.74,.70))
    return s

@ex
def pullapart(t,ar):
    s=S();s.cam(-62,15,.98,(.10,.93,0));u=ss(0,1,t);p=Fr(V(0,.955));c=p.bend((0,1.10,0),-2);sr=mix(.05,-.03,u);s.body(p,c,c.bend((0,1.54,0),0),((sr,0),(sr,0)));g={}
    for i in(0,1):
        z=1-2*i;s.leg(i,V(-.01,.092,z*.13),XP,rot(XP,UP,-z*10));a=math.radians(mix(-4,80,u));sh=s.sh[i];D=V(math.cos(a),0,z*math.sin(a));g[i]=add(sh,mul(D,.600),V(0,-.02));s.grab(i,g[i],D,DN,V(0,-1,z*.4) if 0 else add(mul(V(0,0,z),.4),V(-.3,-1)))
        g[i]=add(g[i],V(0,0,0))
    for y in(-.008,.010):s.band(PURPLE,[add(g[0],V(0,y)),add(g[1],V(0,y))],.0065)
    fin(s)
    for m in('hombro_post','romboides'):s.m(m)
    if ar:
        s.arrow(V(.2,1.66,.30),V(.2,1.66,.60));s.arrow(V(.2,1.66,-.30),V(.2,1.66,-.60))
    return s

@ex
def pikepush(t,ar):
    s=S();s.cam(30,13,.70,(.10,.48,0));u=ss(0,1,t);sh=mix(V(.34,.555),V(.375,.345),u);hp=mix(V(-.02,.875),V(.075,.745),u);Y=nrm(sub(sh,hp));p,c,h=line(sh,Y,0,0,mix(6,-8,u));s.body(p,c,h)
    hands_floor(s,.545,.235,lambda z:V(-.75,.35,z*.9));
    for i in(0,1):z=1-2*i;s.leg(i,V(-.43,.150,z*.10),V(1,-.2),V(.62,-.785),V(.785,.62))
    s.mat(-.62,.86);fin(s)
    for m in('hombro','triceps'):s.m(m)
    if ar:s.arrow(V(.40,.96,0),V(.40,.70,0))
    return s

def push(s,u,ax=-.86,ay=.186,y0=.565,y1=.185,wx=.44,elb=lambda z:V(-.8,.45,z*.85)):
    L=1.337;y=mix(y0,y1,u);dy=y-ay;sh=V(ax+math.sqrt(L*L-dy*dy),y);p,c,h=line(sh,(sh[0]-ax,dy),0,0,mix(-14,-10,u));s.body(p,c,h);hands_floor(s,wx,.235,elb,);toes(s,ax,ay);return c
@ex
def bandpush(t,ar):
    s=S();s.cam(24,13,.96,(-.03,.38,0));u=ss(0,1,t);c=push(s,u)
    for d in(0,.030):
        pts=[]
        for i in(0,1):
            z=1-2*i;el=s.ar[i][1];q=[V(.50,.014,z*.235),V(.480+d,.045,z*.305),add(s.sh[i],c.d(-.050-d*.3,-.045-d,z*.088)),c.w(-.085,1.400-d,z*.185),c.w(-.122,1.385-d,z*.120),c.w(-.130,1.375-d,z*.05)];pts=pts+q if i==0 else pts+q[::-1]
        s.band(PURPLE,pts,.0075)
    s.mat(-1.10,.86);fin(s)
    for m in('pecho','triceps'):s.m(m)
    if ar:s.arrow(V(.38,1.00,0),V(.38,.74,0))
    return s
@ex
def declinepush(t,ar):
    s=S();s.cam(24,12,.96,(-.07,.48,0));u=ss(0,1,t);s.slab(PAD,V(-.93,.445,0),V(.17,.026,.23),.012,.03)
    for a in(-.13,.13):
        for b in(-.18,.18):s.box(METAL,V(-.93+a,.21,b),V(.015,.21,.015))
    push(s,u,-.875,.655,.575,.20,.42);s.mat(-.66,.90);fin(s)
    for m in('pecho_alto','hombro_ant','triceps'):s.m(m)
    if ar:s.arrow(V(.38,1.10,0),V(.38,.84,0))
    return s

@ex
def bandrdl(t,ar):
    s=S();s.cam(-30,9,.97,(.06,.90,0));u=ss(0,1,t);p=Fr(V(mix(0,-.20,u),mix(.955,.915,u))).bend((0,.955,0),mix(2,66,u));c=p.bend((0,1.10,0),mix(0,6,u));s.body(p,c,c.bend((0,1.54,0),mix(0,-22,u)));g={}
    for i in(0,1):
        z=1-2*i;s.leg(i,V(-.01,.092,z*.115),XP,rot(XP,UP,-z*6));q=add(s.sh[i],V(mix(.09,-.02,u),mix(-.60,-.605,u),z*mix(.030,.0,u)));g[i]=q;s.grab(i,q,DN,V(-1,0,0),V(-1,0,z*.35))
    for i,z in((0,1),(1,-1)):
        for d in(-.022,.030):s.band(PURPLE,[add(g[i],V(d*.5,0,0)),V(.035+d,.020,z*.170)],.007)
    for d in(-.022,.030):s.band(PURPLE,[V(.035+d,.010,.170),V(.035+d,.010,-.170)],.007)
    fin(s)
    for m in('gluteo','femoral'):s.m(m)
    if ar:s.arrow(V(-.52,1.12,.1),V(-.52,.78,.1))
    return s

@ex
def slrdl(t,ar):
    s=S();s.cam(-24,9,.99,(-.06,.91,0));u=ss(0,1,t);p=Fr(V(mix(.01,-.06,u),mix(.955,.930,u))).bend((0,.955,0),mix(3,76,u));c=p.bend((0,1.10,0),mix(0,4,u));s.body(p,c,c.bend((0,1.54,0),mix(0,-24,u)))
    s.leg(1,V(-.01,.092,-.045),XP,XP);h=p.w(0,.925,HP);q_=math.radians(mix(9,93,u));a=V(-.826*math.sin(q_),-.826*math.cos(q_),.02);s.leg(0,add(h,a),mix(V(1,0),V(.1,-1),u),mix(V(.80,-.60),V(.10,-1),u),mix(V(.60,.80),XP,u))
    q=add(s.sh[0],V(mix(.05,.0,u),-.605,mix(.045,.0,u)));s.grab(0,q,DN,mix(ZN,XN,u),V(-1,0,.35));s.dumb(q,mix(XP,ZP,u))
    s.arm(1,add(s.sh[1],mix(V(.02,-.52,-.06),V(-.06,-.50,-.10),u)),V(-1,0,-.4))
    fin(s);s.m('gluteo');s.m('femoral',only=1);s.m('femoral',only=0)
    if ar:s.arrow(V(.84,1.30,.1),V(.84,.96,.1))
    return s

def supine(s,hy,look=0,sx=-.44,sy=.115):
    """boca arriba, cabeza hacia -X, cadera a la altura hy"""
    d=(hy-sy)/.477;d=min(.8,max(-.05,d));Y=nrm(V(-math.sqrt(1-d*d),-d));X=V(Y[1],-Y[0]);p=Fr(add(V(sx,sy),mul(Y,-.477),mul(X,.008)),X,Y);b=math.degrees(math.asin(d));c=p.bend((0,1.10,0),b*.30);q=c.w(-.008,1.432,0);e=sub(V(sx,sy),q);p.o=add(p.o,e);c=p.bend((0,1.10,0),b*.30)
    s.body(p,c,c.bend((0,1.52,0),b*.62+look))
    for i in(0,1):z=1-2*i;s.arm(i,V(sx+.50,.030,z*.33),V(0,-.4,z),V(1,0,z*.12),DN,.06)
    return p
@ex
def slbridge(t,ar):
    s=S();s.cam(20,11,.89,(.10,.44,0));u=ss(0,1,t);p=supine(s,mix(.128,.40,u));s.leg(0,V(.47,.092,.10),UP,XP)
    h,kn=s.lg[0][0],s.lg[0][1];d=nrm(sub(kn,h));D=nrm(mix(V(d[0],d[1]),V(.80,.60),.35));h1=p.w(-.004,.925,-HP);s.leg(1,add(h1,mul(D,.832)),UP,V(-D[1]*.95+D[0]*.25,D[0]*.95+D[1]*.25),mul(D,-1))
    s.mat(-.90,.86);fin(s);s.m('gluteo');s.m('femoral')
    if ar:s.arrow(V(-.02,.60,.30),V(-.02,.86,.30))
    return s
@ex
def towelcurl(t,ar):
    s=S();s.cam(20,11,.86,(.10,.38,0));u=ss(0,1,t);supine(s,mix(.385,.205,u));x=mix(.40,.785,u)
    for i in(0,1):z=1-2*i;s.leg(i,V(x,.134,z*.095),UP,V(.38,.925),V(-.925,.38))
    s.slab(TOWEL,V(x-.0,.020,0),V(.135,.011,.21),.008,.02);s.mat(-.90,.18);fin(s);s.m('femoral');s.m('gluteo')
    if ar:s.arrow(V(.36,.030,.42),V(.74,.030,.42))
    return s

@ex
def slcalf(t,ar):
    s=S();s.cam(-30,8,1.12,(.12,1.02,0));u=ss(0,1,t);a=math.radians(mix(17,-40,u));F=V(math.cos(a),math.sin(a));U=V(-F[1],F[0]);B=V(.11,.175);k=add(B,mul(F,-.105),mul(U,.086))
    s.box(WOOD,V(.30,.0865,0),V(.23,.0865,.30),.008);s.box(WALL,V(.71,1.02,0),V(.05,1.02,.46),.004)
    p=Fr(V(k[0]+.012,k[1]+.860),nrm(V(1,-.03)),UP);c=p.bend((0,1.10,0),1);s.body(p,c,c.bend((0,1.54,0)))
    s.leg(0,add(k,V(0,0,.05)),XP,F,U);h=p.w(0,.925,-HP);s.leg(1,add(h,V(-.27,-.60,0)),V(1,.1),V(-.15,-1),V(1,-.15))
    s.arm(1,V(.635,mix(1.30,1.36,u),-.20),V(-.2,-1,-.4),V(.0,1),XP,.05);q=add(s.sh[0],V(.03,-.605,.055));s.grab(0,q,DN,ZN,V(-1,0,.35));s.dumb(q,XP)
    fin(s);s.m('gemelo',only=0);s.m('soleo',only=0)
    if ar:s.arrow(V(-.62,.30,.05),V(-.62,.64,.05))
    return s

@ex
def bandpallof(t,ar):
    s=S();s.cam(38,9,1.08,(.12,.90,.30));u=ss(0,1,t);p=Fr(V(-.01,.945));c=p.bend((0,1.10,0),2);sr=mix(0,.05,u);s.body(p,c,c.bend((0,1.54,0)),((sr,0),(sr,0)))
    for i in(0,1):z=1-2*i;s.leg(i,V(-.01,.092,z*.16),XP,rot(XP,UP,-z*12))
    g=mix(V(.235,1.215),V(.625,1.235),u);s.grab(1,add(g,V(0,.030,.0)),mix(V(.30,.10,1),V(1,0,.34),u),V(-.2,0,1),V(-.3,-1,-.7));s.grab(0,add(g,V(0,-.038,.0)),mix(V(.30,.10,-1),V(1,0,-.34),u),V(-.2,0,-1),V(-.3,-1,.7))
    A=V(.10,1.225,1.02);s.box(METAL,V(.10,.90,1.06),V(.028,.90,.028));s.box(METAL,V(.10,.022,1.06),V(.30,.022,.03));s.box(METAL,V(.10,.022,1.06),V(.03,.022,.20));s.slab(PURPLE,V(.10,1.225,1.06),V(.036,.022,.036),.005,.010)
    for y in(-.012,.012):s.band(PURPLE,[add(g,V(0,y,.02)),add(A,V(0,y))],.007)
    fin(s);s.m('abdomen');s.m('oblicuo')
    if ar:s.arrow(V(.42,1.48,0),V(.80,1.48,0))
    return s

# ---- gimnasio ----
def stack(s,c,ax,h=2.0,lift=0.,w=.15):
    """Torre de placas: c base (x,0,z), ax dirección horizontal entre los dos postes, lift 0-1 cuánto sube el peso"""
    ax=nrm(ax);n=cross(ax,UP);q=lambda a,y,b=0:add(V(c[0],y,c[2]),mul(ax,a),mul(n,b))
    for a in(-w,w):s.box(METAL,q(a,h/2),V(.025,h/2,.025),.004,ax)
    s.box(METAL,q(0,h-.02),V(w+.025,.025,.025),.004,ax);s.box(METAL,q(0,.025),V(w+.07,.025,.09),.004,ax)
    for a in(-.05,.05):s.cap(METAL,q(a,.05),q(a,h-.04),.008)
    s.cap(BLACK,q(0,.5),q(0,h-.04),.005);up=.34*lift
    for k in range(7):s.box(IRON,q(0,.085+.047*k),V(.105,.0215,.055),.004,ax)
    for k in range(5):s.box(IRON,q(0,.085+.047*(k+7)+up),V(.105,.0215,.055),.004,ax)

@ex
def extrot(t,ar):
    s=S();s.cam(66,13,1.02,(.10,.95,-.34));u=ss(0,1,t);p=Fr(V(0,.955));c=p.bend((0,1.10,0));s.body(p,c,c.bend((0,1.54,0)))
    for i in(0,1):z=1-2*i;s.leg(i,V(-.01,.092,z*.12),XP,rot(XP,UP,-z*10))
    th=math.radians(mix(52,-48,u));D=V(math.cos(th),0,-math.sin(th));N=V(-math.sin(th),0,-math.cos(th));el=V(.035,1.152,.240);g=add(el,mul(D,LF+.076),mul(N,.031));a=s.sh[0];wr=add(el,mul(D,LF))
    s.grab(0,g,D,N,sub(el,mul(add(a,wr),.5)));s.arm(1,V(.03,.92,-.285),V(-1,0,-.3))
    P0=V(.38,1.152,-1.02);d=nrm(sub(P0,g));s.cap(BLACK,add(g,V(0,-.058)),add(g,V(0,.058)),.0135)
    r=add(g,mul(d,.115))
    for y in(-.055,.055):s.cap(METAL,add(g,V(0,y)),r,.0055)
    s.cap(BLACK,r,P0,.0055);s.cyl(IRON,add(P0,V(0,0,-.03)),V(1,0,0),.055,.014,.005);stack(s,V(.38,0,-1.22),V(0,0,1),2.05,u,.15)
    fin(s);a,_,_,uu,_,_=s.ar[0];ou=orth(V(-.35,0,1),uu);s.paint(add(a,mul(uu,.045),mul(ou,.046)),uu,ou,(.075,.040,.050))
    if ar:
        q=[V(.035+.47*math.cos(k),1.33,.24-.47*math.sin(k)) for k in[math.radians(mix(40,-32,j/8)) for j in range(9)]]
        s.tube(RED,q,.011);d=nrm(sub(q[-1],q[-2]));s.G(RED);s.k(q[-1],.036,add(q[-1],mul(d,.075)),.0025,.002)
    return s

@ex
def shoulderpress(t,ar):
    s=S();s.cam(33,8,1.06,(-.10,.88,0));u=ss(0,1,t);p=Fr(V(-.10,.565),nrm(V(1,.02)),UP).bend((0,.955,0),-6);c=p.bend((0,1.10,0),2);up=mix(0,.035,u);s.body(p,c,c.bend((0,1.54,0),3),((0,up),(0,up)));g={}
    for i in(0,1):
        z=1-2*i;s.leg(i,V(.40,.092,z*.17),V(.3,1,z*.12),rot(XP,UP,-z*8));g[i]=V(mix(.055,-.005,u),mix(1.175,1.585,u),z*mix(.385,.275,u));s.grab(i,g[i],V(-.05,1,0),XP,V(mix(.16,.06,u),-1,z*mix(.55,1.5,u)))
        s.cap(BLACK,add(g[i],V(0,0,-z*.060)),add(g[i],V(0,0,z*.062)),.0155);k=V(-.60,1.36,z*.47);e=add(g[i],V(0,0,z*.070));e2=V(e[0],e[1],z*.47)
        s.cap(METAL,e,e2,.015);s.cap(METAL,e2,k,.018);s.cyl(METAL,k,ZP,.042,.026,.006)
    s.box(METAL,V(-.60,1.36,0),V(.022,.022,.45));s.slab(PAD,V(-.02,.445,0),V(.22,.036,.20),.014,.04);b=nrm(V(-.10,1));s.slab(PAD,V(-.285,.83,0),V(.036*8,.034,.17),.014,.04,b,V(1,.10))
    s.box(METAL,V(-.02,.22,0),V(.035,.20,.035));s.box(METAL,V(-.20,.028,0),V(.44,.028,.035));s.box(METAL,V(.20,.028,0),V(.03,.028,.24));s.box(METAL,V(-.40,.66,0),V(.028,.66,.03));s.box(METAL,V(-.40,1.30,0),V(.20,.022,.022))
    stack(s,V(-.66,0,0),V(0,0,1),1.62,u,.16)
    fin(s);s.m('hombro');s.m('triceps')
    if ar:s.arrow(V(.42,1.24,.20),V(.42,1.60,.20))
    return s

def bar(s,c,hl=.62,pr=.115,ez=False,sp=None):
    """Barra a lo largo de Z con un disco por lado; ez = barra Z"""
    q=lambda z,y=0:add(c,V(0,y,z))
    if ez:
        s.tube(METAL,[q(-hl),q(-.27),q(-.20,.022),q(-.075,-.016),q(.075,-.016),q(.20,.022),q(.27),q(hl)],.0125)
    else:s.cap(METAL,q(-hl),q(hl),.0125)
    p=sp or hl-.09
    for z in(-1,1):s.cyl(IRON,q(z*p),ZP,pr,.017,.008);s.cyl(METAL,q(z*(p-.034)),ZP,.026,.012,.004);s.cyl(METAL,q(z*(p+.045)),ZP,.021,.028,.005)
def arc(s,pts,r=.011):
    s.tube(RED,pts,r);d=nrm(sub(pts[-1],pts[-2]));s.G(RED);s.k(pts[-1],.036,add(pts[-1],mul(d,.075)),.0025,.002)

def _curl(t,ar,pron):
    s=S();s.cam(42,8,1.0,(.06,.92,0));u=ss(0,1,t);p=Fr(V(0,.955));c=p.bend((0,1.10,0),-1);s.body(p,c,c.bend((0,1.54,0)))
    f=math.radians(mix(31,122,u) if pron else mix(24,138,u));D=V(math.sin(f),-math.cos(f));N=mul(V(math.cos(f),math.sin(f)),-1 if pron else 1)
    for i in(0,1):
        z=1-2*i;s.leg(i,V(-.01,.092,z*.12),XP,rot(XP,UP,-z*9));el=V(.030,1.150,z*.238);wr=add(el,mul(D,LF));wr=(wr[0],wr[1],z*.225);g=add(wr,mul(D,.076),mul(N,.031));s.grab(i,g,D,N,sub(el,mul(add(s.sh[i],wr),.5)))
    bar(s,V(g[0],g[1],0),.60,.105 if not pron else .095,ez=pron);fin(s);s.m('antebrazo' if pron else 'biceps')
    if ar:arc(s,[V(.10+.40*math.sin(a),1.15-.40*math.cos(a),.72) for a in[math.radians(mix(25,112,j/10)) for j in range(11)]])
    return s
@ex
def barbellcurl(t,ar):return _curl(t,ar,False)
@ex
def reversecurl(t,ar):return _curl(t,ar,True)

@ex
def rdl(t,ar):
    s=S();s.cam(-30,9,.98,(.06,.90,0));u=ss(0,1,t);p=Fr(V(mix(0,-.20,u),mix(.955,.915,u))).bend((0,.955,0),mix(2,64,u));c=p.bend((0,1.10,0),mix(0,5,u));s.body(p,c,c.bend((0,1.54,0),mix(0,-22,u)))
    b=mix(V(.165,.825),V(.150,.475),u)
    for i in(0,1):z=1-2*i;s.leg(i,V(-.01,.092,z*.10),XP,rot(XP,UP,-z*6));q=add(b,V(0,0,z*.250));s.grab(i,q,sub(V(b[0]+.03,b[1]),V(s.sh[i][0],s.sh[i][1])),V(-1,0,0),V(-1,0,z*.35))
    bar(s,b,.80,.185);fin(s);s.m('gluteo');s.m('femoral')
    if ar:s.arrow(V(-.56,1.14,.1),V(-.56,.80,.1))
    return s

@ex
def tpullband(t,ar):
    s=S();s.cam(48,5,1.36,(-.16,1.24,0));u=ss(0,1,t);y=mix(.10,.565,u);x=mix(-.02,-.10,u);p=Fr(V(x-.01,.955+y),V(1,mix(0,-.10,u)),UP);c=p.bend((0,1.10,0),mix(0,-10,u));up=mix(.045,.0,u)
    s.body(p,c,c.bend((0,1.54,0),mix(-8,-4,u)),((0,up),(0,up)));tower(s)
    for i in(0,1):z=1-2*i;s.grab(i,V(0,2.12,z*.275),V(mix(.03,.12,u),1),V(1,mix(0,-.1,u),0),V(mix(.5,.25,u),-.7,z*1))
    h=p.w(0,.925,0);s.leg(1,add(h,V(.02,-.82,-.10)),XP,V(.55,-.83),V(.83,.55));s.leg(0,add(h,V(-.17,-.60,.10)),XP,V(-.35,-.93),V(1,-.35))
    kn=s.lg[0][1];w=add(kn,V(-.055,-.050,0))
    for z in(-.055,.055):s.band(GREEN,[V(0,2.105,.085+z*.25),add(kn,V(.045,.045,z)),add(w,V(0,0,z*.85))],.0085)
    s.band(GREEN,[add(w,V(0,0,-.047)),add(w,V(-.004,-.012,0)),add(w,V(0,0,.047))],.0085);s.cyl(GREEN,V(0,2.12,.085),ZP,.026,.022,.006)
    fin(s)
    for m in('dorsal','biceps'):s.m(m)
    if ar:s.arrow(V(0,1.30,.70),V(0,1.74,.70))
    return s

@ex
def wallhs(t,ar):
    s=S();s.cam(-24,7,1.14,(.06,1.02,0));u=ss(0,1,t);sh=V(mix(-.36,.10,u),.622);ax=mix(.345,.335,u);dx=ax-sh[0];an=V(ax,sh[1]+math.sqrt(1.335**2-dx*dx));Y=nrm(sub(sh,an));X=nrm(V(-Y[1],Y[0]));X=X if X[0]>0 else mul(X,-1)
    p=Fr(add(sh,mul(Y,-.477)),X,Y);c=p.bend((0,1.10,0),0);s.body(p,c,c.bend((0,1.54,0),-8),((0,.02),(0,.02)));k=c.Z[2]
    for i in(0,1):
        z=(1-2*i)*(1 if k>0 else -1);s.arm(i,V(sh[0]+mix(-.05,.03,u),.030,z*.225),V(-1,0,z*.8),V(1,0,z*.12),DN,.06)
        s.leg(i,V(an[0],an[1],z*.075),X,V(.62,.785),V(.785,-.62))
    s.box(WALL,V(.555,1.12,-.10),V(.05,1.12,.62),.004);s.mat(-.80,.44);fin(s);s.m('hombro');s.m('triceps')
    if ar:s.arrow(V(-.42,1.30,.2),V(-.42,1.70,.2))
    return s

@ex
def woodchop(t,ar):
    s=S();s.cam(62,8,1.08,(.16,.98,.26));u=ss(0,1,t);p=Fr(V(-.02,mix(.93,.90,u))).bend((0,.955,0),mix(2,10,u),yaw=mix(16,-16,u));c=p.bend((0,1.10,0),mix(0,10,u),yaw=mix(16,-16,u));s.body(p,c,c.bend((0,1.54,0),mix(0,6,u),yaw=mix(6,-6,u)))
    for i in(0,1):z=1-2*i;s.leg(i,V(-.01,.092,z*.25),V(1,0,z*.35),rot(XP,UP,-z*20))
    a=math.radians(mix(0,1,u));g=mix(mix(V(.36,1.60,.40),V(.60,1.18,.06),min(1,2*u)),V(.38,.80,-.24),max(0,2*u-1));o=mul(add(s.sh[0],s.sh[1]),.5);D=nrm(sub(g,o));P0=V(.62,1.98,1.10);cd=nrm(sub(P0,g));N=orth(ZN,D)
    A=orth(UP,D);N=orth(N,A);s.grab(0,add(g,mul(A,-.036)),D,N,V(-.2,-1,.6));s.grab(1,add(g,mul(A,.036)),D,mul(N,-1),V(-.2,-1,-.6));s.cap(BLACK,add(g,mul(A,-.09)),add(g,mul(A,.09)),.0135)
    r=add(g,mul(cd,.13))
    for y in(-.085,.085):s.cap(METAL,add(g,mul(A,y)),r,.0055)
    s.cap(BLACK,r,P0,.0055);s.cyl(IRON,add(P0,V(0,0,.03)),XP,.055,.014,.005);stack(s,V(.62,0,1.31),ZP,2.12,u,.15)
    fin(s);s.m('oblicuo');s.m('abdomen')
    if ar:arc(s,[mix(V(.62,1.50,-.42),V(.62,.98,-.56),j/8) for j in range(9)])
    return s

@ex
def ohtricepscable(t,ar):
    s=S();s.cam(16,7,1.16,(-.30,1.08,0));u=ss(0,1,t);p=Fr(V(.0,.925)).bend((0,.955,0),12);c=p.bend((0,1.10,0),4);s.body(p,c,c.bend((0,1.54,0),-6),((.02,.03),(.02,.03)))
    s.leg(1,V(.27,.092,-.11),XP,XP);s.leg(0,V(-.30,.135,.11),XP,V(.93,-.36),V(.36,.93));gs=[]
    f=math.radians(mix(164,68,u));D=V(math.cos(f),math.sin(f))
    for i in(0,1):
        z=1-2*i;a=s.sh[i];el=add(a,mul(nrm(V(.34,.92,z*.02)),LU));wr=add(el,mul(nrm(V(D[0],D[1],-z*.42)),LF));wr=(wr[0],wr[1],z*max(.075,abs(wr[2])));Dh=nrm(add(D,V(0,0,-z*.15)));g=add(wr,mul(Dh,.076),mul(orth(V(0,0,-z),Dh),.031));gs.append(g);s.grab(i,g,Dh,V(0,0,-z),sub(el,mul(add(a,wr),.5)))
    P0=V(-1.18,.30,0);m=mul(add(*gs),.5);d=nrm(sub(P0,m));r=add(m,mul(d,.16))
    for i in(0,1):
        k=cross(D,ZP);tip=add(gs[i],mul(nrm(sub(gs[i],r)),.05));s.cap(TOWEL,r,tip,.012);s.cyl(BLACK,tip,sub(gs[i],r),.020,.014,.006)
    s.cap(BLACK,r,P0,.0055);s.cyl(IRON,P0,ZP,.06,.014,.005);s.box(METAL,V(-1.24,.30,0),V(.05,.02,.02));stack(s,V(-1.42,0,0),XP,2.12,u,.15)
    fin(s);s.m('triceps')
    if ar:arc(s,[V(.19+.50*math.cos(a),1.70+.50*math.sin(a),0) for a in[math.radians(mix(140,82,j/8)) for j in range(9)]])
    return s

@ex
def smithincline(t,ar):
    s=S();s.cam(50,10,1.08,(-.22,.96,0));u=ss(0,1,t);a=math.radians(38);Y=V(-math.cos(a),math.sin(a));X=V(math.sin(a),math.cos(a));p=Fr(V(.02,.565),X,Y);c=p.bend((0,1.10,0),-3);s.body(p,c,c.bend((0,1.54,0),10))
    b0=c.w(.152,1.335,0);b=add(b0,V(0,mix(.0,.405,u)))
    for i in(0,1):
        z=1-2*i;s.leg(i,V(.55,.092,z*.23),V(.3,1,z*.15),rot(XP,UP,-z*14));s.grab(i,add(b,V(0,0,z*.36)),V(.0,1),XP,V(mix(.45,.3,u),-1,z*.9))
        s.box(METAL,V(b[0],1.03,z*.66),V(.028,1.03,.028));s.box(METAL,V(b[0],.024,z*.66),V(.40,.024,.03));s.cyl(METAL,V(b[0],b[1],z*.66),UP,.042,.045,.006)
    s.box(METAL,V(b[0],2.05,0),V(.028,.024,.66));bar(s,b,.98,.135,sp=.82)
    s.slab(PAD,p.w(-.160,1.265,0),V(.44,.032,.16),.014,.04,Y,X);s.slab(PAD,V(.16,.405,0),V(.20,.032,.18),.014,.04,nrm(V(1,.10)),UP)
    s.box(METAL,V(.12,.20,0),V(.03,.19,.03));s.cap(METAL,p.w(-.20,1.40,0),V(-.40,.04,0),.024);s.box(METAL,V(-.12,.026,0),V(.42,.024,.032));s.box(METAL,V(-.46,.026,0),V(.03,.024,.24));s.box(METAL,V(.28,.026,0),V(.03,.024,.22))
    fin(s);s.m('pecho_alto');s.m('hombro_ant')
    if ar:s.arrow(V(.10,.96,.30),V(.10,1.32,.30))
    return s

@ex
def pistol(t,ar):
    s=S();s.cam(-14,7,1.0,(.12,.92,0));u=ss(0,1,t);p=Fr(V(mix(.0,-.21,u),mix(.945,.485,u))).bend((0,.955,0),mix(8,40,u));c=p.bend((0,1.10,0),mix(0,8,u));s.body(p,c,c.bend((0,1.54,0),mix(-4,-34,u)))
    s.leg(1,V(-.01,.092,-.07),V(1,0,-.12),XP);h=p.w(0,.925,HP);q=math.radians(mix(-52,-6,u));s.leg(0,add(h,V(.828*math.cos(q),.828*math.sin(q),.10)),UP,V(-math.sin(q)*.95+math.cos(q)*.3,math.cos(q)*.95+math.sin(q)*.3),V(-math.cos(q),-math.sin(q)+.3))
    G=V(.545,mix(1.12,1.00,u))
    s.grab(0,add(G,V(.0,.045,.026)),V(1,-.02,-.25),V(0,0,-1),V(-.2,-1,.6));s.grab(1,add(G,V(.0,-.045,-.026)),V(1,-.02,.25),V(0,0,1),V(-.2,-1,-.6))
    s.box(WOOD,V(.578,1.05,0),V(.034,1.05,.026),.004);s.box(WALL,V(.72,1.05,-.42),V(.10,1.05,.40),.004)
    fin(s);s.m('cuadriceps');s.m('gluteo')
    if ar:s.arrow(V(-.56,1.20,.1),V(-.56,.84,.1))
    return s

@ex
def sideplank(t,ar):
    s=S();s.cam(8,11,.98,(-.03,.46,0));u=ss(0,1,t);Sx=V(.46,.525,0);Y=nrm(mix(V(.80,.60),V(.955,.297),u));p=Fr(add(Sx,mul(Y,-.477)),ZP,Y);c=p.bend((0,1.10,0),0,roll=mix(-14,0,u));q=c.w(0,1.432,0);p.o=add(p.o,sub(Sx,q));c=p.bend((0,1.10,0),0,roll=mix(-14,0,u));s.body(p,c,c.bend((0,1.54,0),0,roll=mix(-6,-3,u)))
    s.leg(1,V(-.845,.062,-.02),ZP,ZP,XP);s.leg(0,V(-.835,.165,.01),ZP,ZP,XP)
    a=s.sh[1];s.arm(1,V(a[0]+.02,.045,a[2]+.245),V(0,-1,-.3),V(0,0,1),V(-1,0,0),.9)
    w=p.w(.045,1.02,.165);s.arm(0,add(w,V(.0,.035,.0)),V(-.1,1,-.55),V(-.75,-.35,.5),V(-.1,-1,-.2),.12)
    s.mat(-1.05,.86,.36,.08);fin(s);s.m('oblicuo')
    if ar:s.arrow(V(-.02,.86,.1),V(-.02,1.14,.1))
    return s

@ex
def glutekick(t,ar):
    """Matrix 'Glúteos': de pie, pecho y antebrazos apoyados, se empuja la placa hacia atrás con la planta"""
    s=S();s.cam(-30,9,1.04,(-.06,.92,-.05));u=ss(0,1,t);H=.075
    p=Fr(V(-.02,.945+H-.01)).bend((0,.955,0),22);c=p.bend((0,1.10,0),7);s.body(p,c,c.bend((0,1.54,0),-20))
    s.leg(1,V(-.02,.092+H,-.075),XP,XP)
    piv=V(-.20,1.50);a=math.radians(mix(13,44,u));k=add(piv,V(-.88*math.sin(a),-.88*math.cos(a)));b=math.radians(mix(4,26,u));Uu=V(math.cos(b),math.sin(b));F=V(Uu[1],-Uu[0]);zf=.105
    s.leg(0,add(k,mul(Uu,.108),mul(F,-.045),V(0,0,zf)),V(1,-.25),F,Uu)
    s.G(PAD);s.r(add(k,V(0,0,zf-.02)),F,Uu,(.125,.014,.085),.010,.03)
    zl=-.33;s.cap(METAL,add(k,mul(Uu,-.03),V(0,0,zf+.02)),add(k,mul(Uu,-.03),V(0,0,zl)),.018);s.cap(METAL,add(k,mul(Uu,-.03),V(0,0,zl)),add(piv,V(0,0,zl)),.022);s.cyl(METAL,add(piv,V(0,0,zl)),ZP,.050,.035,.006);s.cap(METAL,add(piv,V(0,0,zl)),V(-.20,1.50,-.62),.022)
    for i in(0,1):
        z=1-2*i;el=V(.40,1.225,z*.215);wr=add(el,mul(nrm(V(.93,.34,-z*.16)),LF));D=nrm(V(.90,.42,-z*.10));g=add(wr,mul(D,.076),mul(orth(V(0,0,-z),D),.031));s.grab(i,g,D,V(0,0,-z),sub(el,mul(add(s.sh[i],wr),.5)))
        ax=orth(UP,D);s.cap(BLACK,add(g,mul(ax,-.075)),add(g,mul(ax,.075)),.0155);s.slab(PAD,V(.49,1.195,z*.205),V(.135,.024,.060),.012,.03,nrm(V(.93,.34)),V(-.34,.93))
        s.cap(METAL,add(g,mul(ax,-.075)),V(.70,1.16,z*.10),.013);s.cap(METAL,V(.49,1.165,z*.205),V(.70,1.12,z*.06),.015)
    s.slab(PAD,c.w(.158,1.275,0),V(.105,.028,.125),.014,.035,c.Y,c.X);q=c.w(.19,1.265,0);s.cap(METAL,q,V(.70,1.02,0),.020)
    s.tube(METAL,[V(.70,1.18,0),V(.76,1.0,0),V(.78,.60,0),V(.74,.22,0),V(.62,.06,0),V(.30,.040,0)],.030)
    s.slab(IRON,V(-.02,.045,-.02),V(.29,.030,.21),.010,.03);s.box(METAL,V(.05,.022,-.42),V(.03,.022,.24))
    stack(s,V(.05,0,-.64),XP,1.66,u,.19);s.box(METAL,V(-.18,1.50,-.64),V(.10,.03,.03))
    fin(s);s.m('gluteo',only=0);s.m('femoral',.75,only=0)
    if ar:
        arc(s,[add(piv,V(-1.06*math.sin(x),-1.06*math.cos(x),zf)) for x in[math.radians(mix(10,36,j/8)) for j in range(9)]])
    return s
