import numpy as np, math, struct, mapbox_earcut as ec
from shapely.geometry import Polygon
MATS={}      # name -> dict
POLYS=[]     # dict(mat,P(3d outer),holes,uv fn,zone)
NAV=[]       # ax,az,bx,bz,ylo,yhi
WALK=[]      # triangles for floor height
Z=dict(zone='out')
def mat(n,tex=None,col=(1,1,1),size=(1,1),gloss=0,em=0,alpha=0,alb=None,rough=None,env=None,mirror=0,noocc=0):
    MATS[n]=dict(tex=tex,col=col,size=size,gloss=gloss,em=em,alpha=alpha,alb=alb,mirror=mirror,noocc=noocc)
def V(*a):return np.array(a,float)
def nrm(a):return a/np.linalg.norm(a)
def poly(P,m,holes=(),fit=None,uvo=None,walk=False,dens=None,ud=None,nolm=False,flipu=False):
    """planar polygon, CCW seen from the front. fit=(u0,v0,u1,v1) stretches texture over the bbox"""
    P=np.array(P,float);n=np.zeros(3)
    for i in range(len(P)):n+=np.cross(P[i],P[(i+1)%len(P)])
    l=np.linalg.norm(n)
    if l<1e-7:return
    n/=l
    if ud is not None:u=nrm(np.array(ud,float))
    elif abs(n[1])>.99:u=V(1,0,0)
    else:u=nrm(np.cross(V(0,1,0),n))
    v=np.cross(n,u)
    POLYS.append(dict(m=m,P=P,H=[np.array(h,float) for h in holes],n=n,u=u,v=v,fit=fit,uvo=uvo,zone=Z['zone'],dens=dens,nolm=nolm,flipu=flipu))
    if walk:WALK.append((len(POLYS)-1))
def quad(a,b,c,d,m,**k):poly([a,b,c,d],m,**k)
def hpoly(pts,y,m,up=True,holes=(),**k):
    """horizontal polygon from xz points"""
    a=Polygon([(p[0],p[1]) for p in pts]);ccw=a.exterior.is_ccw
    # CCW in (x,z) looks clockwise from above (+y) => normal down
    pts=[tuple(p) for p in pts];
    if ccw==up:pts=pts[::-1]
    H=[[ (p[0],y,p[1]) for p in h] for h in holes]
    poly([(p[0],y,p[1]) for p in pts],m,holes=H,**k)
def box(c,s,m,rot=0,nav=False,faces='xXyYzZ',mt=None,**k):
    """centre-bottom c, size s, rot about y"""
    x,y,z=c;w,h,d=s;co,si=math.cos(rot),math.sin(rot)
    def p(a,b,e):return (x+a*co+e*si,y+b,z-a*si+e*co)
    X,D=w/2,d/2
    if 'Z' in faces:quad(p(-X,0,D),p(X,0,D),p(X,h,D),p(-X,h,D),m,**k)
    if 'z' in faces:quad(p(X,0,-D),p(-X,0,-D),p(-X,h,-D),p(X,h,-D),m,**k)
    if 'X' in faces:quad(p(X,0,D),p(X,0,-D),p(X,h,-D),p(X,h,D),m,**k)
    if 'x' in faces:quad(p(-X,0,-D),p(-X,0,D),p(-X,h,D),p(-X,h,-D),m,**k)
    if 'Y' in faces:quad(p(-X,h,D),p(X,h,D),p(X,h,-D),p(-X,h,-D),mt or m,**k)
    if 'y' in faces:quad(p(-X,0,-D),p(X,0,-D),p(X,0,D),p(-X,0,D),m,**k)
    if nav:
        q=[p(-X,0,-D),p(X,0,-D),p(X,0,D),p(-X,0,D)]
        for i in range(4):a,b=q[i],q[(i+1)%4];NAV.append((a[0],a[2],b[0],b[2],y,y+h))
