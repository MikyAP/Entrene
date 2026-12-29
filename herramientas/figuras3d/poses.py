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
