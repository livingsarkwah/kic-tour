// path-traced irradiance baker: bake scene.bin lux.bin out.bin spp bounces
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V norm(V a){return mul(a,1.f/sqrtf(dot(a,a)));}
typedef struct{V p,e1,e2,n;int m;}T;          // triangle
typedef struct{V alb,em;float opac;}M;         // opac<1: stochastic pass-through
typedef struct{V lo,hi;int l,c;}N;             // l<0 leaf => first tri -l-1, c count ; else children l,l+1
T*t;M*m;N*bn;int nt,nm,nn;V SUN,SUNC,SKYZ,SKYH,GND;
static V *cen;static int*idx;
static inline float ax(V a,int k){return k==0?a.x:k==1?a.y:a.z;}
static void grow(V*lo,V*hi,V p){lo->x=fminf(lo->x,p.x);lo->y=fminf(lo->y,p.y);lo->z=fminf(lo->z,p.z);hi->x=fmaxf(hi->x,p.x);hi->y=fmaxf(hi->y,p.y);hi->z=fmaxf(hi->z,p.z);}
static float area(V lo,V hi){V d=sub(hi,lo);return d.x*d.y+d.y*d.z+d.z*d.x;}
static void tb(int i,V*lo,V*hi){T*q=t+i;grow(lo,hi,q->p);grow(lo,hi,add(q->p,q->e1));grow(lo,hi,add(q->p,q->e2));}
static void build(int node,int a,int n){
  V lo=v(1e9,1e9,1e9),hi=v(-1e9,-1e9,-1e9),cl=lo,ch=hi;
  for(int i=a;i<a+n;i++){tb(idx[i],&lo,&hi);grow(&cl,&ch,cen[idx[i]]);}
  bn[node].lo=lo;bn[node].hi=hi;
  if(n<=3){bn[node].l=-a-1;bn[node].c=n;return;}
  float best=1e30;int bk=-1,bs=0;enum{B=16};
  for(int k=0;k<3;k++){float c0=ax(cl,k),c1=ax(ch,k);if(c1-c0<1e-5)continue;
    V bl[B],bh[B];int bc[B]={0};for(int i=0;i<B;i++){bl[i]=v(1e9,1e9,1e9);bh[i]=v(-1e9,-1e9,-1e9);}
    for(int i=a;i<a+n;i++){int b=(int)((ax(cen[idx[i]],k)-c0)/(c1-c0)*B);if(b>=B)b=B-1;bc[b]++;tb(idx[i],&bl[b],&bh[b]);}
    float ra[B];int rc[B];V l=v(1e9,1e9,1e9),h=v(-1e9,-1e9,-1e9);int c=0;
    for(int i=B-1;i>0;i--){if(bc[i]){grow(&l,&h,bl[i]);grow(&l,&h,bh[i]);}c+=bc[i];ra[i]=c?area(l,h):0;rc[i]=c;}
    l=v(1e9,1e9,1e9);h=v(-1e9,-1e9,-1e9);c=0;
    for(int i=0;i<B-1;i++){if(bc[i]){grow(&l,&h,bl[i]);grow(&l,&h,bh[i]);}c+=bc[i];if(!c||!rc[i+1])continue;float co=c*area(l,h)+rc[i+1]*ra[i+1];if(co<best){best=co;bk=k;bs=i;}}
  }
  int mid;
  if(bk<0)mid=a+n/2;else{float c0=ax(cl,bk),c1=ax(ch,bk);int i=a,j=a+n-1;
    while(i<=j){int b=(int)((ax(cen[idx[i]],bk)-c0)/(c1-c0)*B);if(b>=B)b=B-1;if(b<=bs)i++;else{int q=idx[i];idx[i]=idx[j];idx[j]=q;j--;}}mid=i;if(mid==a||mid==a+n)mid=a+n/2;}
  int l=nn;nn+=2;bn[node].l=l;bn[node].c=0;build(l,a,mid-a);build(l+1,mid,a+n-mid);}
