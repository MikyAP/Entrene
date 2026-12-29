/* Motor de figuras 3D de Mi_Entreno: dibuja por ray marching una escena de formas suaves.
   gcc -O3 -ffast-math -march=native -fopenmp g.c -o g -lm
   ./g escena.txt salida.ppm tamaño [muestras]                                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}V;
#define v3(a,b,c) ((V){a,b,c})
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float k){return v3(a.x*k,a.y*k,a.z*k);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V nrm(V a){return mul(a,1.f/(len(a)+1e-12f));}
static inline V crs(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float mx(float a,float b){return a>b?a:b;}
static inline float mn(float a,float b){return a<b?a:b;}
static inline float cl(float a,float l,float h){return a<l?l:a>h?h:a;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
typedef struct{char t;int cut;V a,b,X,Y,Z,h;float r1,r2,rd,rc,br;V bc;
  /* cono redondeado precalculado */ V ba;float l2,rr,a2,il2;}P;
typedef struct{int mat,fig,n,nc;float k;P*p;V bc;float br;V fo,fx,fy,fz;int hasf;}G;
typedef struct{V col;float spec;int pat;}M;
typedef struct{char t;V c,X,Y,Z,r,col;float s,soft;int tg;}T;
static G g[200];static int ng;static M m[40];static int nm;static T pt[120];static int np;
static V cp,ct;static float fov;
static float sgn(float x){return x<0?-1.f:1.f;}
static float prim(const P*q,V p){switch(q->t){
 case 'c':{V pa=sub(p,q->a);float y=dot(pa,q->ba),z=y-q->l2;V w=sub(mul(pa,q->l2),mul(q->ba,y));float x2=dot(w,w);
   float y2=y*y*q->l2,z2=z*z*q->l2;float k=sgn(q->rr)*q->rr*q->rr*x2;
   if(sgn(z)*q->a2*z2>k)return sqrtf(x2+z2)*q->il2-q->r2;
   if(sgn(y)*q->a2*y2<k)return sqrtf(x2+y2)*q->il2-q->r1;
   return (sqrtf(x2*q->a2*q->il2)+y*q->rr)*q->il2-q->r1;}
 case 'e':{V d=sub(p,q->a);V l=v3(dot(d,q->X),dot(d,q->Y),dot(d,q->Z));V u=v3(l.x/q->h.x,l.y/q->h.y,l.z/q->h.z);float k0=len(u);
   V w=v3(u.x/q->h.x,u.y/q->h.y,u.z/q->h.z);float k1=len(w);if(k0<1e-4f)return -mn(q->h.x,mn(q->h.y,q->h.z));return k0*(k0-1)/k1;}
 case 'b':{V d=sub(p,q->a);V l=v3(fabsf(dot(d,q->X))-q->h.x+q->rd,fabsf(dot(d,q->Y))-q->h.y+q->rd,fabsf(dot(d,q->Z))-q->h.z+q->rd);
   V o=v3(mx(l.x,0),mx(l.y,0),mx(l.z,0));return len(o)+mn(mx(l.x,mx(l.y,l.z)),0)-q->rd;}
 case 'r':{V d=sub(p,q->a);float x=fabsf(dot(d,q->X))-q->h.x+q->rc,z=fabsf(dot(d,q->Z))-q->h.z+q->rc,y=fabsf(dot(d,q->Y))-q->h.y+q->rd;
   float d2=sqrtf(mx(x,0)*mx(x,0)+mx(z,0)*mx(z,0))+mn(mx(x,z),0)-q->rc+q->rd;
   return sqrtf(mx(d2,0)*mx(d2,0)+mx(y,0)*mx(y,0))+mn(mx(d2,y),0)-q->rd;}
 case 'y':{V d=sub(p,q->a);float y=dot(d,q->X);float r=sqrtf(mx(dot(d,d)-y*y,0))-q->r1+q->rd;y=fabsf(y)-q->r2+q->rd;
   return sqrtf(mx(r,0)*mx(r,0)+mx(y,0)*mx(y,0))+mn(mx(r,y),0)-q->rd;}
 case 'k':{/* cono con extremos planos (perneras) */V ba=q->ba;float baba=q->l2;V pa=sub(p,q->a);float papa=dot(pa,pa),paba=dot(pa,ba)/baba;
   float x=sqrtf(mx(papa-paba*paba*baba,0));float ra=q->r1-q->rd,rb=q->r2-q->rd;float cax=mx(0,x-(paba<.5f?ra:rb)),cay=fabsf(paba-.5f)-.5f+q->rd/sqrtf(baba);
   float rba=rb-ra,k=rba*rba+baba,f=cl((rba*(x-ra)+paba*baba)/k,0,1),cbx=x-ra-f*rba,cby=paba-f;float s=(cbx<0&&cay<0)?-1.f:1.f;
   return s*sqrtf(mn(cax*cax+cay*cay*baba,cbx*cbx+cby*cby*baba))-q->rd;}
 }return 1e9f;}