def beam(a,b,w,h,m,**k):
    """box beam from a to b (3d, top centre line), width w, height h, may slope"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);hd=nrm(V(d[0],0,d[2])) if abs(d[0])+abs(d[2])>1e-6 else V(1,0,0)
    s=V(-hd[2],0,hd[0])*w/2;dn=V(0,-h,0)
    if abs(d[0])+abs(d[2])<1e-6: # vertical post
        lo,hi=(a,b) if a[1]<b[1] else (b,a);box((lo[0],lo[1],lo[2]),(w,hi[1]-lo[1],h),m,**k);return
    A,B=a-s,b-s;C,D=b+s,a+s   # s is right-hand side
    quad(D,C,B,A,m,**k) ;quad(A+dn,B+dn,C+dn,D+dn,m,**k)
    quad(D+dn,C+dn,C,D,m,**k);quad(B+dn,A+dn,A,B,m,**k)
    quad(A+dn,D+dn,D,A,m,**k);quad(C+dn,B+dn,B,C,m,**k)
def patch(F,nu,nv,m,closed=False,uv=None,smooth=True,dens=None):
    """smooth surface: F(i/nu,j/nv)->xyz. front = du x dv"""
    G=np.array([[F(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)],float)
    POLYS.append(dict(m=m,G=G,uv=uv,zone=Z['zone'],dens=dens,patch=1,nolm=False))
def cyl(c,r,h,m,n=20,r2=None,cap=None,nav=False,uv=None,a0=0,a1=2*math.pi,dens=None):
    x,y,z=c;r2=r if r2 is None else r2
    patch(lambda u,v:(x+(r+(r2-r)*v)*math.sin(a0+(a1-a0)*u),y+h*v,z+(r+(r2-r)*v)*math.cos(a0+(a1-a0)*u)),n,1,m,uv=uv,dens=dens)
    if cap:hpoly([(x+r2*math.sin(t),z+r2*math.cos(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)],y+h,cap)
    if nav:
        k=8;q=[(x+r*math.sin(t),z+r*math.cos(t)) for t in np.linspace(0,2*math.pi,k,endpoint=False)]
        for i in range(k):NAV.append((*q[i],*q[(i+1)%k],y,y+h))
def lathe(c,prof,m,n=24,uv=None):
    x,y,z=c;prof=np.array(prof,float);s=np.linspace(0,1,len(prof))
    def F(u,v):
        r=np.interp(v,s,prof[:,0]);h=np.interp(v,s,prof[:,1]);t=2*math.pi*u;return (x+r*math.sin(t),y+h,z+r*math.cos(t))
    patch(F,n,len(prof)-1,m,uv=uv)
def outline(o,seg=14):
    """opening (s0,s1,y0,y1,kind) -> ccw outline in (s,y)"""
    s0,s1,y0,y1,k=o[:5]
    if k=='rect':return [(s0,y0),(s1,y0),(s1,y1),(s0,y1)]
    r=(s1-s0)/2;c=(s0+s1)/2;yc=y1-r*(1.0 if k=='arch' else k)
    ry=y1-yc
    return [(s0,y0),(s1,y0)]+[(c+r*math.cos(t),yc+ry*math.sin(t)) for t in np.linspace(0,math.pi,seg+1)]
def frame(A,B):
    A,B=np.array(A,float),np.array(B,float);d=nrm(B-A);return A,d,np.array([-d[1],d[0]])
def wp(fr,s,y,o=0):A,d,n=fr;return (A[0]+d[0]*s+n[0]*o,y,A[1]+d[1]*s+n[1]*o)
def wall(A,B,y0,y1,t,ops=(),mo='white',mi='cream',mr=None,nav=True,zo=None,zi=None,caps=True,top=None,do=None,zr=None):
    """outer face on line A->B (A is left seen from outside); ops: (s0,s1,y0,y1,kind[,passable])"""
    fr=frame(A,B);L=np.hypot(B[0]-A[0],B[1]-A[1]);z0=Z['zone'];mr=mr or mo
    H=[outline(o[:5]) for o in ops]
    # openings touching bottom become notches: nudge
    body=Polygon([(0,y0),(L,y0),(L,y1),(0,y1)])
    for h in H:body=body.difference(Polygon(h).buffer(0) if min(p[1] for p in h)>y0+1e-6 else Polygon([(a,b if b>y0+1e-6 else y0-1) for a,b in h]))
    gs=[body] if body.geom_type=='Polygon' else list(body.geoms)
    for g in gs:
        e=list(g.exterior.coords)[:-1]
        if not g.exterior.is_ccw:e=e[::-1]
        hs=[list(r.coords)[:-1] for r in g.interiors]
        if mo:
            Z['zone']=zo or z0;poly([wp(fr,*p) for p in e],mo,holes=[[wp(fr,*p) for p in h] for h in hs],dens=do)
        if mi:
            Z['zone']=zi or z0;poly([wp(fr,*p,-t) for p in e[::-1]],mi,holes=[[wp(fr,*p,-t) for p in h] for h in hs])
    Z['zone']=zr or zo or z0
    if t>0:
        for h,o in zip(H,ops):
            for i in range(len(h)):
                a,b=h[i],h[(i+1)%len(h)]
                if a[1]<=y0+1e-6 and b[1]<=y0+1e-6:continue
                poly([wp(fr,*a),wp(fr,*b),wp(fr,*b,-t),wp(fr,*a,-t)],mr,dens=3)
        if caps:
            quad(wp(fr,0,y0,-t),wp(fr,0,y0),wp(fr,0,y1),wp(fr,0,y1,-t),mo or mi);quad(wp(fr,L,y0),wp(fr,L,y0,-t),wp(fr,L,y1,-t),wp(fr,L,y1),mo or mi)
        quad(wp(fr,0,y1),wp(fr,L,y1),wp(fr,L,y1,-t),wp(fr,0,y1,-t),top or mo or mi)
    Z['zone']=z0
    if nav:
        cuts=sorted(ops,key=lambda o:o[0]);s=0
        def seg(a,b,lo,hi):
            if b-a<.03 or hi-lo<.3:return
            p,q=wp(fr,a,0),wp(fr,b,0);NAV.append((p[0],p[2],q[0],q[2],lo,hi))
            if t>.12:p,q=wp(fr,a,0,-t),wp(fr,b,0,-t);NAV.append((p[0],p[2],q[0],q[2],lo,hi))
        # split y-range: handle stacked openings by collecting break points
        xs=sorted({0,L,*[o[0] for o in ops],*[o[1] for o in ops]})
        for a,b in zip(xs,xs[1:]):
            c=(a+b)/2;ys=y0
            for o in sorted([o for o in ops if o[0]<c<o[1]],key=lambda o:o[2]):
                solid=not(len(o)>5 and o[5]);
                if solid and len(o)>5:continue      # filled window: solid
                seg(a,b,ys,o[2]);ys=o[3]
                if t>.12 and o[2]<=y0+.4 or True:
                    for q in(a,b):
                        if q in(o[0],o[1]):
                            p,r=wp(fr,q,0),wp(fr,q,0,-t);NAV.append((p[0],p[2],r[0],r[2],o[2],o[3]))
            seg(a,b,ys,y1)
    return fr
def panel(fr,o,m,off,**k):
    """thin decal following an opening outline on a wall frame"""
    P=outline(o);poly([wp(fr,*p,off) for p in P],m,**k)
def ring(fr,o,w,m,off,**k):
    """band of width w around opening (sides+top)"""
    s0,s1,y0,y1,kd=o[:5];big=Polygon(outline((s0-w,s1+w,y0,y1+w,kd)));g=big.difference(Polygon(outline(o)));g=g if g.geom_type=='Polygon' else max(g.geoms,key=lambda q:q.area)
    e=list(g.exterior.coords)[:-1];e=e if g.exterior.is_ccw else e[::-1]
    poly([wp(fr,*p,off) for p in e],m,holes=[[wp(fr,*p,off) for p in list(r.coords)[:-1]] for r in g.interiors],**k)
def overlay(fr,area,holes,m,off,**k):
    """painted panel polygon (shapely-able list) minus holes"""
    g=Polygon(area)
    for h in holes:g=g.difference(Polygon(outline(h[:5])))
    for q in ([g] if g.geom_type=='Polygon' else g.geoms):
        if q.area<.01:continue
        e=list(q.exterior.coords)[:-1];e=e if q.exterior.is_ccw else e[::-1]
        poly([wp(fr,*p,off) for p in e],m,holes=[[wp(fr,*p,off) for p in list(r.coords)[:-1]] for r in q.interiors],**k)
def window(fr,o,mout,minn,off=-.1,off2=-.16,zi='in',zo=None):
    z0=Z['zone'];s0,s1,y0,y1,k=o[:5]
    Z['zone']=zo or z0;P=outline(o[:5]);poly([wp(fr,*p,off) for p in P],mout,fit=(0,0,1,1))
    Z['zone']=zi;poly([wp(fr,*p,off2) for p in P[::-1]],minn,fit=(0,0,1,1));Z['zone']=z0
def tri(pts3,m,**k):poly(pts3,m,**k)