static inline uint32_t rnd(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;return *s=x;}
static inline float rf(uint32_t*s){return (rnd(s)>>8)*(1.f/16777216.f);}
static inline int boxhit(const N*b,V o,V id,float tm,float*tn){
  float x0=(b->lo.x-o.x)*id.x,x1=(b->hi.x-o.x)*id.x,y0=(b->lo.y-o.y)*id.y,y1=(b->hi.y-o.y)*id.y,z0=(b->lo.z-o.z)*id.z,z1=(b->hi.z-o.z)*id.z;
  float a=fmaxf(fmaxf(fminf(x0,x1),fminf(y0,y1)),fmaxf(fminf(z0,z1),0.f)),c=fminf(fminf(fmaxf(x0,x1),fmaxf(y0,y1)),fminf(fmaxf(z0,z1),tm));*tn=a;return a<=c;}
static int hit(V o,V d,float tmax,int any,uint32_t*s,float*ht){
  V id=v(1.f/(fabsf(d.x)<1e-9f?1e-9f:d.x),1.f/(fabsf(d.y)<1e-9f?1e-9f:d.y),1.f/(fabsf(d.z)<1e-9f?1e-9f:d.z));
  int st[64],sp=0,best=-1;st[sp++]=0;float tn;
  while(sp){const N*b=bn+st[--sp];if(!boxhit(b,o,id,tmax,&tn))continue;
    if(b->l<0){int a=-b->l-1;for(int i=a;i<a+b->c;i++){const T*q=t+i;V h=cross(d,q->e2);float det=dot(q->e1,h);if(fabsf(det)<1e-9f)continue;float f=1.f/det;V S=sub(o,q->p);float u=f*dot(S,h);if(u<0||u>1)continue;V Q=cross(S,q->e1);float w=f*dot(d,Q);if(w<0||u+w>1)continue;float tt=f*dot(q->e2,Q);if(tt<1e-4f||tt>=tmax)continue;
        if(m[q->m].opac<1&&rf(s)>m[q->m].opac)continue;
        tmax=tt;best=i;if(any){*ht=tt;return i;}}}
    else{float a,c;int l=b->l;int ha=boxhit(bn+l,o,id,tmax,&a),hc=boxhit(bn+l+1,o,id,tmax,&c);
      if(ha&&hc){if(a<c){st[sp++]=l+1;st[sp++]=l;}else{st[sp++]=l;st[sp++]=l+1;}}else if(ha)st[sp++]=l;else if(hc)st[sp++]=l+1;}
  }*ht=tmax;return best;}
static V sky(V d){if(d.y<0)return GND;float k=powf(1-d.y,3);V c=add(mul(SKYZ,1-k),mul(SKYH,k));float g=fmaxf(0,dot(d,SUN));return add(c,mul(SUNC,.045f*g*g*g*g*g*g));}
static V cosd(V n,float a,float b){float r=sqrtf(a),p=6.2831853f*b;V u=fabsf(n.y)<.9f?norm(cross(v(0,1,0),n)):v(1,0,0);V w=cross(n,u);return norm(add(add(mul(u,r*cosf(p)),mul(w,r*sinf(p))),mul(n,sqrtf(fmaxf(0,1-a)))));}
static V sunl(V p,V n,uint32_t*s,float*vis){float c=dot(n,SUN);*vis=0;if(c<=0)return v(0,0,0);V d=norm(add(SUN,mul(v(rf(s)-.5f,rf(s)-.5f,rf(s)-.5f),.018f)));float h;if(hit(p,d,1e6,1,s,&h)>=0)return v(0,0,0);*vis=1;return mul(SUNC,c);}
float*L;int nl,spp,bounces;float*O;static int next=0;static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER;
static void*work(void*_){for(;;){pthread_mutex_lock(&mu);int a=next;next+=2048;pthread_mutex_unlock(&mu);if(a>=nl)return 0;int e=a+2048>nl?nl:a+2048;
  for(int i=a;i<e;i++){float*l=L+i*7;uint32_t s=(i+1)*2654435761u;for(int k=0;k<4;k++)rnd(&s);V n=v(l[3],l[4],l[5]);V P=v(l[0],l[1],l[2]);float J=l[6];V tu=fabsf(n.y)<.9f?norm(cross(v(0,1,0),n)):v(1,0,0),tw=cross(n,tu);V acc=v(0,0,0);float bad=0,sv=0;int g=(int)sqrtf(spp);int ns=g*g;
    for(int k=0;k<ns;k++){V p=add(add(P,mul(n,.004f)),add(mul(tu,(rf(&s)-.5f)*J),mul(tw,(rf(&s)-.5f)*J)));float vis;acc=add(acc,mul(sunl(p,n,&s,&vis),1));sv+=vis;
      V d=cosd(n,(k%g+rf(&s))/g,(k/g+rf(&s))/g);V th=v(1,1,1);V a0=acc;acc=v(0,0,0);
      for(int b=0;b<=bounces;b++){float h;int q=hit(p,d,1e6,0,&s,&h);if(q<0){acc=add(acc,had(th,mul(sky(d),3.14159f)));break;}
        T*Q=t+q;M*mt=m+Q->m;V nn=Q->n;int back=dot(nn,d)>0;if(back){nn=mul(nn,-1);if(b==0)bad+=1;}
        acc=add(acc,had(th,mul(mt->em,back?0:3.14159f)));
        th=had(th,mt->alb);p=add(add(p,mul(d,h)),mul(nn,.004f));acc=add(acc,had(th,sunl(p,nn,&s,&vis)));
        if(b>1){float r=fmaxf(th.x,fmaxf(th.y,th.z));if(r<.05f||rf(&s)>r)break;th=mul(th,1/r);}
        d=cosd(nn,rf(&s),rf(&s));}
      float mx=fmaxf(acc.x,fmaxf(acc.y,acc.z));if(mx>9.f)acc=mul(acc,9.f/mx);acc=add(a0,acc);}
    float*o=O+i*5;o[0]=acc.x/ns;o[1]=acc.y/ns;o[2]=acc.z/ns;o[3]=bad/ns;o[4]=sv/ns;}
  if((a/2048)%200==0){fprintf(stderr,"%.0f%% ",100.*a/nl);}}}