static float grp(const G*q,V p){float d=1e9f;for(int i=0;i<q->n;i++){const P*a=&q->p[i];float bd=len(sub(p,a->bc))-a->br;if(bd>=d+q->k)continue;
   float e=prim(a,p);if(q->k>0&&d<1e8f){float h=mx(q->k-fabsf(d-e),0)/q->k;d=mn(d,e)-h*h*q->k*.25f;}else d=mn(d,e);}
  for(int i=q->n;i<q->n+q->nc;i++){const P*a=&q->p[i];float e=-prim(a,p);float k=.012f;float h=mx(k-fabsf(d-e),0)/k;d=mx(d,e)+h*h*k*.25f;}
  return d;}
static float map(V p,int*id){float d=1e9f;int b=-1;for(int i=0;i<ng;i++){float bd=len(sub(p,g[i].bc))-g[i].br;if(bd>=d)continue;float e=grp(&g[i],p);if(e<d){d=e;b=i;}}if(id)*id=b;return d;}
/* map solo con los grupos cercanos a un rayo */
typedef struct{int n,i[200];}LS;
static void pick(LS*l,V o,V d,float m){l->n=0;for(int i=0;i<ng;i++){V c=sub(g[i].bc,o);float b=dot(c,d),R=g[i].br+m;if(b<-R)continue;if(dot(c,c)-b*b<R*R)l->i[l->n++]=i;}}
static float mapl(const LS*l,V p,int*id){float d=1e9f;int b=-1;for(int k=0;k<l->n;k++){int i=l->i[k];float bd=len(sub(p,g[i].bc))-g[i].br;if(bd>=d)continue;float e=grp(&g[i],p);if(e<d){d=e;b=i;}}if(id)*id=b;return d;}
static V nor(V p){const float e=.0009f;V n=v3(0,0,0);static const float s[4][3]={{1,-1,-1},{-1,-1,1},{-1,1,-1},{1,1,1}};
  for(int i=0;i<4;i++){V k=v3(s[i][0],s[i][1],s[i][2]);n=add(n,mul(k,map(add(p,mul(k,e)),0)));}return nrm(n);}
static float shd(V p,V l,float w){LS q;pick(&q,p,l,w*1.6f);if(!q.n)return 1;float r=1,t=.012f;for(int i=0;i<70&&t<3.2f;i++){float h=mapl(&q,add(p,mul(l,t)),0);r=mn(r,.5f+.5f*h/(w*t));if(r<=0)break;t+=cl(h,.006f,.16f);}
  r=cl(r,0,1);return r*r*(3-2*r);}
