"""Kit de poses para las figuras 3D de Mi_Entreno.
Ejes: X = hacia donde mira la persona, Y = arriba, Z = su derecha. Medidas en metros (persona de 1,79).
i=0 lado derecho (+Z, el que ve la cámara con yaw pequeño), i=1 lado izquierdo.
"""
import math, os, subprocess, tempfile
AQ=os.path.dirname(os.path.abspath(__file__))
def V(x,y,z=0.):return (float(x),float(y),float(z))
def add(*a):return tuple(sum(k) for k in zip(*a))
def sub(a,b):return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def mul(a,k):return (a[0]*k,a[1]*k,a[2]*k)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def ln(a):return math.sqrt(dot(a,a))
def nrm(a):
    l=ln(a) or 1e-9;return mul(a,1/l)
def orth(a,n):return nrm(sub(a,mul(n,dot(a,n))))
def mix(a,b,t):return a+(b-a)*t if not isinstance(a,tuple) else tuple(x+(y-x)*t for x,y in zip(a,b))
def ss(a,b,t):
    t=min(1,max(0,(t-a)/(b-a)));return t*t*(3-2*t)
def rot(v,ax,deg):
    ax=nrm(ax);c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg));return add(mul(v,c),mul(cross(ax,v),s),mul(ax,dot(ax,v)*(1-c)))
XP,UP,ZP=V(1,0,0),V(0,1,0),V(0,0,1);XN,DN,ZN=V(-1,0,0),V(0,-1,0),V(0,0,-1)

class Fr:
    """Marco: origen en el mundo, ejes X,Y y punto de reposo que cae en ese origen."""
    def __init__(s,o,X=XP,Y=UP,p=V(0,.955,0)):
        s.o=o;s.X=nrm(X);s.Y=orth(Y,s.X);s.Z=cross(s.X,s.Y);s.p=p
    def d(s,x,y,z):return add(mul(s.X,x),mul(s.Y,y),mul(s.Z,z))
    def w(s,x,y,z):return add(s.o,s.d(x-s.p[0],y-s.p[1],z-s.p[2]))
    def bend(s,piv,pitch=0,yaw=0,roll=0):
        """pitch + = flexiona hacia delante; yaw + = gira a su derecha; roll + = se inclina a su derecha"""
        X,Y=s.X,s.Y
        if yaw:X=rot(X,Y,-yaw)
        Z=cross(X,Y)
        if roll:X,Y=rot(X,X,roll),rot(Y,X,roll);Z=cross(X,Y)
        if pitch:X,Y=rot(X,Z,-pitch),rot(Y,Z,-pitch)
        return Fr(s.w(*piv),X,Y,V(*piv))

MATS=[('SKIN',(.945,.715,.570),.05,0),('SHIRT',(.140,.485,.745),.03,0),('SHORT',(.200,.235,.365),.03,0),('SHOE',(.95,.96,.97),.10,0),('HAIR',(.300,.235,.185),.10,1),
 ('SOCK',(.93,.94,.96),.02,0),('BLUE',(.160,.530,.850),.08,0),('DARK',(.13,.10,.10),.25,0),('EYE',(.97,.97,.98),.2,0),('LIP',(.70,.42,.36),.03,0),
 ('METAL',(.68,.70,.73),.35,0),('PAD',(.20,.215,.245),.10,0),('IRON',(.27,.285,.315),.22,0),('MAT',(.285,.545,.610),.03,0),('RED',(.90,.17,.19),.12,0),
 ('GREEN',(.16,.60,.34),.08,0),('PURPLE',(.50,.30,.72),.08,0),('WALL',(.72,.75,.79),.0,0),('WOOD',(.72,.55,.37),.05,2),('TOWEL',(.94,.90,.82),.0,0),('BLACK',(.16,.17,.19),.12,0)]
for i,m in enumerate(MATS):globals()[m[0]]=i
RC=(.86,.13,.16)
f3=lambda v:'%.5f %.5f %.5f'%tuple(v)
SH,HP=.204,.092   # medio ancho de hombros y caderas
LU,LF,LT,LS=.285,.255,.425,.415   # brazo, antebrazo, muslo, pierna