int main(int c,char**a){FILE*f=fopen(a[1],"rb");float hd[15];if(fread(hd,4,15,f)!=15)return 1;SUN=norm(v(hd[0],hd[1],hd[2]));SUNC=v(hd[3],hd[4],hd[5]);SKYZ=v(hd[6],hd[7],hd[8]);SKYH=v(hd[9],hd[10],hd[11]);GND=v(hd[12],hd[13],hd[14]);
  if(fread(&nm,4,1,f)!=1||fread(&nt,4,1,f)!=1)return 1;m=malloc(sizeof(M)*nm);if(fread(m,sizeof(M),nm,f)!=(size_t)nm)return 1;t=malloc(sizeof(T)*nt);cen=malloc(sizeof(V)*nt);idx=malloc(4*nt);
  for(int i=0;i<nt;i++){float q[9];int k;if(fread(q,4,9,f)!=9||fread(&k,4,1,f)!=1)return 1;V p=v(q[0],q[1],q[2]),b=v(q[3],q[4],q[5]),d=v(q[6],q[7],q[8]);t[i].p=p;t[i].e1=sub(b,p);t[i].e2=sub(d,p);V n=cross(t[i].e1,t[i].e2);float l=sqrtf(dot(n,n));t[i].n=l>1e-12f?mul(n,1/l):v(0,1,0);t[i].m=k;cen[i]=mul(add(p,add(b,d)),1.f/3);idx[i]=i;}fclose(f);
  bn=malloc(sizeof(N)*2*nt+64);nn=1;build(0,0,nt);T*q=malloc(sizeof(T)*nt);for(int i=0;i<nt;i++)q[i]=t[idx[i]];t=q;
  f=fopen(a[2],"rb");if(fread(&nl,4,1,f)!=1)return 1;L=malloc(28l*nl);if(fread(L,28,nl,f)!=(size_t)nl)return 1;fclose(f);spp=atoi(a[4]);bounces=atoi(a[5]);O=calloc(nl,20);fprintf(stderr,"%d tris %d luxels %d nodes\n",nt,nl,nn);
  pthread_t th[2];for(int i=0;i<2;i++)pthread_create(th+i,0,work,0);for(int i=0;i<2;i++)pthread_join(th[i],0);
  f=fopen(a[3],"wb");fwrite(O,20,nl,f);fclose(f);fprintf(stderr,"done\n");}