static float aoc(V p,V n){float o=0,s=1;for(int i=1;i<6;i++){float h=.012f+.034f*i;o+=(h-map(add(p,mul(n,h)),0))*s;s*=.8f;}return cl(1-1.9f*o,0,1);}
static float aog(V p){if(map(p,0)>.45f)return 1;float o=0,s=1;for(int i=1;i<6;i++){float h=.03f*i;o+=mx(0,h-map(add(p,v3(0,h,0)),0))*s;s*=.8f;}return cl(1-1.7f*o,0,1);}
static V rd3(char**s){V a;a.x=strtof(*s,s);a.y=strtof(*s,s);a.z=strtof(*s,s);return a;}
static void load(const char*f){FILE*h=fopen(f,"r");char L[1024];static P pool[6000];int pc=0;G*c=0;
  while(fgets(L,1024,h)){char*s=L+1;char t=L[0];
   if(t=='C'){cp=rd3(&s);ct=rd3(&s);fov=strtof(s,&s);}
   else if(t=='M'){m[nm].col=rd3(&s);m[nm].spec=strtof(s,&s);m[nm].pat=strtol(s,&s,10);nm++;}
   else if(t=='G'){c=&g[ng++];c->mat=strtol(s,&s,10);c->k=strtof(s,&s);c->fig=strtol(s,&s,10);c->p=&pool[pc];}
   else if(t=='F'){c->fo=rd3(&s);c->fx=rd3(&s);c->fy=rd3(&s);c->fz=crs(c->fx,c->fy);c->hasf=1;}
   else if(t=='P'){T*q=&pt[np++];q->c=rd3(&s);q->X=rd3(&s);q->Y=rd3(&s);q->Z=crs(q->X,q->Y);q->r=rd3(&s);q->col=rd3(&s);q->s=strtof(s,&s);q->soft=strtof(s,&s);q->tg=strtol(s,&s,10);}
   else if(strchr("cebryk",t)){P*q=&pool[pc++];q->t=t;q->cut=strtol(s,&s,10);
     if(t=='c'||t=='k'){q->a=rd3(&s);q->r1=strtof(s,&s);q->b=rd3(&s);q->r2=strtof(s,&s);if(t=='k')q->rd=strtof(s,&s);q->ba=sub(q->b,q->a);q->l2=dot(q->ba,q->ba)+1e-9f;q->rr=q->r1-q->r2;q->a2=q->l2-q->rr*q->rr;q->il2=1/q->l2;
       q->bc=mul(add(q->a,q->b),.5f);q->br=.5f*sqrtf(q->l2)+mx(q->r1,q->r2);if(t=='c'&&q->a2<=1e-7f){q->t='e';float r=q->r1>q->r2?q->r1:q->r2;q->a=q->r1>q->r2?q->a:q->b;q->h=v3(r,r,r);q->X=v3(1,0,0);q->Y=v3(0,1,0);q->Z=v3(0,0,1);q->bc=q->a;q->br=r;}}
     else if(t=='y'){q->a=rd3(&s);q->X=nrm(rd3(&s));q->r1=strtof(s,&s);q->r2=strtof(s,&s);q->rd=strtof(s,&s);q->bc=q->a;q->br=sqrtf(q->r1*q->r1+q->r2*q->r2);}
     else{q->a=rd3(&s);q->X=rd3(&s);q->Y=rd3(&s);q->Z=crs(q->X,q->Y);q->h=rd3(&s);if(t!='e')q->rd=strtof(s,&s);if(t=='r')q->rc=strtof(s,&s);q->bc=q->a;q->br=t=='e'?mx(q->h.x,mx(q->h.y,q->h.z)):len(q->h);}
     if(q->cut)c->nc++;else c->n++;}
  }fclose(h);
  for(int i=0;i<ng;i++){V lo=v3(1e9,1e9,1e9),hi=v3(-1e9,-1e9,-1e9);G*q=&g[i];for(int j=0;j<q->n;j++){P*a=&q->p[j];lo.x=mn(lo.x,a->bc.x-a->br);lo.y=mn(lo.y,a->bc.y-a->br);lo.z=mn(lo.z,a->bc.z-a->br);hi.x=mx(hi.x,a->bc.x+a->br);hi.y=mx(hi.y,a->bc.y+a->br);hi.z=mx(hi.z,a->bc.z+a->br);}
   q->bc=mul(add(lo,hi),.5f);float r=0;for(int j=0;j<q->n;j++)r=mx(r,len(sub(q->p[j].bc,q->bc))+q->p[j].br);q->br=r+q->k*.3f;}}