class S:
    def __init__(s):s.o=[];s.g=None;s.fr={};s.sh={};s.pn=[];s.cam(20,8,1,(0,.9,0))
    def cam(s,yaw,pitch,h,t,fov=17):
        """h = media altura visible (m); t = punto al que mira"""
        a,b=math.radians(yaw),math.radians(pitch);D=h/math.tan(math.radians(fov/2))
        s.CAM='C%s %s %.3f'%(f3(add(t,(D*math.cos(b)*math.sin(a),D*math.sin(b),D*math.cos(b)*math.cos(a)))),f3(t),fov);s.yaw=yaw
    def G(s,mat,k=0.,fig=0):s.o.append('G%d %.4f %d'%(mat,k,fig))
    # formas sueltas dentro del grupo abierto
    def c(s,a,ra,b,rb,cut=0):s.o.append('c%d %s %.5f %s %.5f'%(cut,f3(a),ra,f3(b),rb))
    def k(s,a,ra,b,rb,rd=.006,cut=0):s.o.append('k%d %s %.5f %s %.5f %.4f'%(cut,f3(a),ra,f3(b),rb,rd))
    def e(s,c,X,Y,r,cut=0):s.o.append('e%d %s %s %s %s'%(cut,f3(c),f3(X),f3(Y),f3(r)))
    def b(s,c,X,Y,h,rd=.005,cut=0):s.o.append('b%d %s %s %s %s %.4f'%(cut,f3(c),f3(X),f3(Y),f3(h),rd))
    def r(s,c,X,Y,h,rd,rc,cut=0):s.o.append('r%d %s %s %s %s %.4f %.4f'%(cut,f3(c),f3(X),f3(Y),f3(h),rd,rc))
    def y(s,c,ax,r,hl,rd=.004,cut=0):s.o.append('y%d %s %s %.5f %.5f %.4f'%(cut,f3(c),f3(ax),r,hl,rd))
    def F(s,o,X,Y):s.o.append('F%s %s %s'%(f3(o),f3(X),f3(Y)))
    def paint(s,c,X,Y,r,col=RC,st=.93,soft=.16,tg=-1):s.pn.append('P%s %s %s %s %s %.3f %.3f %d'%(f3(c),f3(nrm(X)),f3(orth(Y,nrm(X))),f3(r),f3(col),st,soft,tg))
    # objetos
    def box(s,mat,c,h,rd=.006,X=XP,Y=UP):s.G(mat);X=nrm(X);Y=orth(Y,X);s.b(c,X,Y,h,rd);s.F(c,X,Y)
    def slab(s,mat,c,h,rd=.012,rc=.03,X=XP,Y=UP):s.G(mat);X=nrm(X);s.r(c,X,orth(Y,X),h,rd,rc)
    def cyl(s,mat,c,ax,r,hl,rd=.004):s.G(mat);s.y(c,ax,r,hl,rd)
    def cap(s,mat,a,b,r,rb=None):s.G(mat);s.c(a,r,b,rb or r)
    def tube(s,mat,pts,r):
        s.G(mat,.004)
        for a,b in zip(pts,pts[1:]):s.c(a,r,b,r)
    def mat(s,x0,x1,w=.33,z=0,y=.008):s.slab(MAT,((x0+x1)/2,y,z),((x1-x0)/2,.009,w),.005,.02)
    def dumb(s,c,ax,r=.047,hl=.092,gap=.05):
        ax=nrm(ax);s.cyl(METAL,c,ax,.013,hl,.004)
        for k in(-1,1):s.cyl(IRON,add(c,mul(ax,k*(gap+.022))),ax,r,.022,.009);s.cyl(IRON,add(c,mul(ax,k*(gap+.052))),ax,r*.82,.012,.006)
    def bench(s,c,l,h,w=.15,X=XP):
        X=nrm(X);Z=cross(X,UP);p=lambda a,y,b:add((c[0],0,c[2]),mul(X,a),V(0,y),mul(Z,b))
        s.slab(PAD,p(0,h-.03,0),(l,.032,w),.014,.03,X)
        for a in(-l*.78,l*.78):
            for b in(-w*.72,w*.72):s.box(METAL,p(a,(h-.06)/2,b),(.017,(h-.06)/2,.017),.004,X)
    def band(s,mat,pts,r=.008):s.tube(mat,pts,r)
    def arrow(s,a,b,r=.011):
        d=nrm(sub(b,a));e=sub(b,mul(d,.075));s.cap(RED,a,e,r);s.G(RED);s.k(e,.036,add(e,mul(d,.075)),.0025,.002)
    # ---- cuerpo ----
    def body(s,P,C,H,sh=(V(0,0),V(0,0))):
        """P pelvis, C pecho, H cabeza (Fr). sh: desplazamiento de cada hombro en ejes del pecho (adelante, arriba)"""
        H=Fr(add(H.o,mul(H.Y,-.022)),H.X,H.Y,H.p);s.P,s.C,s.H=P,C,H;w=C.w;q=P.w;A=nrm(add(P.Y,C.Y));AX=orth(add(P.X,C.X),A);mid=mul(add(q(0,1.10,0),w(0,1.10,0)),.5)
        for i in(0,1):z=1-2*i;s.sh[i]=C.w(-.008+sh[i][0],1.432+sh[i][1],z*(SH+(sh[i][2] if len(sh[i])>2 else 0)))
        hn=add(H.w(.004,1.60,0))
        s.G(SKIN,.026,1);s.skin=len(s.o)-1
        s.c(w(-.014,1.44,0),.070,hn,.053);s.c(w(-.01,1.425,-.130),.052,w(-.01,1.425,.130),.052)
        for z in(-1,1):s.c(w(-.028,1.490,z*.030),.036,add(s.sh[0 if z>0 else 1],C.d(-.008,.010,-z*.02)),.030)
        s.e(w(0,1.33,0),C.X,C.Y,(.105,.155,.15))
        s.arms=[]
        # camiseta
        T=[];s.sT=T
        s.G(SHIRT,.05,1);n0=len(s.o)
        s.c(w(-.012,1.415,-.118),.068,w(-.012,1.415,.118),.068)
        s.e(w(0,1.305,0),C.X,C.Y,(.111,.195,.176))
        for z in(-1,1):s.e(w(.060,1.355,z*.070),C.X,C.Y,(.047,.075,.090));s.c(w(-.022,1.478,z*.060),.043,w(-.012,1.440,z*.164),.047);s.e(w(-.035,1.30,z*.098),C.X,C.Y,(.078,.135,.078))
        s.e(add(mid,mul(AX,.004)),AX,A,(.104,.21,.150));s.e(q(-.002,1.0,0),P.X,P.Y,(.106,.11,.150))
        s.c(w(-.03,1.47,-.07),.034,w(-.03,1.47,.07),.034)
        s.e(w(.045,1.535,0),C.X,C.Y,(.095,.105,.082),1)
        for i in(0,1):
            z=1-2*i;s.e(add(s.sh[i],C.d(.0,.012,z*.040)),C.X,rot(C.Y,C.X,z*-14),(.092,.125,.063),1)
    def head(s):
        H=s.H;w=H.w;s.G(SKIN,.020,1)
        s.e(w(-.004,1.700,0),H.X,H.Y,(.094,.100,.080));s.e(w(.026,1.645,0),H.X,H.Y,(.070,.070,.064));s.c(w(.050,1.598,-.022),.028,w(.050,1.598,.022),.028)
        s.c(w(-.006,1.52,0),.053,w(-.004,1.63,0),.056)
        s.c(w(.089,1.685,0),.0075,w(.1055,1.655,0),.0100);s.c(w(.095,1.652,-.009),.0085,w(.095,1.652,.009),.0085)
        s.c(w(.079,1.708,-.034),.011,w(.079,1.708,.034),.011)
        for z in(-1,1):s.G(SKIN,.008,1);s.e(w(-.006,1.670,z*.078),nrm(H.d(1,.25,z*.35)),H.Y,(.019,.031,.010));s.e(w(-.002,1.672,z*.090),H.X,H.Y,(.010,.020,.007),1)
        for z in(-1,1):
            s.G(EYE);s.e(w(.0800,1.684,z*.034),nrm(H.d(1,0,z*.35)),H.Y,(.0104,.0062,.0092))
            s.G(DARK);s.e(w(.0878,1.684,z*.0335),nrm(H.d(1,0,z*.30)),H.Y,(.0050,.0078,.0076))
            s.paint(w(.085,1.7125,z*.035),H.d(0,.16,z),H.Y,(.0205,.0052,.05),(.40,.29,.22),.95,.10,SKIN)
        s.paint(w(.09,1.6215,0),H.Z,H.Y,(.020,.0022,.03),(.78,.53,.42),.8,.12,SKIN)
        s.G(HAIR,.02);s.F(w(-.02,1.70,0),H.X,H.Y)
        s.e(w(-.014,1.720,0),H.X,H.Y,(.101,.092,.087));s.e(w(-.042,1.703,0),H.X,H.Y,(.068,.074,.079));s.e(w(-.005,1.795,-.008),H.X,H.Y,(.066,.022,.050))
        s.e(w(.044,1.785,.010),nrm(H.d(1,.02,0)),H.Y,(.064,.026,.062));s.e(w(.080,1.779,.018),nrm(H.d(1,-.10,0)),H.Y,(.032,.022,.046))
        s.e(w(.112,1.655,0),nrm(H.d(1,.10,0)),nrm(H.d(-.10,1,0)),(.100,.099,.118),1)
        for z in(-1,1):s.e(w(.002,1.652,z*.092),H.X,H.Y,(.026,.040,.030),1)
    def pelvis(s):
        """Pantalón: se llama al final, cuando ya están las dos piernas"""
        q=s.P.w;s.G(SHORT,.045,1)
        s.e(q(-.006,.972,0),s.P.X,s.P.Y,(.114,.098,.158))
        for z in(-1,1):s.e(q(-.052,.925,z*.072),s.P.X,s.P.Y,(.088,.092,.084))
        for i in s.fr:
            h,kn,X,Z=s.fr[i];d=nrm(sub(kn,h));s.k(add(h,mul(d,-.02)),.092,add(h,mul(d,LT*.70)),.086,.010);s.e(add(h,mul(d,.03)),X,d,(.096,.10,.088))
        s.b(q(-.115,1.155,0),s.P.X,s.P.Y,(.185,.115,.3),.004,1)
        for i in s.fr:
            h,kn,X,Z=s.fr[i];d=nrm(sub(kn,h));z=1-2*i;O=mul(Z,z)
            for t in range(9):
                p=add(h,mul(d,-.03+t*.041),mul(O,.094-.0010*t));s.paint(p,d,O,(.034,.05,.0065),(.13,.47,.80),1,.05,SHORT)
    def leg(s,i,ank,pole,foot=XP,up=UP,hip=None):
        """ank tobillo, pole hacia dónde apunta la rodilla, foot dirección de la puntera, up empeine arriba"""
        h=hip or s.P.w(-.004,.925,HP*(1-2*i));d=sub(ank,h);L=ln(d);m=LT+LS-.004
        if L>m:ank=add(h,mul(d,m/L));L=m
        d=nrm(d);a=(LT*LT-LS*LS+L*L)/(2*L);b=math.sqrt(max(0,LT*LT-a*a));N=orth(pole,d);kn=add(h,mul(d,a),mul(N,b))
        t=nrm(sub(kn,h));sd=nrm(sub(ank,kn));Z=nrm(cross(add(orth(pole,t),mul(N,.01)),t));X=cross(t,Z) if 0 else orth(N if b>.02 else pole,t);Z=cross(X,mul(t,-1));Xs=orth(X if dot(X,sd)<.98 else pole,sd)
        s.fr[i]=(h,kn,X,Z);s.__dict__.setdefault('lg',{})[i]=(h,kn,ank,t,sd,X,Xs)
        s.G(SKIN,.030,1);z=1-2*i
        s.c(add(h,mul(t,.17)),.072,add(kn,mul(t,-.03)),.054);s.e(add(h,mul(t,.30),mul(X,.014)),t,X,(.105,.054,.062))
        s.c(add(kn,mul(X,.004)),.052,add(kn,mul(sd,.03),mul(X,.006)),.047)
        s.c(add(kn,mul(sd,.03)),.049,add(ank,mul(sd,-.05)),.034);s.e(add(kn,mul(sd,.125),mul(Xs,-.020)),sd,Xs,(.115,.046,.054))
        s.G(SOCK,.01,1);s.k(add(ank,mul(sd,-.105)),.0415,add(ank,mul(sd,.0)),.0405,.008)
        F=nrm(foot);U=orth(up,F);O=cross(F,U);p=lambda x,y,zz=0:add(ank,mul(F,x),mul(U,y),mul(O,zz))
        s.G(SHOE,.0,1);s.r(p(.050,-.076),F,U,(.138,.0150,.047),.007,.044)
        s.G(SHOE,.030,1);s.c(p(-.032,-.044),.038,p(.085,-.052),.034);s.e(p(.115,-.056),F,U,(.068,.030,.043));s.c(p(-.012,.002),.040,p(-.012,-.04),.044);s.c(p(.0,-.012),.036,p(.075,-.046),.034)
        s.b(p(-.012,.065),F,U,(.2,.045,.2),.002,1);s.b(p(.05,-.122),F,U,(.3,.045,.2),.002,1)
        s.paint(p(-.080,-.018),F,U,(.060,.046,.08),(.14,.50,.84),1,.03,SHOE);s.paint(p(.165,-.060),F,U,(.045,.0045,.09),(.14,.50,.84),1,.05,SHOE)
        for k in range(4):
            s.paint(p(.030+.0215*k,-.006-.009*k),O,nrm(add(F,mul(U,-.5))),(.023,.0036,.05),(.20,.22,.26),.95,.08,SHOE)
    def arm(s,i,wr,pole,D=None,N=None,curl=.12,th=.0):
        """wr muñeca, pole hacia dónde apunta el codo, D dirección de los dedos, N hacia dónde mira la palma"""
        a=s.sh[i];d=sub(wr,a);L=ln(d);m=LU+LF-.003
        if L>m:wr=add(a,mul(d,m/L));L=m
        L=max(L,.09);d=nrm(d);x=(LU*LU-LF*LF+L*L)/(2*L);b=math.sqrt(max(0,LU*LU-x*x));O=orth(pole,d);el=add(a,mul(d,x),mul(O,b))
        u=nrm(sub(el,a));f=nrm(sub(wr,el));B=orth(mul(O,-1),u) if b>.01 else orth(mul(pole,-1),u);D=nrm(D) if D else f;z=1-2*i
        N=orth(N if N else mul(s.C.Z,-z),D);S2=cross(u,B)
        s.__dict__.setdefault('ar',{})[i]=(a,el,wr,u,f,B)
        W=[]
        Cz=mul(s.C.Z,z)
        L0=[]
        def pr(t):L0.append(t)
        # brazo dentro del grupo de piel del torso, para que el hombro se funda
        o0=s.o;s.o=[]
        s.e(add(a,mul(u,.030),mul(Cz,.004)),u,B,(.086,.063,.065));s.c(add(a,mul(u,.03)),.049,add(el,mul(u,-.02)),.039)
        s.e(add(a,mul(u,.165),mul(B,.014)),u,B,(.092,.041,.043));s.e(add(a,mul(u,.150),mul(B,-.016)),u,B,(.108,.040,.046))
        s.c(add(el,mul(u,-.01)),.036,add(el,mul(f,.03)),.038);s.c(add(el,mul(f,.03)),.040,add(wr,mul(f,.0)),.0255);s.e(add(el,mul(f,.075)),f,orth(O,f) if abs(dot(O,f))<.97 else orth(cross(u,s.C.Z),f),(.085,.043,.043))
        ex=s.o;s.o=o0
        j=s.skin+1;s.o[j:j]=ex
        # mano
        T=mul(cross(D,N),z);p=lambda x,y,zz:add(wr,mul(D,x),mul(N,y),mul(T,zz))
        s.G(SKIN,.012,1);s.c(p(-.03,0,0),.0260,p(.012,0,0),.0235);s.b(p(.050,0,.0),D,N,(.043,.0145,.0375),.0140)
        base=[(.033*1-.0055,.004),(.0095,.0),(-.0105,.0),(-.029,.004)];ln3=[(.037,.025,.019),(.041,.028,.020),(.038,.026,.019),(.030,.021,.017)]
        for (zz,bk),sg in zip(base,ln3):
            q=p(.086-bk,-.001,zz);an=0
            for sx,(l,da,r) in enumerate(zip(sg,(78,84,52),(.0100,.0092,.0084))):
                an+=da*curl;dd=add(mul(D,math.cos(math.radians(an))),mul(N,math.sin(math.radians(an))));q2=add(q,mul(dd,l));s.c(q,r,q2,r*.93);q=q2
        c=min(1,max(0,(curl-.25)/.6));t0=p(.018,.004,.028);t1=mix(p(.052,.012,.056),p(.052,.034,.034),c);t2=mix(p(.082,.016,.064),p(.076,.056,.018),c)
        s.c(t0,.0145,t1,.0115);s.c(t1,.0115,t2,.0095)
    def grab(s,i,g,D,N,pole,curl=1.):
        """agarra algo que pasa por g: D dirección muñeca→nudillos, N hacia dónde mira la palma"""
        D=nrm(D);N=orth(N,D);s.arm(i,add(g,mul(D,-.076),mul(N,-.031)),pole,D,N,curl)
    # ---- músculos ----
    def m(s,n,st=.93,only=None):
        C,P=s.C,s.P;f=lambda F,c,r,X=None,Y=None:s.paint(F.w(*c),X or F.X,Y or F.Y,r,RC,st)
        for i in(0,1):
            if only is not None and i!=only:continue
            z=1-2*i
            if n=='pecho':f(C,(.10,1.350,z*.078),(.075,.052,.072))
            if n=='pecho_alto':f(C,(.09,1.385,z*.075),(.075,.034,.070))
            if n=='dorsal':f(C,(-.055,1.275,z*.115),(.085,.120,.062),None,C.d(0,1,z*.28))
            if n=='romboides':f(C,(-.115,1.375,z*.052),(.06,.075,.042),None,C.d(0,1,z*.35))
            if n=='trapecio':f(C,(-.045,1.485,z*.062),(.055,.028,.055))
            if n=='lumbar':f(P,(-.105,1.085,z*.034),(.055,.095,.024))
            if n=='gluteo':f(P,(-.115,.925,z*.074),(.075,.074,.062))
            if n=='gluteo_medio':f(P,(-.045,.985,z*.145),(.065,.055,.05))
            if n=='oblicuo':f(C,(.02,1.135,z*.125),(.07,.075,.045))
            if n in('femoral','cuadriceps','aductor','gemelo','soleo','tibial') and i in s.fr:
                h,kn,ank,t,sd,X,Xs=s.lg[i];Zz=cross(X,mul(t,-1))
                if n=='femoral':s.paint(add(h,mul(t,.245),mul(X,-.078)),t,X,(.125,.042,.050),RC,st)
                if n=='cuadriceps':s.paint(add(h,mul(t,.25),mul(X,.080)),t,X,(.135,.045,.058),RC,st)
                if n=='gemelo':s.paint(add(kn,mul(sd,.125),mul(Xs,-.058)),sd,Xs,(.092,.036,.050),RC,st)
                if n=='soleo':s.paint(add(kn,mul(sd,.235),mul(Xs,-.036)),sd,Xs,(.065,.026,.036),RC,st)
            if n in('biceps','triceps','hombro','hombro_post','hombro_ant','antebrazo') and i in s.ar:
                a,el,wr,u,ff,B=s.ar[i];O=mul(C.Z,z)
                if n=='biceps':s.paint(add(a,mul(u,.165),mul(B,.026)),u,B,(.088,.044,.052),RC,st)
                if n=='triceps':s.paint(add(a,mul(u,.150),mul(B,-.030)),u,B,(.098,.040,.050),RC,st)
                if n=='hombro':s.paint(add(a,mul(u,.030),mul(orth(O,u),.050)) if abs(dot(O,u))<.9 else add(a,mul(u,.03),mul(C.Y,.05)),u,orth(O,u) if abs(dot(O,u))<.9 else C.Y,(.072,.036,.052),RC,st)
                if n=='hombro_post':s.paint(add(a,mul(u,.035),mul(orth(mul(C.X,-1),u),.048)),u,mul(C.X,-1),(.066,.034,.046),RC,st)
                if n=='hombro_ant':s.paint(add(a,mul(u,.035),mul(orth(C.X,u) if abs(dot(C.X,u))<.9 else C.Y,.048)),u,C.X if abs(dot(C.X,u))<.9 else C.Y,(.066,.034,.046),RC,st)
                if n=='antebrazo':s.paint(add(el,mul(ff,.08),mul(orth(B,ff),.030)),ff,B,(.085,.028,.034),RC,st)
        if n=='abdomen':
            a,b=C.w(.105,1.20,0),P.w(.10,1.075,0);s.paint(mul(add(a,b),.5),sub(a,b),C.X,(.125,.045,.060),RC,st)
        if n=='abdomen_bajo':s.paint(P.w(.105,1.05,0),P.Y,P.X,(.075,.045,.055),RC,st)
    def text(s):return '\n'.join([s.CAM]+['M%s %.3f %d'%(f3(m[1]),m[2],m[3]) for m in MATS]+s.o+s.pn)+'\n'
def render(sc,N,ss_=2):
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        open(d+'/s','w').write(sc.text());subprocess.run([AQ+'/g',d+'/s',d+'/o',str(N),str(ss_)],check=True);return Image.open(d+'/o').convert('RGB').copy()