static V lin(V c){return v3(powf(c.x,2.2f),powf(c.y,2.2f),powf(c.z,2.2f));}
static float tone(float x){x=mx(x,0);x=x<.6f?x:.6f+.4f*(1-expf(-(x-.6f)/.4f));return powf(x,1/2.2f);}
static V L,Lf,Rt,Up,Fw;
static V bg(float u,float v){float r=sqrtf((u-.02f)*(u-.02f)+(v+.02f)*(v+.02f)*1.05f)*2;float k=1-ss(0,1.25f,r);return v3((203+37*k)/255,(222+24*k)/255,(237+13*k)/255);}
static V shade(V o,V d,float u,float v){float t=0,tg=d.y<-1e-4f?-o.y/d.y:1e9f;float t0=1e9f,t1=0;
  for(int i=0;i<ng;i++){V c=sub(g[i].bc,o);float b=dot(c,d),h=g[i].br*g[i].br-(dot(c,c)-b*b);if(h<0)continue;h=sqrtf(h);t0=mn(t0,b-h);t1=mx(t1,b+h);}
  t1=mn(t1,tg);int id=-1,hit=0;V p;LS q0;pick(&q0,o,d,.001f);if(t0<t1){t=mx(t0,0);for(int i=0;i<150&&t<t1;i++){p=add(o,mul(d,t));float h=mapl(&q0,p,&id);if(h<.00045f){hit=1;break;}t+=h*.92f;}}
  V B=bg(u,v);
  if(!hit){if(tg>1e8f)return B;p=add(o,mul(d,tg));float R=sqrtf(p.x*p.x+p.z*p.z);if(R>3.5f)return B;float s=shd(add(p,v3(0,.002f,0)),L,.10f),a=aog(p);
    float k=(1-s)*.50f*cl(1.35f-R*.38f,0,1)+(1-a)*.42f;k=mn(k,.72f);V c=v3(.33f,.41f,.52f);return add(mul(B,1-k),mul(c,k));}
  V n=nor(p);G*q=&g[id];M*a=&m[q->mat];V c=a->col;float sp=a->spec;
  if(a->pat==1&&q->hasf){V l=sub(p,q->fo);float x=dot(l,q->fx),y=dot(l,q->fy),z=dot(l,q->fz);float an=atan2f(z,x*.55f+.03f);float w=sinf(an*17+y*26)+.6f*sinf(an*31-y*15+1.3f);float f=.5f+.25f*w;c=mul(c,.80f+.42f*f);n=nrm(add(n,mul(q->fz,.10f*cosf(an*17+y*26))));}
  if(a->pat==2&&q->hasf){V l=sub(p,q->fo);float x=dot(l,q->fx),y=dot(l,q->fy);float w=sinf(x*60+2.2f*sinf(y*2.2f));c=mul(c,.92f+.09f*w);}
  if(q->fig)for(int i=0;i<np;i++){T*r=&pt[i];if(r->tg>=0&&r->tg!=q->mat)continue;V l=sub(p,r->c);V e=v3(dot(l,r->X)/r->r.x,dot(l,r->Y)/r->r.y,dot(l,r->Z)/r->r.z);float h=len(e);if(h>1)continue;
     float w=(1-ss(1-r->soft,1,h))*r->s;V cc=r->col;if(r->soft>.12f){float st=sinf(e.z*15+1.5f*sinf(e.x*2));cc=mul(cc,1+.10f*st);n=nrm(add(n,mul(nrm(add(add(mul(r->X,e.x/r->r.x),mul(r->Y,e.y/r->r.y)),mul(r->Z,e.z/r->r.z))),.20f*ss(.55f,1,h)*(1-ss(.93f,1,h)))));}
     c=add(mul(c,1-w),mul(cc,w));}
  c=lin(c);float nl=mx(dot(n,L),0);float s=nl>0?shd(add(p,mul(n,.004f)),L,.07f):0;float ao=aoc(p,n);float hm=.5f+.5f*n.y;
  V amb=v3(.40f+.24f*hm,.42f+.25f*hm,.47f+.26f*hm);float fl=mx(dot(n,Lf),0)*.20f;float ky=nl*s*.90f;
  V li=v3(amb.x*ao+ky*1.04f+fl*ao,amb.y*ao+ky+fl*ao,amb.z*ao+ky*.94f+fl*ao);
  V H=nrm(sub(L,d));float sq=powf(mx(dot(n,H),0),38)*s*sp;float fr=powf(1-mx(-dot(n,d),0),3)*.16f*ao;
  V o2=v3(c.x*li.x+sq+fr*(.3f+c.x),c.y*li.y+sq+fr*(.33f+c.y),c.z*li.z+sq+fr*(.38f+c.z));
  return v3(tone(o2.x),tone(o2.y),tone(o2.z));}
int main(int ac,char**av){load(av[1]);int N=atoi(av[3]),S=ac>4?atoi(av[4]):2;Fw=nrm(sub(ct,cp));Rt=nrm(crs(Fw,v3(0,1,0)));Up=crs(Rt,Fw);
  V bk=nrm(v3(-Fw.x,0,-Fw.z));L=nrm(add(add(mul(Rt,.44f),v3(0,1.35f,0)),mul(bk,.60f)));Lf=nrm(add(add(mul(Rt,-.7f),v3(0,.25f,0)),mul(bk,.7f)));
  unsigned char*o=malloc(N*N*3);float f=tanf(fov*.5f*3.14159265f/180)*2;
  V*b=malloc(sizeof(V)*N*N);
  /* 1.ª pasada: una muestra por píxel; 2.ª: S×S muestras solo donde hay bordes */
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){float u=(x+.5f)/N-.5f,v=.5f-(y+.5f)/N;b[y*N+x]=shade(cp,nrm(add(Fw,add(mul(Rt,u*f),mul(Up,v*f)))),u,v);}
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){V a=b[y*N+x];float e=0;for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=N||Y>=N)continue;V q=sub(b[Y*N+X],a);e=mx(e,mx(fabsf(q.x),mx(fabsf(q.y),fabsf(q.z))));}
    if(S>1&&e>.022f){a=v3(0,0,0);for(int j=0;j<S;j++)for(int i=0;i<S;i++){float u=(x+(i+.5f)/S)/N-.5f,v=.5f-(y+(j+.5f)/S)/N;a=add(a,shade(cp,nrm(add(Fw,add(mul(Rt,u*f),mul(Up,v*f)))),u,v));}a=mul(a,1.f/(S*S));}
    a=mul(a,255);unsigned char*q=o+(y*N+x)*3;q[0]=cl(a.x+.5f,0,255);q[1]=cl(a.y+.5f,0,255);q[2]=cl(a.z+.5f,0,255);}
  FILE*h=fopen(av[2],"wb");fprintf(h,"P6 %d %d 255\n",N,N);fwrite(o,1,N*N*3,h);fclose(h);return 0;}
