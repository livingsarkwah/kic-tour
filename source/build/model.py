from lib import *
from shapely.geometry import Polygon, box as sbox, LineString, Point
from shapely.ops import unary_union
W='#';WHITE=(.90,.885,.85);PINK=(.795,.65,.575);CREAM=(.915,.885,.82)
mat('white','stucco',WHITE,(3,3));mat('pink','stucco',PINK,(3,3));mat('cream','stucco',CREAM,(3,3));mat('ceil','stucco',(.93,.93,.92),(4,4));mat('beamp','stucco',(.80,.665,.56),(3,3));mat('lampw',None,(1,.95,.85),em=9);MATS['lampw']['bem']=48;mat('mirror',None,(.66,.70,.68),gloss=.5);mat('pillar','stucco',(.76,.665,.545),(3,3));mat('d_arch','d_arch',(1,1,1),gloss=.18)
mat('jali','jali',size=(1.2,4.8),mirror=1);mat('lattice','lattice',size=(1.05,6.3),mirror=1);mat('brick','brick',size=(2.35,5.2),mirror=1);mat('vbrick','vbrick',size=(2.0,6.2),mirror=1);mat('stone','stone',size=(15,1.1),mirror=1)
for n in('medal','sign','orn','board','bfrieze','column','mcol','mband','mtop','hfrieze','doorb','doord','ac'):mat(n,n)
mat('mspan','mspan',alpha=1);mat('mlamb','mlamb',alpha=1,gloss=.12);mat('mwood','mwood',(1,1,1),(1.6,1.6),gloss=.22,mirror=1);mat('mwoodd','mwood',(.74,.74,.74),(1.6,1.6),gloss=.22,mirror=1);mat('bakelt',None,em=.9);mat('bakelt2',None,em=.8);mat('mcrest','mcrest',gloss=.18);mat('mclock','mclock');mat('fsubh','fsubh');mat('rugL','rugL');mat('rugS','rugS')
for n in('warch','wrect','wtrans','wgrille'):mat(n,n,gloss=.55,alb=(.06,.06,.07))
for n in('warch_in','wrect_in','wtrans_in'):mat(n,n,em=.9,alb=(.3,.3,.3))
mat('glass',None,(.55,.62,.62),alpha=.16,gloss=.8,noocc=1);mat('dark',None,(.055,.045,.045),gloss=.15);mat('frame',None,(.09,.065,.06),gloss=.1)
mat('carpet','carpet',size=(.214,1.2));mat('terrazzo','terrazzo',size=(1.1,1.1),gloss=.08);mat('tile','tile',size=(.6,.6),gloss=.22);mat('wtile','wtile',size=(.6,.3),gloss=.2);mat('gplank','gplank',size=(1.2,1.2),gloss=.15)
mat('louvre','louvre',(1,1,1),(.6,.6));mat('wood','wood',(.75,.62,.6),(.8,.8),gloss=.12);mat('mahog','wood',(1.05,.8,.72),(.7,.7),gloss=.18)
mat('roofg',None,(.36,.47,.22),gloss=.12);mat('roofd',None,(.12,.26,.15));mat('awning',None,(.42,.17,.16));mat('gold',None,(.83,.62,.33),gloss=.35);mat('metal',None,(.82,.81,.79),gloss=.25);mat('steel',None,(.86,.84,.8),gloss=.1)
mat('paving','paving',size=(1.7,1.7));mat('grass','grass',size=(3.1,3.1));mat('conc','conc',size=(3,3));mat('asph','stucco',(.475,.475,.485),(2.2,2.2));mat('line',None,(.8,.78,.74));mat('mark','conc',(1.15,1.12,1.06),(2,2))
mat('beamr',None,(.20,.075,.065));mat('sheet',None,(.16,.18,.22));mat('lamp',None,(1,.95,.85),em=9);mat('tube',None,(1,.98,.95),em=9);mat('tank',None,(.03,.03,.035),gloss=.3);mat('red',None,(.7,.08,.06),gloss=.3);mat('blk',None,(.03,.03,.035),gloss=.2)
mat('matA',None,(.12,.33,.27));mat('matB',None,(.10,.19,.46));mat('matC',None,(.55,.24,.15));mat('paper',None,(.9,.9,.88));mat('book',None,(.35,.12,.12));mat('book2',None,(.1,.25,.2));mat('desk','wood',(1.25,1.25,1.1),(.8,.8),gloss=.15);mat('chair',None,(.10,.11,.14));mat('chairg',None,(.16,.42,.25))
MATS_DOME=mat('domec','stucco',(.95,.95,.93),(4,4));MATS['domec']['bem']=.55;mat('sconce',None,(.42,.39,.34));mat('ceilb','stucco',(.93,.93,.92),(4,4));MATS['ceilb']['bem']=.11;mat('soil',None,(.35,.27,.2));mat('roofc','conc',(1.0,.98,.95),(4,4));mat('law','stucco',(.90,.86,.74),(3,3));mat('blockw','conc',(.95,.93,.9),(1.2,1.2))
for n in('imam','gmsa','muslicom','lib','conf','manager'):mat('p_'+n,'p_'+n)
for n in('imam','gmsa','muslicom','lib','conf','bwash','babl','swash','sabl','switch','clean','roof','restr'):mat('d_'+n,'d_'+n)
B0,G0,U0,RT=-3.4,0,3.8,8.0
FL=V(-13.25,26.07);FA=V(math.cos(math.radians(30)),.5);FI=V(.5,-math.cos(math.radians(30)))
FP=lambda s,w:tuple(FL+FA*s+FI*w)
FWi=20.95
# ---------- terrain ----------
def H(x,z):
    d=V(x,z)-FL;w=float(d@FI);s=float(d@FA)
    r=np.interp(w,[2,28,34],[-.45,-3.25,-3.42]);l=np.interp(z,[2,12.1,12.2,24],[-3.42,-3.3,-1.75,-.55])
    if w<1.0:return -.45+ max(0,-w-26)*.02
    k=np.clip((s-6)/6,0,1);return float(l*(1-k)+r*k)
foot=Polygon([FP(0,0),FP(FWi,0),FP(FWi,28.2),FP(17,28.2),FP(17,31.4),FP(13.9,31.4),FP(13.9,28.8),(11.5,6.3),(9,6.3),(9,0),(-9,0),(-9,5.6),(-12,5.6),(-12,23.9)])
PX=lambda pts:[(-(a+.13)*6.2,b*6.2) for a,b in pts]
ramp=Polygon([FP(FWi,0),FP(FWi+2.35,0),FP(FWi+2.35,19.4),FP(FWi,19.4)])
porch=Polygon([FP(7,0),FP(14,0),FP(14,-4.0),FP(7,-4.0)])
park=Polygon([FP(6.6,.0),FP(6.6,-29),FP(50,-29),FP(50,-3),FP(33,0),FP(28.6,1),FP(28.6,33),FP(FWi+2.35,33),FP(FWi+2.35,0)])
side=Polygon([FP(-13,-1.2),FP(-13,-29),FP(6.7,-29),FP(6.7,-1.2)]) # front lawn (left)
pathb=Polygon(PX([(-3.7,1.2),(-3.0,.1),(-1.75,-.88),(1.0,-1.03),(2.2,.1),(2.2,1.97),(2.52,1.97),(2.55,-.08),(1.15,-1.4),(-1.8,-1.22),(-3.3,.05),(-4.1,1.0)]))
apron=Polygon([FP(17,33.4),FP(13.5,31.9),FP(13.5,28.9),(11.5,6),(9.4,6),(9.2,-3),(16,-4.6),(21,1)])
stairs=Polygon(PX([(2.2,1.97),(2.52,1.97),(2.52,2.45),(2.2,2.45)]))
patht=LineString([(-15.6,15),(-15.8,20),(-16.5,25),FP(-3,-2.2),FP(6.7,-2.6)]).buffer(1,cap_style=2)
road=Polygon([FP(-70,-31.5),FP(-70,-38.5),FP(80,-38.5),FP(80,-31.5)])
gate=Polygon([FP(16,-28.9),FP(15.4,-29.8),FP(13.4,-31.5),FP(44.6,-31.5),FP(42.6,-29.8),FP(42,-28.9)])
pave=unary_union([park,pathb,apron,patht,gate]).difference(unary_union([foot,ramp,porch,stairs,road]))
allg=sbox(-95,-95,95,115)
lawn=allg.difference(unary_union([pave,foot,ramp,porch,stairs,road,LineString([(-14.1,12.15),(-26,12.15)]).buffer(.13,cap_style=2)]))
def terrain(g,m,cell,dens,off=0,win=None):
    b=g.bounds
    for i in range(int(np.floor(b[0]/cell)),int(np.ceil(b[2]/cell))):
        for j in range(int(np.floor(b[1]/cell)),int(np.ceil(b[3]/cell))):
            q=sbox(i*cell,j*cell,(i+1)*cell,(j+1)*cell)
            if win is not None and (win.contains(q)!=(dens>1)):continue
            r=g.intersection(q)
            if r.is_empty:continue
            for h in ([r] if r.geom_type=='Polygon' else getattr(r,'geoms',[])):
                if h.geom_type!='Polygon' or h.area<1e-3:continue
                TERR.append((m,h,off,dens))
TERR=[];near=sbox(-36,-24,48,60)
Z['zone']='out'
for g,m,o in((lawn,'grass',0),(pave,'paving',.03),(road,'asph',.03)):
    terrain(g,m,3,6,o,near);terrain(g,m,6,.5,o,near)
# kerbs
def kerb(g,h=.13,w=.12):
    for r in ([g] if g.geom_type=='Polygon' else g.geoms):
        for R in [r.exterior,*r.interiors]:
            c=list(R.simplify(.02).coords)
            for a,b in zip(c,c[1:]):
                m=Point((a[0]+b[0])/2,(a[1]+b[1])/2)
                if foot.buffer(.15).distance(m)<.05 or ramp.distance(m)<.3 or porch.distance(m)<.3 or stairs.distance(m)<.3 or road.distance(m)<.4 or gate.distance(m)<.3:continue
                if abs(H(*a)-H(*b))>.7 and abs((a[1]+b[1])/2-12.1)<4.5 and a[0]<-11:continue
                L=np.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,int(L/4))
                for k in range(n):
                    p=[a[i]+(b[i]-a[i])*k/n for i in(0,1)];q=[a[i]+(b[i]-a[i])*(k+1)/n for i in(0,1)]
                    beam((p[0],H(*p)+h,p[1]),(q[0],H(*q)+h,q[1]),w,h+.1,'mark',dens=2)
kerb(pave)
for s in range(3): pass
# parking bays: lines
for k in range(9):
    p,q=FP(26+k*2.6,-4.6),FP(24.6+k*2.6,-9.4);beam((p[0],-.405,p[1]),(q[0],-.405,q[1]),.1,.01,'line',dens=1)
def fline(a,b,w=.1,m='line',lift=.045,h=.012,step=4):
    """thin strip that follows the ground between two (s,w) points"""
    L=math.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,round(L/step))
    for k in range(n):
        p,q=[FP(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in(k/n,(k+1)/n)];beam((p[0],H(*p)+lift,p[1]),(q[0],H(*q)+lift,q[1]),w,h,m,dens=1)
for k in range(8):fline((6.95,-6-k*2.6),(11.6,-6-k*2.6))
# where the paving meets the road: flush concrete edge, give-way line, kerbs that stop at the opening
fline((13.4,-31.38),(44.6,-31.38),.34,'mark',.05,.06)
for k in range(17):fline((14.6+k*1.8,-31.95),(15.6+k*1.8,-31.95),.22)
for a,b in(((-70,-31.42),(13.4,-31.42)),((44.6,-31.42),(80,-31.42)),((-70,-38.58),(80,-38.58))):fline(a,b,.18,'mark',.17,.25)
fline((-70,-31.9),(13.2,-31.9),.1);fline((44.8,-31.9),(80,-31.9),.1);fline((-70,-38.1),(80,-38.1),.1)
for a,b in(((16,-28.9),(15.4,-29.8)),((15.4,-29.8),(13.4,-31.4)),((42,-28.9),(42.6,-29.8)),((42.6,-29.8),(44.6,-31.4))):fline(a,b,.14,'mark',.15,.22)
p,q=FP(26,-4.6),FP(47,-4.6);beam((p[0],-.405,p[1]),(q[0],-.405,q[1]),.1,.01,'line',dens=1)
# hedge row along the road side + left retaining wall & garden steps
for k in range(16):
    if 12<-10+k*3.8+3.6 and -10+k*3.8<46:continue
    a,b=FP(-10+k*3.8,-30.1),FP(-10+k*3.8+3.6,-30.1);mat('hedge','grass',(.55,.62,.5),(1.2,1.2));beam((a[0],.55,a[1]),(b[0],.55,b[1]),.9,1.1,'hedge',dens=2);NAV.append((a[0],a[1],b[0],b[1],-1,1))
wall((-26,12.02),(-16.45,12.02),-3.6,-1.55,.25,mo='conc',mi='conc');wall((-14.45,12.02),(-12.0,12.02),-3.6,-1.55,.25,mo='conc',mi='conc')
def flight(x0,z0,dx,dz,wd,y0,y1,n,run,m='terrazzo',side='tile',solid=False,tread=None):
    """stairs starting at (x0,z0) centre-line heading (dx,dz)"""
    r=(y1-y0)/n;t=run/n;px,pz=-dz,dx
    for i in range(n):
        a=(x0+dx*t*i,z0+dz*t*i);ya=y0+r*i;yb=ya+r;h=wd/2
        A=(a[0]-px*h,a[1]-pz*h);B=(a[0]+px*h,a[1]+pz*h);C=(B[0]+dx*t,B[1]+dz*t);D=(A[0]+dx*t,A[1]+dz*t)
        # riser faces -d ; left/right as seen climbing: right = (-dz,dx)
        quad((A[0],ya,A[1]),(B[0],ya,B[1]),(B[0],yb,B[1]),(A[0],yb,A[1]),side,dens=4)
        hpoly([A,B,C,D],yb,m,dens=5)
        lo=y0 if solid else yb-.32-r
        lo=max(lo,min(y0,y1)) if solid else lo
        for P,Q,s in((B,C,1),(D,A,1)):quad((P[0],lo,P[1]),(Q[0],lo,Q[1]),(Q[0],yb,Q[1]),(P[0],yb,P[1]),'white',dens=3)
    if not solid:
        A=(x0-px*wd/2,z0-pz*wd/2);B=(x0+px*wd/2,z0+pz*wd/2);C=(B[0]+dx*run,B[1]+dz*run);D=(A[0]+dx*run,A[1]+dz*run)
        quad((A[0],y0-.32,A[1]),(D[0],y1-.32-r*0,D[1]),(C[0],y1-.32,C[1]),(B[0],y0-.32,B[1]),'cream')
    A=(x0-px*wd/2,z0-pz*wd/2);B=(x0+px*wd/2,z0+pz*wd/2);C=(B[0]+dx*run,B[1]+dz*run);D=(A[0]+dx*run,A[1]+dz*run)
    RAMPS.append([(A[0],y0,A[1]),(B[0],y0,B[1]),(C[0],y1,C[1]),(D[0],y1,D[1])])
RAMPS=[]   # walk-only quads
def rail(a,b,h=1.0,m='steel',deco=True,nav=True):
    a,b=V(*a),V(*b);L=np.hypot(b[0]-a[0],b[2]-a[2]);beam(a+V(0,h,0),b+V(0,h,0),.07,.06,m,dens=2);beam(a+V(0,.14,0),b+V(0,.14,0),.04,.04,m,dens=1);n=max(1,round(L/.62));P=lambda t,y:tuple(a+(b-a)*t+V(0,y,0))
    for i in range(n+1):
        t=i/n;beam(P(t,0),P(t,h-.03),.045,.045,m,dens=1)
        if deco and i<n:
            u=(i+.5)/n;q=.2/n
            for s1 in(-1,1):
                beam(P(u+s1*q,.42),P(u+s1*q,.70),.03,.03,m,dens=1);beam(P(u+s1*q,.70),P(u,.86),.03,.03,m,dens=1);beam(P(u+s1*q,.42),P(u,.27),.03,.03,m,dens=1)
                beam(P(u+s1*q,.56),P(u+s1*.5/n,.56),.03,.03,m,dens=1)
            beam(P(u,.86),P(u,h-.03),.03,.03,m,dens=1);beam(P(u,.27),P(u,.12),.03,.03,m,dens=1)
    if nav:NAV.append((a[0],a[2],b[0],b[2],min(a[1],b[1])-.2,max(a[1],b[1])+h))
c=((-14.45-16.45)/2);flight(c,15.0,0,-1,1.96,-3.3,-1.55,1,1,'conc','conc') if 0 else None
flight(c,12.2,0,1,1.96,-3.3,-1.62,10,3.0,'conc','conc',solid=True)
for x in(-16.55,-14.35):wall((x,12.2),(x,15.2),-3.5,-1.5,.12,mo='conc',mi='conc')
# ---------- floors ----------
def floor(pts,y,m='terrazzo',holes=(),bot=None,th=.3,edge='white',**k):
    g=Polygon(pts)
    for h in holes:g=g.difference(Polygon(h))
    for q in ([g] if g.geom_type=='Polygon' else g.geoms):
        e=list(q.exterior.coords)[:-1];hs=[list(r.coords)[:-1] for r in q.interiors];hpoly(e,y,m,holes=hs,walk=True,**k)
        if bot:hpoly(e,y-th,bot,up=False,holes=hs)
well=[FP(13.95,25.9),FP(16.95,25.9),FP(16.95,31.3),FP(13.95,31.3)]
wellR=[FP(15.45,25.9),FP(16.95,25.9),FP(16.95,31.3),FP(15.45,31.3)]
men=[(-9,.0),(9,.0),(9,19.5),(-9,19.5)]
Z['zone']='arc'
footL=list(foot.exterior.coords)[:-1]
hallR=[(-9.0,0),(9.0,0),(9.0,19.5),(-9.0,19.5)]
g0=foot.difference(Polygon(hallR)).difference(Polygon(well))
for q in ([g0] if g0.geom_type=='Polygon' else g0.geoms):
    hpoly(list(q.exterior.coords)[:-1],0,'terrazzo',holes=[list(r.coords)[:-1] for r in q.interiors],walk=True)
Z['zone']='in';hpoly(men,0,'carpet',walk=True,uvo=(0,0))
Z['zone']='arc'
def strip(pts,y=.006,m='tile'):hpoly(pts,y,m)
# tile borders like the real floor
strip([(-9.0,19.5),(9.0,19.5),(9.0,20.6),(-9,20.6)]);strip([(-9.3,23.6),(9.3,23.6),(9.3,24.4),(-9.3,24.4)])
strip([(-9.0,5.6),(-9.0,24),(-10.0,24),(-10.0,5.6)]);strip([(-12,5.6),(-11.6,5.6),(-11.6,23.8),(-12,23.8)])
strip([FP(7.2,.25),FP(13.8,.25),FP(13.8,1.5),FP(7.2,1.5)]);strip([FP(FWi-.9,1),FP(FWi-.2,1),FP(FWi-.2,19.2),FP(FWi-.9,19.2)]);strip([(9,8),(10,8),(10,24),(9,24)])
for s,w in((11,4.2),(15.5,6.3)):strip([FP(s-1,w-1),FP(s+1,w-1),FP(s+1,w+1),FP(s-1,w+1)])
# upper floor
upR=Polygon([(9,23.95),FP(18.2,12.9),FP(FWi,13.2),*footL[2:9],(9,6.3)]) if 0 else foot.intersection(Polygon([(8.9,24.0),(9.0,24.0),FP(18.2,12.95),FP(24,13.2),FP(24,34),FP(13,34),(8.9,6)]))
upR=upR.difference(Polygon(well));lad=[(-9,10.0),(9,10.0),(9,24.0),(-9,24.0)]
Lc=Polygon([(-12,5.6),(-9,5.6),(-9,24.0),FP(2.0,1.75),FP(2.0,.25),FP(.05,.25),(-12,23.9)])
for g in(upR,Lc):
    e=list(g.exterior.coords)[:-1];hpoly(e,U0,'terrazzo',walk=True);hpoly(e,U0-.3,'ceil',up=False)
Z['zone']='in';hpoly(lad,U0,'carpet',walk=True,uvo=(0,0));hpoly([(-9,10),(9,10),(9,19.5),(-9,19.5)],U0-.3,'ceil',up=False)
Z['zone']='arc';hpoly([(-9,19.5),(9,19.5),(9,24),(-9,24)],U0-.3,'ceil',up=False)
Z['zone']='arc'
strip([(9,8),(10,8),(10,23.5),(9,23.5)],U0+.006);strip([(-9.0,5.6),(-9.0,24),(-10.0,24),(-10.0,5.6)],U0+.006)
# ceilings upper
for g in(upR,Lc):
    e=list((g.union(Polygon(well)) if g is upR else g).exterior.coords)[:-1];hpoly(e,7.55,'ceil',up=False)
dc,dr=(0,7.4),2.35
circ=[(dc[0]+dr*math.sin(t),dc[1]+dr*math.cos(t)) for t in np.linspace(0,2*math.pi,28,endpoint=False)]
Z['zone']='in';hpoly([(-9,0),(9,0),(9,24),(-9,24)],7.55,'ceil',up=False,holes=[circ[::-1]])
patch(lambda u,v:(dc[0]+dr*math.cos(v*math.pi/2)*math.sin(-2*math.pi*u),7.55+2.1*math.sin(v*math.pi/2),dc[1]+dr*math.cos(v*math.pi/2)*math.cos(-2*math.pi*u)),28,8,'domec')
mat('domeb','hfrieze');patch(lambda u,v:(dc[0]+dr*.985*math.sin(-2*math.pi*u),7.6+.62*v,dc[1]+dr*.985*math.cos(-2*math.pi*u)),36,1,'domeb',uv=(5,1))
# roofs
Z['zone']='out'
hpoly([(-9,0),(9,0),(9,24),(-9,24)],8.0,'roofc',dens=1)
for g in(upR.union(Polygon(well)),Lc):hpoly(list(g.exterior.coords)[:-1],7.9,'roofc',dens=1)
# ---------- facade ----------
fo=[(8.1,12.85,-.5,6.4,'rect',1),(1.15,4.65,.65,7.05,'arch'),(16.3,19.8,.65,7.05,'arch')]
fr=wall(FP(0,0),FP(FWi,0),-.8,8.25,.3,fo,mo='white',mi='white',zo='out',zi='arc')
for c in(2.9,18.05):
    o=(c-1.75,c+1.75,.65,7.05,'arch');ring(fr,o,.17,'pink',.05,dens=4)
    poly([wp(fr,c-1.75,.48,.05),wp(fr,c+1.75,.48,.05),wp(fr,c+1.75,.65,.05),wp(fr,c-1.75,.65,.05)],'pink')
    q=(c-1.08,c+1.08,.65,6.45,'arch');Z['zone']='out';poly([wp(fr,*p,-.05) for p in outline(q)],'brick',uvo=(-1.08,.65));Z['zone']='arc';poly([wp(fr,*p,-.25) for p in outline(q)[::-1]],'white');Z['zone']='out'
    ring(fr,q,.1,'pink',-.02,dens=4)
    P=outline(q)
    for a,b in zip(P[1:],P[2:]+P[:1]):poly([wp(fr,*b,-.05),wp(fr,*a,-.05),wp(fr,*a,-.25),wp(fr,*b,-.25)],'pink',dens=2)
    for a,b in((c-1.75,c-1.08),(c+1.08,c+1.75)):
        m=(a+b)/2;x=wp(fr,m,0,-.15);R=-math.radians(30)
        box((x[0],4.65,x[2]),(b-a,.28,.2),'pink',rot=R);box((x[0],.65,x[2]),(b-a,1.35,.16),'white',rot=R);box((x[0],2.4,x[2]),(b-a-.06,2.0,.06),'louvre',rot=R,mt='wood')
    l=wp(fr,c,3.75,.02);box((l[0],3.5,l[2]),(.24,.42,.14),'sconce',rot=-math.radians(30),dens=4)
def dec(fr,s0,s1,y0,y1,m,off=.03,fit=True,**k):poly([wp(fr,s0,y0,off),wp(fr,s1,y0,off),wp(fr,s1,y1,off),wp(fr,s0,y1,off)],m,fit=(0,0,1,1) if fit else None,**k)
dec(fr,5.75,6.75,1.0,6.95,'medal');dec(fr,14.2,15.2,1.0,6.95,'medal')
dec(fr,FWi-1.55,FWi-.12,6.7,8.13,'orn',.02);dec(fr,.12,1.55,6.7,8.13,'orn',.02,flipu=True)
dec(fr,0,FWi,-.8,-.25,'pink',.04,fit=False)
# sign board on posts
b=wall(FP(17.0,-1.15),FP(19.3,-1.15),.55,2.2,.05,mo='paper',mi='paper',nav=True);dec(b,.05,2.25,.6,2.15,'board',.01);mat('green',None,(.06,.32,.16))
for s in(16.97,19.33):p=FP(s,-1.17);box((p[0],-.5,p[1]),(.07,2.95,.07),'green')
# porch
def Fbox(s0,s1,w0,w1,y0,y1,m,nav=False,**k):
    c=FP((s0+s1)/2,(w0+w1)/2);box((c[0],y0,c[1]),(s1-s0,y1-y0,w1-w0),m,rot=-math.radians(30),nav=nav,**k)
for s0,s1 in((7.0,8.15),(12.85,14.0)):
    Fbox(s0,s1,-2.85,-1.75,-.8,1.05,'pink',nav=True);Fbox(s0+.04,s1-.04,-2.81,-1.79,1.05,7.3,'white')
    for a in(s0,s1-.16):Fbox(a,a+.16,-2.87,-2.72,1.05,7.3,'pink')
    Fbox(s0,s1,-.02,.55,-.5,7.3,'pink',nav=True)
pf=frame(FP(7,-2.85),FP(14,-2.85))
for y0,y1,m,o in((6.35,7.3,'white',0),):
    # lintel with chamfered corners
    pts=[(1.1,5.75),(1.55,6.35),(5.45,6.35),(5.9,5.75),(5.9,7.3),(1.1,7.3)];poly([wp(pf,*p) for p in pts],'white');poly([wp(pf,*p,-1.0) for p in pts[::-1]],'white')
    for a,b in zip(pts[:3],pts[1:4]):poly([wp(pf,*a,-1.0),wp(pf,*b,-1.0),wp(pf,*b),wp(pf,*a)],'pink')
dec(pf,1.65,5.35,6.55,7.12,'sign',.05);
for s0,s1,y0,y1 in((1.1,5.9,6.45,6.52),(1.1,5.9,7.14,7.2)):dec(pf,s0,s1,y0,y1,'pink',.03,fit=False)
for w0,w1 in((-1.75,0),):
    for s in(7.0,13.0):Fbox(s,s+1.0,w0,w1,6.6,7.3,'pink')
Fbox(8.0,13.0,-1.85,0,7.1,7.3,'beamp')
for s in(7.55,13.45):p=wp(pf,s-7,3.7,.02);box((p[0],3.5,p[2]),(.24,.42,.12),'sconce',rot=-math.radians(30))
# green hip roof
e0,e1,w0,w1,ye,yr=5.9,15.1,-4.0,.6,7.3,9.35;Rf=lambda s,w,y:(FP(s,w)[0],y,FP(s,w)[1])
r0,r1,wm=8.5,12.5,-1.7
for q in([Rf(e0,w0,ye+.12),Rf(e1,w0,ye+.12),Rf(r1,wm,yr),Rf(r0,wm,yr)],[Rf(e1,w1,ye+.12),Rf(e0,w1,ye+.12),Rf(r0,wm,yr),Rf(r1,wm,yr)],[Rf(e1,w0,ye+.12),Rf(e1,w1,ye+.12),Rf(r1,wm,yr)],[Rf(e0,w1,ye+.12),Rf(e0,w0,ye+.12),Rf(r0,wm,yr)]):poly(q,'roofg')
for i in range(21):
    s=e0+(e1-e0)*i/20;k=np.clip(min((s-e0)/(r0-e0),(e1-s)/(e1-r1)),0,1)
    for a,b in((w0,1),(w1,-1)):beam(Rf(s,a,ye+.16),Rf(s,a+(wm-a)*k,ye+.16+(yr-ye-.12)*k),.045,.045,'roofg',dens=1) if k>.02 else 0
for a in((r0,r1),):beam(Rf(r0,wm,yr+.05),Rf(r1,wm,yr+.05),.2,.08,'roofd')
for s,w in((e0,w0),(e1,w0),(e0,w1),(e1,w1)):beam(Rf(s,w,ye+.17),Rf(r0 if s<10 else r1,wm,yr+.05),.14,.08,'roofd')
for a,b in(((e0,w0),(e1,w0)),((e1,w0),(e1,w1)),((e1,w1),(e0,w1)),((e0,w1),(e0,w0))):beam(Rf(*a,ye+.14),Rf(*b,ye+.14),.16,.26,'roofd')
hpoly([FP(e0,w0),FP(e1,w0),FP(e1,w1),FP(e0,w1)],ye-.02,'beamp',up=False)
# entrance steps
for i in range(3):Fbox(8.15,12.85,-2.6-.42*(2-i),-0.0,-.45+.15*i-.4,-.45+.15*(i+1)-.002,'terrazzo');
for a in(8.15,12.0):
    for i in range(3):Fbox(a,a+.85,-2.62-.42*(2-i),-2.62-.42*(1-i),-.45,-.45+.15*(i+1)+.012,'tile')
RAMPS.append([Rf(8.15,-3.5,-.45),Rf(12.85,-3.5,-.45),Rf(12.85,-2.6,0),Rf(8.15,-2.6,0)]);RAMPS.append([Rf(8.15,-2.6,0),Rf(12.85,-2.6,0),Rf(12.85,0.01,0),Rf(8.15,0.01,0)])
# slat gates (half open)
def slat(p,w,h,ang,y=0):box((p[0],y+.08,p[1]),(w,h,.05),'louvre',rot=ang,mt='wood',nav=True)
for s,a in((8.35,1.25),(12.6,-1.25)):slat(FP(s,.95),1.15,1.5,-math.radians(30)+a)
# ---------- left jog ----------
J=(-12,23.9)
wall(J,FP(0,0),-1.0,8.2,.25,[(.5,1.6,5.1,7.0,'rect')],mo='white',mi='white',zo='out',zi='arc');jf=frame(J,FP(0,0));dec(jf,.45,1.65,.2,3.4,'jali',.03,fit=False);dec(jf,.45,1.65,3.75,4.95,'jali',.03,fit=False)
# ---------- arcades ----------
def arcade(A,B,bays,jal,opens,yb,base,ramp=False,upl=lambda c:4.85,gfs=.95,Lb=None):
    fr=frame(A,B);ops=[]
    for c,w in bays:
        u=upl(c);ops+= [(c-w/2,c+w/2,0 if ramp else gfs,2.95,'rect',*( (1,) if ramp else ())),(c-w/2,c+w/2,u,7.35,'arch')]
    for a,b in opens:ops.append((a,b,5.05,7.0,'rect'))
    wall(A,B,yb,8.2,.28,ops,mo='white',mi='cream',zo='out',zi='arc');L=np.hypot(B[0]-A[0],B[1]-A[1])
    for c,w in bays:
        u=upl(c);h=[(c-w/2,c+w/2,0 if ramp else gfs,2.95,'rect'),(c-w/2,c+w/2,u,7.35,'arch'),(c-w/2,c+w/2,2.95-.001,u+.001,'rect')]+([(c-w/2,c+w/2,.0,gfs-.12,'rect')] if not ramp else [])
        overlay(fr,[(c-w/2-.42,-.1),(c+w/2+.42,-.1),(c+w/2+.42,8.45),(c-w/2-.42,8.45)],h,'pink',.045)
        x=wp(fr,c,8.2,-.05);box((x[0],8.2,x[2]),(w+.84,.25,.2),'pink',rot=math.atan2(-(fr[1][1]),fr[1][0]))
        s=wp(fr,c,u,-.12);box((s[0],u,s[2]),(w,.07,.36),'pink',rot=math.atan2(-(fr[1][1]),fr[1][0]))
        if not ramp:s=wp(fr,c,gfs,-.12);box((s[0],gfs,s[2]),(w,.07,.36),'pink',rot=math.atan2(-(fr[1][1]),fr[1][0]))
    for a,b in jal:dec(fr,a,b,.02,5.0,'jali',.03,fit=False)
    return fr
# left side: outer face looks -X : A small z, B large z
lb=[(3.05,2.75),(9.15,2.75),(15.25,2.75)]
lf=arcade((-12,5.6),(-12,23.9),lb,[(.25,1.2),(4.95,6.0),(6.2,7.25),(11.05,12.1),(12.3,13.35),(17.1,18.1)],[(.45,1.2),(4.95,5.75),(6.45,7.25),(11.05,11.85),(12.55,13.35),(17.1,17.9)],-3.8,None)
dec(lf,0,18.3,-.42,-.05,'pink',.05,fit=False);dec(lf,6.3,18.3,-3.4,-.42,'brick',.03,fit=False)
# end balconies of left corridor (faces -Z)
wall((-9,5.6),(-12,5.6),-3.8,8.2,.25,[(.35,2.75,1.0,3.1,'rect'),(.35,2.75,4.85,7.2,'rect'),(.7,2.3,-2.55,-.75,'rect',0)],mo='white',mi='cream',zo='out',zi='arc');ef=frame((-9,5.6),(-12,5.6))
window(ef,(.7,2.3,-2.55,-.75,'rect'),'wgrille','wrect_in');dec(ef,2.72,3.0,-3.8,8.2,'pink',.03,fit=False);dec(ef,0,3,3.05,3.35,'pink',.03,fit=False);dec(ef,0,3,-.4,-.05,'pink',.04,fit=False)
# left basement windows
for a in(1.6,4.6):
    o=(a-.7,a+.7,-2.55,-.75,'rect');panel(lf,o,'wgrille',.035,fit=(0,0,1,1))
# ramp side
rb=[(3.45,2.9),(9.85,2.9),(16.1,2.9)]
rf=arcade(FP(FWi,0),FP(FWi,19.2),rb,[(.45,1.5),(5.35,6.45),(6.9,7.95),(11.75,12.8),(13.2,14.2),(18.0,18.95)],[(.55,1.5),(5.35,6.25),(7.05,7.95),(11.75,12.6),(13.35,14.2),(18.0,18.85)],-3.6,None,ramp=True,upl=lambda c:5.0 if c>13 else 4.0)
R30=math.atan2(-rf[1][1],rf[1][0])
for c,w in rb:
    for a,b in(((c-w/2-.35,3.2,.03),(c+w/2+.35,3.2,.03)),):
        A0,A1=wp(rf,c-w/2-.35,3.25,.03),wp(rf,c+w/2+.35,3.25,.03);B0,B1=wp(rf,c-w/2-.35,2.72,1.35),wp(rf,c+w/2+.35,2.72,1.35);C0,C1=wp(rf,c-w/2-.35,2.48,1.38),wp(rf,c+w/2+.35,2.48,1.38)
        for q in([B0,B1,A1,A0],[C0,C1,B1,B0],[A0,A1,B1,B0],[B0,B1,C1,C0]):poly(q,'awning')
        for P,Q,S in((A0,B0,C0),(A1,B1,C1)):poly([P,Q,S],'awning');poly([S,Q,P],'awning')
    for k in(-1,1):p=wp(rf,c+k*(w/2-.55),0,-.5);slat((p[0],p[2]),1.05,1.45,R30+math.pi/2*k*.72)
B0,G0,U0=-3.4,0,3.8
# ramp slab, stone wall, planter, railing
def ry(w):return float(np.interp(w,[0,3.0,19.4],[-.42,-.02,-.02]))
for w0,w1 in((0,3.0),(3.0,19.4)):
    P=[FP(FWi+.0,w0),FP(FWi+2.35,w0),FP(FWi+2.35,w1),FP(FWi+.0,w1)];Y=[ry(w0),ry(w0),ry(w1),ry(w1)];q=[(p[0],y,p[1]) for p,y in zip(P,Y)];poly(q,'terrazzo',walk=True)
    if w0<1:continue
    P=[FP(FWi+.0,w0),FP(FWi+.3,w0),FP(FWi+.3,w1),FP(FWi+.0,w1)];poly([(p[0],y+.006,p[1]) for p,y in zip(P,Y)],'tile');P=[FP(FWi+1.6,w0),FP(FWi+1.8,w0),FP(FWi+1.8,w1),FP(FWi+1.6,w1)];poly([(p[0],y+.006,p[1]) for p,y in zip(P,Y)],'tile')
for k in range(11):
    w=1.2+k*1.75;y=ry(w)+.01;d=.33;P=[FP(FWi+.95-d,w),FP(FWi+.95,w-d*1.35),FP(FWi+.95+d,w),FP(FWi+.95,w+d*1.35)];sl=(ry(w+.1)-ry(w-.1))/.2;poly([(p[0],y+e*sl,p[1]) for p,e in zip(P,(0,-d*1.35,0,d*1.35))],'tile')
sw=frame(FP(FWi+2.35,0),FP(FWi+2.35,19.4))
poly([wp(sw,0,-.9),wp(sw,19.4,-3.6),wp(sw,19.4,.12),wp(sw,3,.12),wp(sw,0,-.28)],'stone');poly([wp(sw,0,-.42,-.18),wp(sw,0,-.28,-.18),wp(sw,3,.12,-.18),wp(sw,19.4,.12,-.18),wp(sw,19.4,-.1,-.18),wp(sw,3,-.1,-.18)][::1],'conc')
poly([wp(sw,0,-.28),wp(sw,3,.12),wp(sw,3,.12,-.18),wp(sw,0,-.28,-.18)],'conc');poly([wp(sw,3,.12),wp(sw,19.4,.12),wp(sw,19.4,.12,-.18),wp(sw,3,.12,-.18)],'conc')
wall(FP(FWi+2.35,19.4),FP(FWi,19.4),-3.8,.12,.2,mo='stone',mi='conc',zo='out')
o=(17.0,17.85,-2.75,-1.35,'rect');panel(sw,o,'wood',.03)
def bar(a,b,ya,yb,off=-.1):
    for h in(.95,.62,.32):beam(wp(sw,a,ya+h,off),wp(sw,b,yb+h,off),.045,.045,'metal',dens=2)
    n=max(1,round((b-a)/2.2))
    for i in range(n+1):t=i/n;s=a+(b-a)*t;y=ya+(yb-ya)*t;beam(wp(sw,s,y,off),wp(sw,s,y+.97,off),.06,.06,'metal',dens=2)
bar(0,3,-.28,.12);bar(3,19.3,.12,.12)
A0,A1=wp(sw,0,0,-.1),wp(sw,19.4,0,-.1);NAV.append((A0[0],A0[2],A1[0],A1[2],-4,1.2));A2=wp(sw,19.35,0,-2.3);NAV.append((A1[0],A1[2],A2[0],A2[2],-4,1.2))
p,q=wp(sw,19.3,.12,-.1),wp(sw,19.3,.12,-2.3)
for h in(.95,.62,.32):beam((p[0],p[1]+h,p[2]),(q[0],q[1]+h,q[2]),.045,.045,'metal',dens=2)
# ---------- service block ----------
so=[]
for y in(B0,G0,U0):
    for c in(2.6,6.6):so.append((c-.62,c+.62,y+2.05,y+2.75,'rect',0))
sf=wall(FP(FWi,19.2),FP(FWi,28.2),-3.9,8.2,.25,so,mo='white',mi='wtile',zo='out',zi='in')
for o in so:window(sf,o,'wtrans','wtrans_in',off=-.08)
for c in(2.6,6.6):
    for y in(-.2,3.6):
        ring(sf,(c-1.5,c+1.5,y+.35,y+3.2,'rect'),.05,'white',.03,dens=3)
bo=[(1.9,2.8,y+2.05,y+2.75,'rect',0) for y in(B0,G0,U0)]
bf=wall(FP(FWi,28.2),FP(17,28.2),-3.9,8.9,.25,bo,mo='white',mi='wtile',zo='out',zi='in')
for o in bo:window(bf,o,'wtrans','wtrans_in',off=-.08)
for a,b,c,d in((0,.3,-3.9,8.9),(0,3.95,-.35,.0),(0,3.95,3.45,3.8),(0,3.95,8.1,8.9)):dec(bf,a,b,c,d,'pink',.03,fit=False)
p=wp(bf,.75,-1.9,.3);box((p[0],-1.9,p[2]),(.9,.65,.4),'metal',rot=math.atan2(-bf[1][1],bf[1][0]))
hpoly([FP(17,19.2),FP(FWi,19.2),FP(FWi,28.2),FP(17,28.2)],8.0,'roofc')
for s,w in((18.2,24.5),(19.6,26.6)):p=FP(s,w);cyl((p[0],8.05,p[1]),.75,1.25,'tank',cap='tank',n=18)
# inner wall of block, 3 levels, with doors
def doorp(fr,c,w,h,m,y,off=.03):dec(fr,c-w/2,c+w/2,y,y+h,m,off);
RW,RD=(23.9,25.75),18.2   # recess: w range, back wall
for y,t,zz,ab_d,wc in((B0,-.3,'base','d_babl','d_bwash'),(G0,3.5,'arc','d_babl','d_bwash'),(U0,7.55,'arc','d_sabl','d_swash')):
    K=dict(mo='white',mi='wtile',zo=zz,zi='in',caps=False)
    q=wall(FP(17,RW[0]),FP(17,19.2),y,t,.15,[(.85,1.75,y,y+2.1,'rect',1)],**K);ring(q,(.85,1.75,y,y+2.1,'rect'),.09,'mahog',.03)
    q=wall(FP(RD,RW[0]),FP(17,RW[0]),y,t,.15,**K)
    q=wall(FP(RD,RW[1]),FP(RD,RW[0]),y,t,.15,**K);dec(q,.5,1.4,y,y+2.1,wc,.03);ring(q,(.5,1.4,y,y+2.1,'rect'),.09,'mahog',.035)
    q=wall(FP(17,RW[1]),FP(RD,RW[1]),y,t,.12,**K);dec(q,.2,1.05,y,y+2.1,'d_restr',.03);ring(q,(.2,1.05,y,y+2.1,'rect'),.09,'mahog',.035)
    # open ablution door leaf with its sign
    h=FP(17.1,22.17);c_,s_=math.cos(.12),math.sin(.12);e=(h[0]+.86*(FA[0]*c_-FI[0]*s_),h[1]+.86*(FA[1]*c_-FI[1]*s_));Z['zone']='in';lf_=frame(h,e)
    for flip,o_ in((0,.025),(1,-.025)):
        P=[(0,y+.02),(.86,y+.02),(.86,y+2.06),(0,y+2.06)];poly([wp(lf_,*p,o_) for p in P] if not flip else [wp(lf_,.86-p[0],p[1],o_) for p in P],ab_d,fit=(0,0,1,1))
    # ablution room
    r_=[FP(17.1,20.2),FP(20.75,20.2),FP(20.75,23.8),FP(17.1,23.8)];cy=y+3.1
    hpoly(r_,y+.004,'gplank',walk=True);hpoly(r_,cy,'ceil',up=False);wall(FP(20.75,20.2),FP(17.1,20.2),y,cy,.1,mo='wtile',mi=None);wall(FP(17.1,23.8),FP(20.75,23.8),y,cy,.1,mo='wtile',mi=None)
    Fbox(20.35,20.75,20.2,23.8,y,y+.2,'gplank')
    for k in range(4):
        w=20.65+k*.86;Fbox(20.0,20.4,w-.22,w+.22,y,y+.45,'gplank',nav=True);a,b=FP(20.72,w),FP(20.58,w);beam((a[0],y+.78,a[1]),(b[0],y+.78,b[1]),.03,.03,'metal');beam((b[0],y+.79,b[1]),(b[0],y+.7,b[1]),.025,.025,'metal')
    for k in range(2):s0=18.0+k*.95;Fbox(s0-.22,s0+.22,20.25,20.65,y,y+.45,'gplank',nav=True)
    p=frame(FP(17.1,23.8),FP(20.75,23.8));dec(p,1.3,2.5,y+1.0,y+2.0,'mahog',.12);dec(p,1.35,2.45,y+1.06,y+1.94,'mirror',.13);a,b=wp(p,1.35,y+.85,.17),wp(p,2.45,y+.85,.17);beam(a,b,.035,.035,'metal')
    hpoly([FP(18.5,21.7),FP(19.3,21.7),FP(19.3,22.3),FP(18.5,22.3)],cy-.02,'lamp',up=False);Z['zone']='arc'
wall(FP(17,19.2),FP(FWi,19.2),0,7.55,.2,mo='cream',mi='wtile',zo='arc',zi='in')
def Rb(s0,s1,w0,w1,y0,y1,m,nav=False,**k):Fbox(s0,s1,w0,w1,y0,y1,m,nav=nav,**k)
Z['zone']='arc'
# ---------- tower + stairs ----------
to=[(.85,2.25,y,y+h,'rect',0) for y,h in((-.9,2.4),(2.1,2.7),(5.6,1.9))]
tb=wall(FP(17,31.4),FP(13.9,31.4),-3.9,9.9,.2,[(.35,2.75,-3.9,-2.35,'rect',0)]+to,mo='pink',mi='white',zo='out',zi='arc')
for o in to:panel(tb,o,'louvre',-.06);P=outline(o);poly([wp(tb,*p,-.14) for p in P[::-1]],'louvre')
q=(.35,2.75,-3.9,-2.35,'rect');Z['zone']='out';panel(tb,q,'white',-.6)
hpoly([wp(tb,.35,0,0)[::2],wp(tb,2.75,0,0)[::2],wp(tb,2.75,0,-.6)[::2],wp(tb,.35,0,-.6)[::2]],-2.35,'pink',up=False)
wall(FP(17,28.2),FP(17,31.4),-3.9,9.9,.05,mo='pink',mi='white',zo='out',zi='arc');wall(FP(13.9,31.4),FP(13.9,28.8),-3.9,9.9,.05,mo='pink',mi='white',zo='out',zi='arc')
Z['zone']='out'
for f,L in((frame(FP(17,28.2),FP(17,31.4)),3.2),(frame(FP(13.9,31.4),FP(13.9,28.8)),2.6)):
    for y0,y1 in((-3.4,-.4),(.1,3.4),(3.9,7.4),(7.9,9.4)):dec(f,.25,L-.25,y0,y1,'white',.03,fit=False)
Z['zone']='arc'
wall(FP(17,28.2),FP(17,25.7),B0,7.55,.05,mo='white',mi=None,zo='arc',nav=True)     # stair right wall
sl=wall(FP(13.95,28.8),FP(13.95,25.9),B0,7.55,.12,mo='white',mi='white',zo='arc',zi='arc')
u=tuple(FI);v_=(-u[0],-u[1])
flight(*FP(14.75,25.9),*u,1.4,0,1.9,11,4.0);flight(*FP(16.2,29.9),*v_,1.4,1.9,3.8,11,4.0)
flight(*FP(16.2,29.9),*v_,1.4,-1.7,0,10,4.0);flight(*FP(14.75,25.9),*u,1.4,B0,-1.7,10,4.0)
for y in(1.9,-1.7):
    P=[FP(13.95,29.9),FP(16.95,29.9),FP(16.95,31.25),FP(13.95,31.25)];hpoly(P,y,'terrazzo',walk=True);hpoly(P,y-.25,'cream',up=False);a,b=FP(13.95,29.9),FP(16.95,29.9);quad((a[0],y-.25,a[1]),(b[0],y-.25,b[1]),(b[0],y,b[1]),(a[0],y,a[1]),'white')
R3=lambda s,w,y:(FP(s,w)[0],y,FP(s,w)[1])
rail(R3(15.46,25.95,.05),R3(15.46,29.9,1.9));rail(R3(15.54,29.9,1.9),R3(15.54,25.95,3.8));rail(R3(15.54,25.95,0),R3(15.54,29.9,-1.7),nav=False);rail(R3(15.46,29.9,-1.7),R3(15.46,25.95,B0),nav=False)
rail(R3(13.95,25.88,3.8),R3(15.5,25.88,3.8))
NAV.append((*FP(15.5,25.9),*FP(15.5,29.9),-3.6,7))
# upper stair to the roof: closed
Rb(14.0,15.4,25.95,26.05,3.8,7.5,'white',nav=False)
# ---------- balconies between tower and hall ----------
bp=[FP(13.9,28.8),(11.5,6.3),(9.0,6.3)]
for a,b in zip(bp,bp[1:]):
    for y,h in((G0-.3,1.25),(U0-.3,1.35),(7.35,.95)):
        wall(a,b,y,y+h,.15,mo='white',mi='white',zo='out',zi='arc');f=frame(a,b);L=np.hypot(b[0]-a[0],b[1]-a[1]);dec(f,0,L,y+h-.1,y+h,'pink',.02,fit=False)
# basement gate (open leaf) and jamb
def gridgate(a,b,y0,y1,nav=True):
    a,b=V(*a),V(*b);L=np.hypot(*(b-a));P=lambda t,y:(a[0]+(b[0]-a[0])*t,y,a[1]+(b[1]-a[1])*t);n=round(L/.13)
    for i in range(n+1):beam(P(i/n,y0),P(i/n,y1),.022,.022,'steel',dens=1)
    for y in(y0+.05,y0+.9,y0+1.35,y1):beam(P(0,y),P(1,y),.05,.04,'steel',dens=1)
    if nav:NAV.append((*a,*b,y0,y1))
g=[V(*x) for x in bp];gridgate(g[0]+(g[1]-g[0])*.02,g[0]+(g[1]-g[0])*.45,B0,-.65);gridgate(g[1]+(g[2]-g[1])*.98,g[1]+(g[2]-g[1])*.98+V(-.0,1.0)*1.05,B0,-.65);gridgate(g[1]+(g[2]-g[1])*.0+V(.0,0),g[1]+V(.35,-1.1),B0,-.65)
wall(bp[0],bp[1],-.65,-.3,.15,mo='white',mi='white',zo='out',nav=False);wall(bp[1],bp[2],-.65,-.3,.15,mo='white',mi='white',zo='out',nav=False)
# ---------- minaret ----------
Z['zone']='out';mc=FP(15.45,29.85);r=-math.radians(30)
box((mc[0],9.9,mc[1]),(3.1,.12,3.1),'pink',rot=r);hpoly([FP(13.9,28.3),FP(17,28.3),FP(17,31.4),FP(13.9,31.4)],9.9,'roofc')
wall(FP(17,28.2),FP(13.9,28.2),7.9,9.9,.05,mo='pink',mi=None,nav=False,caps=False) if 0 else None
Rb(13.9,17,28.25,28.3,7.9,9.9,'pink')
mw=1.22;Rb(15.45-mw,15.45+mw,29.85-mw,29.85+mw,10.0,20.0,'white')
for f in(frame(FP(15.45+mw,29.85+mw),FP(15.45-mw,29.85+mw)),frame(FP(15.45-mw,29.85-mw),FP(15.45+mw,29.85-mw)),frame(FP(15.45+mw,29.85-mw),FP(15.45+mw,29.85+mw)),frame(FP(15.45-mw,29.85+mw),FP(15.45-mw,29.85-mw))):
    for y0,y1 in((10.9,12.6),(13.2,16.1),(16.7,19.2)):dec(f,.86,1.58,y0,y1,'dark',.02,fit=False);dec(f,.92,1.52,y0+.06,y1-.06,'glass',.03,fit=False)
x,z=mc;cyl((x,20.0,z),1.1,.25,'beamp',cap='beamp',n=24)
for k in range(8):t=k*math.pi/4;box((x+.82*math.sin(t),20.25,z+.82*math.cos(t)),(.26,1.35,.26),'beamp',rot=t)
cyl((x,21.6,z),1.05,.12,'beamp',n=24,r2=1.2,cap='gold');hpoly([(x+1.05*math.sin(t),z+1.05*math.cos(t)) for t in np.linspace(0,6.283,24,endpoint=False)],21.6,'beamp',up=False)
lathe((x,21.72,z),[(1.02*math.cos(t),1.0*math.sin(t)) for t in np.linspace(0,1.5,9)],'gold')
def finial(x,y,z,k=1):lathe((x,y,z),[(a*k,b*k) for a,b in((.12,0),(.05,.18),(.2,.34),(.05,.5),(.14,.62),(.04,.75),(.09,.86),(.02,1.0),(.02,1.15))],'gold',n=12);patch(lambda u,v:(x+(.13+.035*math.cos(6.283*v)*math.sin(math.pi*u))*k*math.sin(.6+5.1*u),y+1.3*k-(.13+.035*math.cos(6.283*v)*math.sin(math.pi*u))*k*math.cos(.6+5.1*u),z+.035*k*math.sin(6.283*v)*math.sin(math.pi*u)),14,6,'gold')
finial(x,22.7,z)
cyl((dc[0],8.0,dc[1]),3.45,.55,'beamp',n=36);lathe((dc[0],8.5,dc[1]),[(3.35*math.cos(t),2.5*math.sin(t)) for t in np.linspace(0,1.54,12)],'gold',n=36);finial(dc[0],10.95,dc[1],1.6)
# ---------- hall walls ----------
def white_bays(f,L,bays,zone='out'):
    for c,w,hs in bays:
        a=[(c-w/2,-3.3),(c+w/2,-3.3)]+[(c+w/2*math.cos(t),5.7+w/2*1.0*math.sin(t)) for t in np.linspace(0,math.pi,17)];overlay(f,a,hs,'white',.035)
from shapely.geometry import LineString,box as sbox
def openwin(f,o):
    s0,s1,y0,y1,kd=o[:5];P=Polygon(outline(o[:5],20));I=P.buffer(-.055,join_style=2);c=(s0+s1)/2;w=.028;yc=y1-(s1-s0)/2
    bars=[LineString([(c,y0),(c,y1 if kd=='rect' else yc)]).buffer(w)]
    if kd=='arch':
        bars+=[LineString([(s0,yc),(s1,yc)]).buffer(w+.01)]+[LineString([(c,yc),(c+3*math.cos(a),yc+3*math.sin(a))]).buffer(w) for a in(math.radians(55),math.radians(125))]
    for b in bars:I=I.difference(b)
    hs=[[(p[0],p[1]) for p in g.exterior.coords[:-1]] for g in ([I] if I.geom_type=='Polygon' else I.geoms) if g.area>.01];z0=Z['zone'];E_=outline(o[:5],20)
    for off,zn,rv in((-.10,o[8],0),(-.145,o[7],1)):
        Z['zone']=zn;q=[wp(f,*p,off) for p in(E_[::-1] if rv else E_)];poly(q,'frame',holes=[[wp(f,*p,off) for p in h] for h in hs])
    for h in hs:
        for a,b in zip(h,h[1:]+h[:1]):
            Pq=[wp(f,*a,-.10),wp(f,*b,-.10),wp(f,*b,-.145),wp(f,*a,-.145)];poly(Pq,'frame',nolm=True);poly(Pq[::-1],'frame',nolm=True)
        ho=h if Polygon(h).exterior.is_ccw else h[::-1];poly([wp(f,*p,-.122) for p in ho],'glass',nolm=True)
    poly([wp(f,*p,-.16) for p in E_[::-1]],'bakelt',nolm=True)   # stands in for daylight during the bake only
    Z['zone']=z0
def add_win(f,ops):
    for o in ops:
        if len(o)<7:continue
        if len(o)>8 and o[8]=='arc':openwin(f,o);continue
        k=o[6];window(f,o[:5],k,{'warch':'warch_in','wrect':'wrect_in','wtrans':'wtrans_in','wgrille':'wrect_in'}[k],zi=o[7] if len(o)>7 else 'in',zo=o[8] if len(o)>8 else None)
# qibla wall
qw=[]
for c in(3.0,15.0):
    qw+=[(c-.95,c+.95,4.75,6.75,'arch',0,'warch'),(c-.95,c+.95,2.75,3.2,'rect',0,'wtrans'),(c-.95,c+.95,.95,2.45,'rect',0,'wrect')]
qb=[]
for c in(2.05,3.95,14.05,15.95):qb.append((c-.58,c+.58,-2.6,-.7,'rect',0,'wgrille','base'))
for c in(6.75,11.25):qb.append((c-.2,c+.2,-2.6,-.7,'rect',0,'wgrille','base'))
qf=wall((9,0),(-9,0),-3.9,-.3,.25,qb,mo='pink',mi='white',zo='out',zi='base');wall((9,0),(-9,0),-.3,8.95,.25,qw+[(7.4,10.6,.0,6.2,'rect',0)],mo='pink',mi='cream',zo='out',zi='in',zr='in')
add_win(qf,qw+qb);white_bays(qf,18,[(3,3.3,qw+qb),(15,3.3,qw+qb)])
dec(qf,.5,17.5,7.75,8.7,'white',.03,fit=False)
# mihrab bay: lattice pilasters, canopy, brick drum
for a,b in((5.35,6.55),(11.45,12.65)):
    p=frame((9,-1.65),(-9,-1.65));c=wp(p,(a+b)/2,0,0);box((c[0],-3.9,-.82),(b-a,10.9,1.64),'white',nav=True);dec(p,a+.07,b-.07,-3.4,6.9,'lattice',.02,fit=False)
    for X,fA,fB in((9-a,(9-a,0),(9-a,-1.65)),(9-b,(9-b,-1.65),(9-b,0))):
        pass
lf2=frame((3.65,0),(3.65,-1.65));dec(lf2,.25,1.55,-3.4,6.9,'lattice',.02,fit=False);rf2=frame((-3.65,-1.65),(-3.65,0));dec(rf2,.1,1.4,-3.4,6.9,'lattice',.02,fit=False)
box((0,7.0,-1.05),(7.6,.55,2.3),'white');
for k in range(12):box((-3.5+k*.636,6.88,-1.35),(.08,.13,1.8),'white')
A=lambda u,r:(r*math.cos(math.pi*u),-1.55-r*math.sin(math.pi*u))
patch(lambda u,v:(A(u,2.0)[0],-3.9+4.05*v,A(u,2.0)[1]),24,1,'pink');patch(lambda u,v:(A(u,2.03)[0],.15+6.5*v,A(u,2.03)[1]),28,1,'vbrick')
for X in(2.0,-2.0):quad(*( [(X,-3.9,0),(X,-3.9,-1.55),(X,6.65,-1.55),(X,6.65,0)] if X>0 else [(X,-3.9,-1.55),(X,-3.9,0),(X,6.65,0),(X,6.65,-1.55)]),'pink')
hpoly([(2.03,0),(2.03,-1.55)]+[A(u,2.03) for u in np.linspace(0,1,15)]+[(-2.03,-1.55),(-2.03,0)],6.65,'beamp')
_dr=[(2.05,0),(2.05,-1.55)]+[A(u,2.05) for u in np.linspace(0,1,9)[1:-1]]+[(-2.05,-1.55),(-2.05,0)]
NAV+=[(*a,*b,-4,6) for a,b in zip(_dr,_dr[1:])]
# niche inside: measured against the straight-on still (2028, 6 s)
Z['zone']='in'
NW,ND,NH=1.6,1.95,6.2
E=lambda t,k=1:(-NW*k*math.cos(math.pi*t),-ND*k*math.sin(math.pi*t))   # t 0..1 from left to right round the back
patch(lambda u,v:(E(u)[0],NH*v,E(u)[1]),32,1,'cream');patch(lambda u,v:(E(u,.988)[0],.2*v,E(u,.988)[1]),32,1,'tile')
nf=[(-NW,.25),(NW,.25)]+[E(1-u,1.01) for u in np.linspace(0,1,21)]
hpoly(nf,.02,'tile');hpoly(nf,NH,'cream',up=False)
hpoly([(-3.9,.24),(3.9,.24),(3.9,.98),(-3.9,.98)],.021,'tile')
NAV.append((-1.6,.12,1.6,.12,-1,5))
qi=frame((-9,.25),(9,.25))   # interior face looking toward -z : viewer inside, right = +x
poly([wp(qi,9-1.62,4.15,.03),wp(qi,9+1.62,4.15,.03),wp(qi,9+1.62,6.22,.03),wp(qi,9-1.62,6.22,.03)],'mspan',fit=(0,.008,1,.992))
for sg in(-1,1):q=[(sg*1.594,0,.25),(sg*1.594,0,0),(sg*1.594,NH,0),(sg*1.594,NH,.25)];poly(q if sg<0 else q[::-1],'cream')
hpoly([(-.9,-1.3),(.9,-1.3),(.9,-.3),(-.9,-.3)],NH-.02,'bakelt2',up=False,nolm=True)
patch(lambda u,v:(E(.045+.91*u,.985)[0],3.02+.66*v,E(.045+.91*u,.985)[1]),32,1,'mband',uv=(1,1))
for a in(6.5,10.92):dec(qi,a,a+.58,.14,6.72,'mcol',.06)
dec(qi,6.5,11.5,6.72,7.18,'mtop',.061);overlay(qi,[(7.08,.0),(10.92,.0),(10.92,6.72),(7.08,6.72)],[(7.4,10.6,-.1,6.2,'rect')],'white',.055)
box((0,2.2,-ND+.06),(.56,.46,.05),'dark');quad((-.28,2.2,-ND+.09),(.28,2.2,-ND+.09),(.28,2.66,-ND+.09),(-.28,2.66,-ND+.09),'mclock',fit=(0,0,1,1))
for sg in(-1,1):
    box((sg*2.71,0,.31),(.4,7.55,.12),'cream');box((sg*2.71,0,.32),(.42,.2,.13),'tile')
    box((sg*4.12,0,.6),(.44,7.55,.72),'cream',nav=True);box((sg*4.12,0,.61),(.46,.2,.73),'tile')
quad((-3.89,3.2,.92),(-3.89,3.2,.28),(-3.89,3.76,.28),(-3.89,3.76,.92),'fsubh',fit=(0,0,1,1)) if 0 else quad((-3.885,3.2,.93),(-3.885,3.2,.27),(-3.885,3.76,.27),(-3.885,3.76,.93),'fsubh',fit=(0,0,1,1))
for a,b in((1.65,4.3),(13.7,16.35)):dec(qi,a,b,3.35,3.98,'hfrieze',.05)
box((-3.35,.02,.5),(.42,.8,.36),'blk')   # speaker beside the mihrab
# the imam's mats lie in the curve of the mihrab
hpoly([(-1.3,-1.12),(.98,-1.12),(.98,.62),(-1.3,.62)],.034,'rugL',fit=(0,0,1,1));hpoly([(-.5,-.62),(.42,-.62),(.42,.0),(-.5,.0)],.042,'rugS',fit=(0,0,1,1))
# minbar: stairs climb from the mihrab side into a panelled box with a carved canopy
xa,xb,xc,zb,zf=1.0,1.8,2.88,.4,1.2;W_='mwood';PF=.78
box(((xa+xc)/2,.02,zf-.03),(xc-xa,.36,.06),W_);box(((xa+xc)/2,.02,zb+.03),(xc-xa,.36,.06),W_)
for i,h in enumerate((.2,.4,.59)):w=(xb-xa)/3;box((xa+w*(i+.5),.02,(zb+zf)/2),(w,h-.02,zf-zb-.12),W_)
box(((xb+xc)/2,.02,(zb+zf)/2),(xc-xb,PF-.02,zf-zb-.1),W_)
def slab(p,q,h0,h1,th=.05):   # box side between two points
    a,b=np.array(p,float),np.array(q,float);d=b-a;L=math.hypot(*d);n=(-d[1]/L*th,d[0]/L*th);P0=[p,q,(q[0]-n[0],q[1]-n[1]),(p[0]-n[0],p[1]-n[1])]
    c=((p[0]+q[0])/2-n[0]/2,(p[1]+q[1])/2-n[1]/2);box((c[0],h0,c[1]),(L,h1-h0,th),W_,rot=-math.atan2(d[1],d[0]))
slab((xb,zf),(xc,zf),.38,1.5);slab((xc,zf),(xc,zb),.02,1.5);slab((xc,zb),(xb,zb),.38,1.5)
def moulding(a,b,y0,y1,o):   # raised frame round a panel
    f=frame(a,b);L=math.hypot(b[0]-a[0],b[1]-a[1])
    for s0,s1,u0,u1 in((.03,.12,y0,y1),(L-.12,L-.03,y0,y1),(.12,L-.12,y0,y0+.09),(.12,L-.12,y1-.09,y1)):
        p,q=wp(f,(s0+s1)/2,0,o/2)[::2],0;box((p[0],u0,p[1]),(s1-s0,u1-u0,o),'mwoodd',rot=-math.atan2(b[1]-a[1],b[0]-a[0]))
moulding((xb,zf),(xc,zf),.4,1.48,.035);moulding((xc,zf),(xc,zb),.4,1.48,.03)
for x in(xb+.04,xc-.04):
    for z in(zf-.04,zb+.04):box((x,1.5,z),(.075,1.42,.075),W_)
box(((xb+xc)/2,2.78,(zb+zf)/2),(xc-xb+.1,.17,zf-zb+.1),W_)
def carved(a,b,o):
    f=frame(a,b);L=math.hypot(b[0]-a[0],b[1]-a[1]);T=[(0,2.95),(L,2.95)]+[(L*(1-t),3.05+.22*math.sin(math.pi*t)**.8+.05*math.exp(-((t-.5)/.13)**2)) for t in np.linspace(0,1,19)]
    poly([wp(f,*p,o) for p in T],'mcrest',fit=(0,0,1,1));poly([wp(f,*p,o-.05) for p in T[::-1]],W_)
    g=frame(b,a)
    for F_,O_ in((f,o-.03),(g,-(o-.05))):poly([wp(F_,.07,2.34,O_),wp(F_,L-.07,2.34,O_),wp(F_,L-.07,2.79,O_),wp(F_,.07,2.79,O_)],'mlamb',fit=(0,.01,1,.99))
carved((xb-.05,zf+.05),(xc+.05,zf+.05),0);carved((xc+.05,zf+.05),(xc+.05,zb-.05),0);carved((xb-.05,zb-.05),(xb-.05,zf+.05),0)
# sloping book rest on the front edge
f=frame((xb-.06,0),(xc-.12,0));L=xc-xb-.06;bk=[(1.62,zf-.32),(1.53,zf+.1)]
for dy,fl in((0,0),(-.045,1)):
    q=[(xb-.06,bk[1][0]+dy,bk[1][1]),(xc-.12,bk[1][0]+dy,bk[1][1]),(xc-.12,bk[0][0]+dy,bk[0][1]),(xb-.06,bk[0][0]+dy,bk[0][1])];poly(q if not fl else q[::-1],W_)
quad((xb-.06,1.485,zf+.1),(xc-.12,1.485,zf+.1),(xc-.12,1.555,zf+.1),(xb-.06,1.555,zf+.1),W_)
for x in(xb-.06,xc-.12):q=[(x,1.485,zf+.1),(x,1.575,zf-.32),(x,1.62,zf-.32),(x,1.53,zf+.1)];poly(q,W_);poly(q[::-1],W_)
# turned balusters and sloping hand rails
BP=[(.036,0),(.036,.2),(.018,.23),(.03,.27),(.018,.31),(.032,.42),(.026,.6),(.017,.7),(.03,.74),(.018,.78),(.034,.82),(.034,1)]
for z in(zf-.04,zb+.04):
    ry=lambda x:1.08+(x-xa)*.42
    for i in range(5):
        x=xa+.05+i*(xb-xa-.06)/4.6;y0=.38;h=ry(x)-y0-.03;lathe((x,y0,z),[(a*(1.35 if i==0 else 1),b*h) for a,b in BP],W_,n=8)
    beam((xa+.03,ry(xa),z),(xb,ry(xb),z),.075,.085,W_,ud=None)
    cyl((xa+.05,1.05,z),.045,.1,W_,n=10,cap=W_);lathe((xa+.05,1.15,z),[(.02,0),(.045,.04),(.04,.09),(0,.12)],W_,n=10)
# chair on the platform, and a small stand carrying the microphone
cx,cz=2.52,.68;box((cx,PF+.4,cz),(.46,.08,.44),'blk');box((cx,PF+.55,cz-.2),(.44,.5,.07),'blk');cyl((cx,PF+.05,cz),.03,.36,'metal',n=8)
for k in range(5):t=k*2*math.pi/5;beam((cx,PF+.09,cz),(cx+.24*math.sin(t),PF+.06,cz+.24*math.cos(t)),.035,.03,'blk')
for sx in(-1,1):box((cx+sx*.25,PF+.62,cz-.0),(.045,.04,.3),'blk');box((cx+sx*.25,PF+.42,cz),(.035,.2,.05),'blk')
sx_,sz_=2.08,.86;cyl((sx_,PF,sz_),.14,.03,W_,n=16,cap=W_);cyl((sx_,PF+.03,sz_),.025,.72,W_,n=10);cyl((sx_,PF+.75,sz_),.17,.035,W_,n=20,cap=W_);hpoly([(sx_+.17*math.sin(t),sz_+.17*math.cos(t)) for t in np.linspace(0,6.283,20,endpoint=False)],PF+.75,W_,up=False)
cyl((sx_,PF+.785,sz_),.06,.03,'blk',n=14,cap='blk');beam((sx_,PF+.8,sz_),(sx_+.02,PF+1.12,sz_-.03),.012,.012,'metal') if 0 else cyl((sx_,PF+.81,sz_),.007,.3,'metal',n=6);lathe((sx_,PF+1.1,sz_),[(.008,0),(.02,.02),(.022,.08),(.012,.115),(0,.12)],'blk',n=10)
for a,b in(((xa,zf),(xc,zf)),((xc,zf),(xc,zb)),((xc,zb),(xa,zb)),((xa,zb),(xa,zf))):NAV.append((*a,*b,0,3))
# side walls: gf + basement part then upper part
def sidewall(sgn):
    X=9*sgn;g=lambda z:(z if sgn<0 else 24-z);A,B=((X,0),(X,24)) if sgn<0 else ((X,24),(X,0))
    f=frame(A,B);c3=g(3.0);ext=5.6 if sgn<0 else 6.3
    lo=[(g(7.9)-.85,g(7.9)+.85,0,2.2,'rect',1)]
    glo=[(c3-.75,c3+.75,.95,2.45,'rect',0,'wrect'),(c3-.75,c3+.75,2.75,3.2,'rect',0,'wtrans'),(g(7.9)-.85,g(7.9)+.85,2.55,2.95,'rect',0,'wtrans','in','arc')]
    for z in(11.6,16.2):glo+=[(g(z)-1.05,g(z)+1.05,.95,2.35,'rect',0,'wrect','in','arc'),(g(z)-1.05,g(z)+1.05,2.55,2.95,'rect',0,'wtrans','in','arc')]
    up=[(c3-.8,c3+.8,4.75,6.75,'arch',0,'warch'),(g(7.9)-.9,g(7.9)+.9,4.6,6.6,'arch',0,'warch','in','arc')]
    for z in(15.6,):up.append((g(z)-.9,g(z)+.9,4.6,6.6,'arch',0,'warch','in','arc'))
    dr=(g(21.9)-.8,g(21.9)+.8,3.8,6.3,'arch',1)
    # exterior-lit part and corridor part are split for lighting
    za,zb=ext,19.5
    def part(z0,z1,y0,y1,ops,zo,mo,mi='cream',zi='in'):
        a,b=sorted((g(z0),g(z1)));o=[(q[0]-a,q[1]-a,*q[2:6]) for q in ops if q[0]>=a-1e-6 and q[1]<=b+1e-6]
        P=lambda s:(X,s if sgn<0 else 24-s);wall(P(a),P(b),y0,y1,.25,o,mo=mo,mi=mi,zo=zo,zi=zi,caps=False,zr='in')
    part(0,ext,-.3,8.95,glo[:2]+up[:1],'out','pink');part(ext,19.5,-.3,3.65,lo+glo[2:],'arc','white');part(ext,24,3.65,7.75,up[1:]+[dr],'arc','white');part(ext,24,7.75,8.95,[],'out','pink')
    add_win(f,glo+up)
    bw=(c3-.75,c3+.75,-2.6,-.7,'rect',0,'wgrille','base');part(0,ext,-3.9,-.3,[bw],'out','pink',mi='white',zi='base');add_win(f,[bw])
    a=[(c3-1.5,-3.3),(c3+1.5,-3.3)]+[(c3+1.5*math.cos(t),5.7+1.5*math.sin(t)) for t in np.linspace(0,math.pi,17)];Z['zone']='out';overlay(f,a,glo+up+[bw],'white',.035);e0,e1=sorted((g(0.4),g(ext-.1)));dec(f,e0,e1,7.75,8.7,'white',.03,fit=False);Z['zone']='arc'
    # arch trims + jali strips along the corridor, upstairs
    for z in(15.6,7.9):ring(f,(g(z)-1.05,g(z)+1.05,4.1,6.75,'arch'),.12,'cream',.03) if z!=7.9 else 0
    for z in(10.4,13.1,18.1,19.8):dec(f,g(z)-.33,g(z)+.33,3.86,7.2,'jali',.03,fit=False)
    for z in(9.6,14.0,18.6):dec(f,g(z)-.22,g(z)+.22,.12,3.3,'column',.03)
    # doors: leaves open into corridor/hall
    k=1 if sgn<0 else -1
    box((X+sgn*.45,0.02,7.05),(.85,2.15,.06),'doord',rot=0,mt='mahog');box((X+sgn*.45,0.02,8.75),(.85,2.15,.06),'doord',mt='mahog')
    ring(f,lo[0],.09,'mahog',.02);dq=(g(21.9)-.8,g(21.9)+.8,3.8,6.3,'arch');ring(f,dq,.1,'mahog',.02)
    for z,k in((21.1,-1),(22.7,1)):   # panelled half-arch leaves, hinged at the jambs and standing open into the corridor
        an=math.radians(18);e=(X+sgn*(.12+.8*math.cos(an)),z+k*.8*math.sin(an));h=(X+sgn*.12,z)
        A=[(0,3.82),(.8,3.82)]+[(.8*math.cos(t),5.48+.8*math.sin(t)) if 0 else (.8-.8*math.sin(t),5.48+.8*math.cos(t)) for t in np.linspace(0,math.pi/2,9)]
        fr2=frame(h,e);poly([wp(fr2,*q,.025) for q in A],'d_arch',fit=(0,0,1,1));fr3=frame(e,h);poly([wp(fr3,.8-q[0],q[1],.025) for q in A[::-1]],'d_arch',fit=(0,0,1,1))
    dec(f,g(21.9)-1.1,g(21.9)+1.1,6.75,7.05,'bfrieze',.03)
    # interior green frieze along the double height part
    fi=frame((X-sgn*.25,10),(X-sgn*.25,0)) if sgn<0 else frame((X-sgn*.25,0),(X-sgn*.25,10))
    Z['zone']='in'
    for a,b in((.4,3.1),(3.4,6.1),(6.6,9.6)):dec(fi,a,b,3.15,3.8,'hfrieze',.04)
    Z['zone']='arc'
    # ledge
    if 1:
        Z['zone']='out';box((X+sgn*.2,-.28,(ext-.4)/2-.2),(.7,.14,ext+.4),'pink');box((X-sgn*1.0,-.28,-.2),(2.4,.14,.7),'pink');Z['zone']='arc'
sidewall(-1);sidewall(1)
# ---------- men's rear wall (veranda side) ----------
Z['zone']='arc'
rw=[(9-2.05,9-.35,0,2.2,'rect',0),(9+.35,9+2.05,0,2.2,'rect',0)]
gw=[(1.8,4.2,.95,2.35,'rect',0,'wrect','in','arc'),(13.8,16.2,.95,2.35,'rect',0,'wrect','in','arc'),(1.8,4.2,2.55,2.95,'rect',0,'wtrans','in','arc'),(13.8,16.2,2.55,2.95,'rect',0,'wtrans','in','arc'),(6.95,8.65,2.45,2.9,'rect',0,'wtrans','in','arc'),(9.35,11.05,2.45,2.9,'rect',0,'wtrans','in','arc')]
rf_=wall((-9,19.5),(9,19.5),0,3.5,.25,[(6.95,8.65,0,2.2,'rect',1)]+rw[1:]+gw,mo='white',mi='cream',zo='arc',zi='in',caps=False)
add_win(rf_,gw);dec(rf_,9.35,11.05,0,2.2,'doorb',-.04);Z['zone']='in';ri=frame((9,19.25),(-9,19.25))
dec(ri,6.95,8.65,0,2.2,'doord',.01);
for a,b in((5.4,5.75),(12.25,12.6)):dec(ri,a,b,.12,3.2,'column',.03)
Z['zone']='arc'
for a in(5.35,12.3):dec(rf_,a,a+.4,.12,3.2,'column',.03)
box((-2.4,.02,19.95),(.06,2.15,.85),'doorb',mt='mahog');box((-.0-.0,.02,19.95),(.06,2.15,.85),'doorb',mt='mahog')
# columns
for X in(-9,-3.1,3.1,9):
    box((X,0,24),(.62,3.5,.62),'beamp',nav=True);box((X,0,24),(.7,.14,.7),'tile')
beam((-9.3,3.8,24),(9.3,3.8,24),.4,.75,'pink')
for X in(-3.1,3.1):beam((X,3.5,19.5),(X,3.5,24),.32,.4,'beamp')
beam((9,3.5,24),(*[FP(17,20)[0],3.5,FP(17,20)[1]],),.3,.35,'beamp')
Z['zone']='in'
PZ=4.8   # two rows of pillars, as in the footage: a free row near the dome (floor to roof) and a row under the edge of the ladies' floor
for X in(-3.1,3.1):
    cyl((X,0,PZ),.33,7.55,'pillar',nav=True,n=24);cyl((X,0,PZ),.37,.16,'tile',n=24)
    cyl((X,0,10.0),.33,3.5,'pillar',nav=True,n=24);cyl((X,0,10.0),.37,.16,'tile',n=24)
    cyl((X,3.5,10.0),.33,4.05,'pillar',nav=True,n=24);cyl((X,3.8,10.0),.37,.14,'tile',n=24)
    cyl((X,3.8,17.2),.33,3.75,'pillar',nav=True,n=24);cyl((X,3.8,17.2),.37,.14,'tile',n=24)
    beam((X,3.5,10.2),(X,3.5,19.3),.32,.38,'cream');beam((X,7.55,10),(X,7.55,23.8),.32,.38,'cream');beam((X,7.55,.2),(X,7.55,10),.32,.35,'cream')
for z in(PZ,10.0,17.2):beam((-8.75,7.55,z),(8.75,7.55,z),.32,.42,'cream')
beam((-8.75,3.52,10.05),(8.75,3.52,10.05),.34,.42,'cream')
# mezzanine edge: solid upstand + glazing overlooking the men's hall
wall((9,10.0),(-9,10.0),3.2,4.55,.22,mo='white',mi='cream',zo='in',caps=False)
ge=frame((9,10.0),(-9,10.0))
for a,b in((.25,5.55),(6.3,11.7),(12.45,17.75)):
    Z['zone']='in';P=[(a,4.55),(b,4.55),(b,6.1),(a,6.1)];poly([wp(ge,*p,-.1) for p in P],'glass',nolm=True)
    for y in(4.55,6.1,7.1):c=wp(ge,(a+b)/2,y,-.1);box((c[0],y-.03,c[2]),(b-a,.07,.07),'frame')
    n=5
    for i in range(n+1):
        c=wp(ge,a+(b-a)*i/n,0,-.1);box((c[0],6.1,c[2]),(.06,1.0,.06),'frame')
        if i in(0,n):box((c[0],4.55,c[2]),(.06,1.6,.06),'frame')
    for i in range(n):
        s0,s1=a+(b-a)*(i+.05)/n,a+(b-a)*(i+.95)/n;q=[wp(ge,s0,6.18,.28),wp(ge,s1,6.18,.28),wp(ge,s1,7.02,-.05),wp(ge,s0,7.02,-.05)];poly(q,'glass',nolm=True)
        for u,w in((0,1),(1,2),(2,3),(3,0)):beam(q[u],q[w],.04,.04,'frame',dens=1)
NAV.append((-9,9.95,9,9.95,3.5,7.5))
# ladies' front wall (over the forecourt)
Z['zone']='arc';uw=[(c-1,c+1,4.75,6.85,'arch',0,'warch','in','arc') for c in(3.0,9.0,15.0)]
uf=wall((-9,24),(9,24),3.8,8.95,.25,uw,mo='white',mi='cream',zo='arc',zi='in',caps=False);add_win(uf,uw)
for c in(3.0,9.0,15.0):ring(uf,(c-1.45,c+1.45,4.45,7.2,'arch'),.16,'pink',.03)
for a,b in((0,.3),(5.6,6.2),(11.8,12.4),(17.7,18)):dec(uf,a,b,3.8,7.6,'pink',.05,fit=False)
dec(uf,6.4,11.6,3.95,4.42,'bfrieze',.06);dec(uf,0,18,7.5,7.9,'pink',.05,fit=False)
Z['zone']='out';dec(uf,.3,17.7,8.0,8.8,'white',.03,fit=False)
# ---------- forecourt roof ----------
fc=Polygon([FP(0,.3),FP(FWi,.3),FP(FWi,13.0),FP(18.2,12.9),(9,24.0),(-9,24.0),(-12,23.9)]).buffer(0)
Z['zone']='arc';hpoly(list(fc.exterior.coords)[:-1],8.02,'sheet',up=False,dens=1);Z['zone']='out';hpoly(list(fc.exterior.coords)[:-1],8.1,'roofc',dens=1);Z['zone']='arc'
for k in range(13):
    w=1.2+k*1.0;l=LineString([FP(-2,w),FP(24,w)]).intersection(fc)
    if l.is_empty or l.length<.5:continue
    (x0,z0),(x1,z1)=l.coords[0],l.coords[-1];beam((x0,7.7,z0),(x1,7.7,z1),.14,.34,'beamr',dens=2)
    for j in range(int(l.length/1.4)):
        t=(j+.5)*1.4/l.length;a=(x0+(x1-x0)*t,z0+(z1-z0)*t);b=(x0+(x1-x0)*min(1,t+.5/l.length),z0+(z1-z0)*min(1,t+.5/l.length));beam((a[0],8.0,a[1]),(b[0],7.72,b[1]),.05,.05,'sheet',dens=1)
rk=frame(FP(FWi-.28,0),FP(FWi-.28,13))
# upper gallery parapet
wall(FP(18.2,12.95),FP(FWi-.28,13.15),3.45,4.95,.18,mo='white',mi='white',zo='arc') if 0 else None
def lowwall(a,b,y0,y1,t=.16,m='white'):
    wall(a,b,y0,y1,t,mo=m,mi=m,zo='arc',zi='arc')
lowwall((9.15,24.0),FP(18.2,12.95),3.45,4.9);lowwall(FP(18.2,12.95),FP(FWi-.25,13.2),3.45,4.9)
beam((9.2,7.55,23.9),(*[FP(FWi-.3,13.2)[0],7.55,FP(FWi-.3,13.2)[1]],),.3,.4,'beamp')
for w in(16.2,19.4,22.6):
    l=LineString([FP(8,w),FP(FWi,w)]).intersection(upR)
    if l.length>1:
        (x0,z0),(x1,z1)=(l.coords[0],l.coords[-1]) if l.geom_type=='LineString' else (l.geoms[0].coords[0],l.geoms[0].coords[-1])
        for y in(7.55,3.5):beam((x0,y,z0),(x1,y,z1),.3,.35,'beamp')
for z in(8.6,11.7,14.7,17.8,20.9):
    for y in(7.55,3.5):beam((-11.75,y,z),(-9,y,z),.28,.32,'beamp')
hpoly([(-12,5.6),(-9,5.6),(-9,19.5),(-12,19.5)],3.49,'ceil',up=False)
# shoe racks
def rack(x,z,L,rot,y=0,h=1.35):
    c,s=math.cos(rot),math.sin(rot);box((x,y,z),(L,h,.34),'dark',rot=rot,nav=True)
    for i in range(6):o=.175;box((x+o*s,y+.12+i*.21,z+o*c),(L-.08,.03,.02),'wood',rot=rot,dens=2)
p=FP(20.45,6.9);rack(p[0],p[1],1.6,-math.radians(30)-math.pi/2);p=FP(20.45,12.9);rack(p[0],p[1],1.7,-math.radians(30)-math.pi/2)
rack(-11.45,19.6,3.2,math.pi/2,U0);rack(-9.42,19.0,1.5,math.pi/2,U0,1.1);rack(9.5,10.7,1.4,-math.pi/2+math.pi,U0,1.1) if 0 else None
p=FP(16.78,20.6);rack(p[0],p[1],1.6,-math.radians(30)-math.pi/2,U0,1.1)
# ---------- stair 1 (forecourt, left) ----------
s1=flight(*FP(6.3,5.1),*v_,1.4,0,1.9,11,3.35);P=[FP(5.6,.3),FP(7.0,.3),FP(7.0,1.75),FP(5.6,1.75)];hpoly(P,1.9,'terrazzo',walk=True);hpoly(P,1.6,'cream',up=False)
flight(*FP(5.6,1.02),-FA[0],-FA[1],1.45,1.9,3.8,11,3.6);a,b=FP(7.0,1.75),FP(7.0,.3)
for q in((FP(5.6,1.75),FP(7.0,1.75)),(b,a)):quad((q[0][0],1.6,q[0][1]),(q[1][0],1.6,q[1][1]),(q[1][0],1.9,q[1][1]),(q[0][0],1.9,q[0][1]),'white')
rail(R3(7.0,5.1,0),R3(7.0,1.75,1.9));rail(R3(5.6,5.1,0),R3(5.6,1.78,1.9));rail(R3(7.0,1.75,1.9),R3(7.0,.32,1.9));rail(R3(5.6,1.75,1.9),R3(2.0,1.75,3.8));rail(R3(2.0,1.78,3.8),(-9,3.8,24.1))
NAV.append((*FP(5.6,1.75),*FP(2.0,1.75),-.2,3.7));NAV.append((*FP(2,.3),*FP(2,1.75),-.2,3.3))
lowwall((-12.0+.28,23.9),(-11.72,23.7),3.8,3.85) if 0 else None
Z['zone']='arc'
cs0,cs1,cw0,cw1,ch_=2.75,5.35,1.95,3.8,2.65
K=dict(mo='white',mi='cream',zo='arc',zi='in')
mf=wall(FP(cs1,cw1),FP(cs0,cw1),0,ch_,.1,[(.25,1.12,0,2.1,'rect',1),(1.4,2.35,1.0,2.05,'rect',0)],**K);ring(mf,(.25,1.12,0,2.1,'rect'),.08,'mahog',.03)
window(mf,(1.4,2.35,1.0,2.05,'rect'),'wrect','wrect_in',off=-.03,off2=-.07,zi='in',zo='arc')
wall(FP(cs1,cw0),FP(cs1,cw1),0,ch_,.1,**K);wall(FP(cs0,cw1),FP(cs0,cw0),0,ch_,.1,**K);wall(FP(cs0,cw0),FP(cs1,cw0),0,ch_,.1,**K)
rr_=[FP(cs0,cw0),FP(cs1,cw0),FP(cs1,cw1),FP(cs0,cw1)];hpoly(rr_,ch_+.02,'white');Z['zone']='in';hpoly(rr_,ch_-.05,'ceil',up=False);hpoly(rr_,.006,'tile')
dec(mf,1.3,2.42,2.14,2.44,'p_manager',.03)
def Fd(s_,w_,sz,y,m,**k):c=FP(s_,w_);box((c[0],y,c[1]),sz,m,rot=-math.radians(30),**k)
Fd(3.55,2.55,(1.15,.04,.6),.72,'desk');Fd(3.55,2.55,(1.1,.72,.55),0,'desk',nav=True);Fd(3.55,2.18,(.42,.05,.36),.43,'chair');Fd(3.55,2.06,(.42,.42,.04),.5,'chair');Fd(3.4,2.5,(.36,.27,.04),.76,'blk')
c_=FP(4.05,2.85);hpoly([FP(3.6,2.75),FP(4.4,2.75),FP(4.4,2.95),FP(3.6,2.95)],ch_-.07,'tube',up=False);Z['zone']='arc'
# ceiling lights by the stairs and the washroom doors on every floor
for y in(-.3,3.5,7.55):
    for s_,w_ in((17.55,24.8),(15.3,23.6),(15.9,20.6)):
        c=FP(s_,w_);cyl((c[0],y-.07,c[1]),.17,.07,'frame',n=12);hpoly([(c[0]+.15*math.sin(t),c[1]+.15*math.cos(t)) for t in np.linspace(0,2*math.pi,12,endpoint=False)],y-.075,'lampw',up=False)
# hanging lanterns / fans / lights
def lantern(x,z,y):cyl((x,y+.42,z),.012,.45,'frame',n=5);cyl((x,y+.3,z),.09,.12,'frame',n=8,r2=.04);cyl((x,y,z),.05,.3,'lamp',n=8,r2=.1)
for X in(-6,0,6):lantern(X,21.7,2.55)
for s,w in((7,8),(11,7),(15,8),(18.5,6)):lantern(*FP(s,w),6.6)
def fan(x,z,y):
    cyl((x,y-.35,z),.02,.35,'metal',n=6);cyl((x,y-.45,z),.12,.12,'metal',n=12,cap='metal')
    for k in range(3):t=k*2.094+x;a=(x+.12*math.sin(t),z+.12*math.cos(t));b=(x+.72*math.sin(t),z+.72*math.cos(t));beam((a[0],y-.38,a[1]),(b[0],y-.40,b[1]),.15,.015,'metal',dens=2)
def disc(x,z,y,r=.13,m='lamp'):hpoly([(x+r*math.sin(t),z+r*math.cos(t)) for t in np.linspace(0,2*math.pi,10,endpoint=False)],y,m,up=False,nolm=True)
Z['zone']='in'
for X in(-6,0,6):
    for z in(12.6,17.3):fan(X,z,3.5)
    for z in(13.6,20.5):fan(X,z,7.55)
    for z in(11.2,14,16.2,18.6):disc(X+1.3,z,3.49)
    for z in(11.3,15,18.6,22.4):disc(X+1.5,z,7.54,.16);disc(X-1.5,z,7.54,.16)
for X in(-7.6,-5,5,7.6):
    for z in(1.6,4.6,7.6):disc(X,z,7.54,.16)
# chandelier
def ringm(c,r,h,w,m):cyl(c,r,h,m,n=30);patch(lambda u,v:(c[0]+(r-w)*math.sin(-2*math.pi*u),c[1]+h*v,c[2]+(r-w)*math.cos(-2*math.pi*u)),30,1,m);hpoly([(c[0]+r*math.sin(t),c[2]+r*math.cos(t)) for t in np.linspace(0,2*math.pi,30,endpoint=False)],c[1],m,up=False,holes=[[(c[0]+(r-w)*math.sin(t),c[2]+(r-w)*math.cos(t)) for t in np.linspace(0,2*math.pi,30,endpoint=False)]])
mat('brass',None,(.42,.32,.16),gloss=.4)
ringm((0,5.75,dc[1]),1.25,.2,.14,'brass');ringm((0,5.35,dc[1]),.62,.17,.1,'brass')
for k in range(20):t=k*math.pi/10;x,z=1.18*math.sin(t),dc[1]+1.18*math.cos(t);cyl((x,5.55,z),.012,.2,'frame',n=4);cyl((x,5.38,z),.035,.17,'lamp',n=7,r2=.06)
for k in range(10):t=k*math.pi/5;x,z=.56*math.sin(t),dc[1]+.56*math.cos(t);cyl((x,5.0,z),.035,.17,'lamp',n=7,r2=.06);cyl((x,5.17,z),.012,.2,'frame',n=4)
for k in range(8):t=k*math.pi/4;beam((1.15*math.sin(t),5.95,dc[1]+1.15*math.cos(t)),(.05*math.sin(t),7.3,dc[1]+.05*math.cos(t)),.015,.015,'frame',dens=1)
cyl((0,7.2,dc[1]),.03,2.9,'frame',n=6)
for X in(-5.9,0,5.9):   # small lanterns between the free-standing pillars and the Qibla wall
    ringm((X,5.7,2.5),.3,.1,.05,'brass');cyl((X,5.8,2.5),.012,1.75,'frame',n=5)
    for k in range(6):t=k*math.pi/3;cyl((X+.27*math.sin(t),5.55,2.5+.27*math.cos(t)),.03,.15,'lamp',n=6,r2=.05)
# wall fans on the big columns
for X,ZC in((-3.1,9.7),(3.1,9.7),(-3.1,PZ-.3),(3.1,PZ-.3)):
    for sd in(-1,1):
        cx,cz=X+sd*.62,ZC;beam((X+sd*.3,3.0,ZC+.3),(cx,2.95,ZC+.15),.05,.05,'blk');patch(lambda u,v:(cx+.36*v*math.cos(2*math.pi*u),2.95+.36*v*math.sin(2*math.pi*u),cz-.02),18,1,'blk') if 0 else None
        for k in range(18):t=k*math.pi/9;beam((cx+.06*math.cos(t),2.95+.06*math.sin(t),cz-.1),(cx+.36*math.cos(t),2.95+.36*math.sin(t),cz-.02),.012,.012,'blk',dens=1)
        for k in range(16):t=k*math.pi/8;u=t+math.pi/8;beam((cx+.36*math.cos(t),2.95+.36*math.sin(t),cz-.02),(cx+.36*math.cos(u),2.95+.36*math.sin(u),cz-.02),.018,.018,'blk',dens=1)
        for k in range(3):t=k*2.094+.4;poly([(cx,2.95,cz),(cx+.3*math.cos(t),2.95+.3*math.sin(t),cz+.03),(cx+.3*math.cos(t+.6),2.95+.3*math.sin(t+.6),cz-.03)],'blk')
        box((cx,2.87,cz+.1),(.14,.16,.2),'blk')
# benches, bookshelves, extinguishers
box((8.45,0,4.2),(.45,.42,2.6),'mahog',nav=True);box((-8.45,0,12.5),(.4,.36,2.6),'dark',nav=True);box((-8.45,U0,15.6),(.42,.42,2.6),'mahog',nav=True)
for i in range(16):
    for y,z0,X in((.36,11.35,-8.45),(U0+.42,14.55,-8.45)):
        if (i*7)%5!=0:box((X,y,z0+i*.135),(.2,.2+.03*(i%3),.05),'book' if i%3 else 'book2')
def ext(x,y,z):cyl((x,y,z),.075,.42,'red',n=10,cap='blk');box((x,y+.42,z),(.05,.1,.12),'blk')
ext(-8.62,.7,9.3);ext(8.6,.7,9.4);ext(8.6,U0+.7,19.6);ext(-8.6,U0+.7,19.6)
box((-8.72,U0+1.5,17.0),(.03,.75,.55),'mahog');box((-8.70,U0+1.56,17.0),(.02,.63,.43),'paper')
# ---------- basement ----------
Z['zone']='base'
lob=[(9.0,6.2),(11.5,6.2),FP(13.95,28.9),FP(13.95,25.9),FP(16.95,25.9),FP(17,25.75),FP(18.2,25.75),FP(18.2,23.9),FP(17.1,23.9),FP(17.1,21.9)]
hpoly(lob+[(9.0,13.6)],B0,'terrazzo',walk=True);hpoly(lob+[(9.0,13.6)],-.3,'ceil',up=False)
wl=[FP(16.95,20.5),FP(13.9,20.5)];wall(wl[0],(9.0,15.24),B0,-.3,.1,mo=None,mi='white') if 0 else None
a,b=FP(17.0,21.9),(9.0,13.6);wall(b,a,B0,-.3,.12,mo='white',mi=None) if 0 else None
# closing wall seen from the lobby (viewer looks toward the car park side)
wall(a,b,B0,-.3,.12,mo='white',mi=None) if 0 else quad((a[0],B0,a[1]),(b[0],B0,b[1]),(b[0],-.3,b[1]),(a[0],-.3,a[1]),'white') if 0 else None
def facing(a,b,to,y0,y1,m):
    n=V(-(b[1]-a[1]),b[0]-a[0]);
    if n@(V(*to)-V(*a))<0:a,b=b,a
    quad((a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1]),m);NAV.append((*a,*b,y0,y1))
facing(a,b,(11,11),B0,-.3,'white')
hpoly(list(foot.exterior.coords)[:-1],B0-.02,'conc',dens=1)
# partitions. Walking in from the lobby (heading -x): right = imam, GMSA, library ; ahead = conference ; left = Muslicom
bz0,bz1=7.0,8.8;XL=-5.0;LX=.9;MX=(-4.85,6.0);MZ=14.9
def pwall(A,B,ops=(),t=.15):return wall(A,B,B0,-.3,t,ops,mo='white',mi='white',zo='base',zi='base',caps=True)
doors=lambda L:[(c-.45,c+.45,B0,B0+2.1,'rect',1) for c in L]
q1=pwall((XL,bz0),(9.0,bz0),doors([1.6,6.2,12.2]))
q2=pwall((9.0,bz1),(XL,bz1),doors([6.0]));dec(q2,3.2,3.75,B0+1.2,B0+1.85,'paper',.02,fit=False);ext(5.0,B0+.8,bz1-.12)
q3=pwall((XL,bz1),(XL,bz0),doors([.95]))
facing((9.0,bz1),(9.0,13.6),(11,11),B0,-.3,'white')
hd=wall((9.0,bz1),(9.0,6.3),B0,-.3,.15,[(.12,bz1-bz0-.12,B0,B0+2.45,'rect',1)],mo='white',mi='white',zo='base',zi='base')
def rect(x0,x1,z0,z1):
    r=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)];hpoly(r,B0,'tile',walk=True);hpoly(r,-.3,'ceilb',up=False)
rect(XL,9,bz0,bz1);rect(5.4,9,.25,bz0);rect(LX,5.4,.25,bz0);rect(-9,LX,.25,bz0);rect(-11.7,XL,bz0,11.9);rect(-11.7,-9,5.8,bz0);rect(MX[0],MX[1],bz1,MZ)
for x in(5.4,LX):pwall((x,.25),(x,bz0-.15))
pwall((-9,bz0),(XL,bz0))
facing((-9,.25),(-9,bz0),(-7,3),B0,-.3,'white');facing((-9.02,5.8),(-9.02,bz0),(-11,6.5),B0,-.3,'white')
facing((-11.7,11.9),(XL,11.9),(-8,9),B0,-.3,'white');facing((XL,bz1),(XL,11.9),(-8,9),B0,-.3,'white')
facing((-11.7,5.8),(-11.7,11.9),(-9,9),B0,-.3,'white')
c_=(1,12)
facing((MX[0],bz1),(MX[0],MZ),c_,B0,-.3,'white');facing((MX[1],bz1),(MX[1],MZ),c_,B0,-.3,'white');facing((MX[0],MZ),(MX[1],MZ),c_,B0,-.3,'white')
for z in(7.2,10.2):Z['zone']='base';quad((-11.67,-2.55,z+.7),(-11.67,-2.55,z-.7),(-11.67,-.75,z-.7),(-11.67,-.75,z+.7),'wrect_in',fit=(0,0,1,1))
# signs/doors (open leaves with their signs)
def leaf(hx,hz,ang,m):
    c,s=math.cos(ang),math.sin(ang);A=(hx,hz);B=(hx+.9*c,hz+.9*s);f=frame(A,B);P=[(0,B0),(.9,B0),(.9,B0+2.08),(0,B0+2.08)];poly([wp(f,*p,.025) for p in P],m,fit=(0,0,1,1));poly([wp(f,.9-p[0],p[1],-.025) for p in P],m,fit=(0,0,1,1))
Z['zone']='base'
for n,x in(('lib',XL+1.6),('gmsa',XL+6.2),('imam',XL+12.2)):leaf(x-.45,bz0-.16,-1.75,'d_'+n)
leaf(XL-.16,bz1-.3,math.pi+.35,'d_conf');leaf(3.45,bz1+.16,1.40,'d_muslicom')
for f_,ss in((q1,(1.6,6.2,12.2)),(q2,(6.0,)),(q3,(.95,))):
    for s in ss:ring(f_,(s-.45,s+.45,B0,B0+2.1,'rect'),.09,'mahog',.03)
# name plates beside each door, readable from the corridor
for f_,s,t in((q1,2.62,'lib'),(q1,7.22,'gmsa'),(q1,13.22,'imam'),(q2,7.02,'muslicom')):
    o=(s-.36,s+.36,B0+1.42,B0+1.72);c=wp(f_,s,0,.02);dec(f_,*o,'p_'+t,.03)
dec(q3,.03,.44,B0+1.42,B0+1.60,'p_conf',.03)
# lights
for x,z in((2.5,3.5),(-1.6,2.2),(-1.6,5),(4.3,10.6),(4.3,13.2),(1.2,10.6),(1.2,13.2),(-2.2,10.6),(-2.2,13.2),(7.2,3.5),(-7,2),(-7,5),(-8.5,9.5),(-6.4,9.5),(-10.4,9),(6.5,7.9),(2,7.9),(-2.5,7.9),(11.3,9.5),(12,12.6),(10.4,11.6)):box((x,-.36,z),(.9,.05,.16),'tube')
def sprite():pass
def desk(x,z,w=1.5,d=.75,rot=0,y=B0):
    box((x,y+.72,z),(w,.04,d),'desk',rot=rot);c,s=math.cos(rot),math.sin(rot)
    for a in(-w/2+.05,w/2-.05):box((x+a*c,y,z-a*s),(.05,.72,d-.1),'desk',rot=rot)
    box((x,y,z),(w,.75,d),'desk',rot=rot,nav=True,faces='')
def chair(x,z,rot=0,y=B0,m='chair'):
    c,s=math.cos(rot),math.sin(rot);L=lambda a,b:(x+a*c+b*s,z-a*s+b*c)
    box((x,y+.43,z),(.44,.05,.44),m,rot=rot);p=L(0,-.21);box((p[0],y+.5,p[1]),(.42,.42,.04),m,rot=rot)
    for a in(-.19,.19):
        for b in(-.19,.19):p=L(a,b);box((p[0],y,p[1]),(.03,.43,.03),'frame',rot=rot)
def shelf(x,z,L,rot,y=B0,h=1.9):
    box((x,y,z),(L,h,.3),'desk',rot=rot,nav=True);c,s=math.cos(rot),math.sin(rot)
    for i in range(4):
        for k in range(int(L/.09)):
            if (k*5+i*3)%7==0:continue
            a=-L/2+.08+k*.09;p=(x+a*c+.13*s,z-a*s+.13*c);box((p[0],y+.12+i*.46,p[1]),(.055,.26+.05*((k+i)%3),.1),('book','book2','matB','matC','paper')[(k*3+i)%5],rot=rot,faces='Z')
# offices (furnishing is indicative)
for x,z in((7.2,2.6),(3.2,2.6)):desk(x,z,1.7,.8);chair(x,z-.75);chair(x-.45,z+.85,math.pi);chair(x+.45,z+.85,math.pi);box((x-.4,B0+.76,z),(.42,.3,.04),'blk',rot=.3)
shelf(8.6,4.6,1.6,-math.pi/2);shelf(5.15,4.6,1.6,-math.pi/2)
box((1.45,B0,3.4),(.7,.42,1.9),'chair',nav=True)
# library: rows of tables and chairs
for x in(-7.8,-5.9,-1.6,.0):
    for z in(1.6,3.3):desk(x,z,1.3,.7);chair(x-.3,z-.6);chair(x+.35,z-.6)
for x in(-7.8,-5.9):desk(x,5.0,1.3,.7);chair(x-.3,4.4);chair(x+.35,4.4)
shelf(-3.75,.45,1.9,0);shelf(LX-.2,5.3,1.6,-math.pi/2);shelf(-8.8,5.7,1.6,math.pi/2)
# Muslim community office
desk(-1.4,12.2,3.6,1.2)
for i in range(4):chair(-2.7+i*.87,11.3);chair(-2.7+i*.87,13.1,math.pi)
desk(4.4,13.4,1.7,.8);chair(4.4,14.2,math.pi);chair(3.95,12.5);chair(4.85,12.5);shelf(1.2,14.72,2.2,math.pi);shelf(-4.67,12.2,1.8,math.pi/2)
# conference room
desk(-8.4,9.9,4.2,1.3)
for i in range(5):chair(-10.1+i*.85,8.95);chair(-10.1+i*.85,10.85,math.pi)
chair(-11.0,9.9,math.pi/2)
# rolled mats in the lobby + extinguisher
for i in range(11):
    a,b=FP(17.0,21.9),(9.0,13.6);t=.12+i*.045;x,z=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t;x+=.28*FI[0];z+=.28*FI[1]
    m=('matA','matA','matB','matA','matB','matC','matB','matA','matC','matB','matA')[i];lathe((x,B0,z),[(.125,0),(.13,.5),(.12,1.0+.08*(i%3)),(0,1.0+.08*(i%3))],m,n=10)
p=FP(15.0,22.02);ext(p[0]-.6,B0+1.1,p[1]-.3)
# AC condensers
Z['zone']='out'
for x in(7.7,6.8,5.0,4.15,-3.0):
    box((x,-3.3,-.42),(.82,.58,.3),'metal');quad((x+.4,-3.28,-.58),(x-.4,-3.28,-.58),(x-.4,-2.74,-.58),(x+.4,-2.74,-.58),'ac',fit=(0,0,1,1))
for z in(4.2,3.2):box((-9.42 ,-3.3,z),(.3,.58,.82),'metal');quad((-9.58,-3.28,z-.4),(-9.58,-3.28,z+.4),(-9.58,-2.74,z+.4),(-9.58,-2.74,z-.4),'ac',fit=(0,0,1,1))
# floodlights on parapets
for p,y in((FP(5.3,.1),8.25),(FP(15.9,.1),8.25),(FP(FWi-.1,.4),8.25),((-12,9.2),8.4),((-12,20.8),8.4)):box((p[0],y,p[1]),(.06,.3,.06),'blk');box((p[0],y+.28,p[1]),(.34,.26,.1),'blk',rot=-math.radians(30))
# bins
for s in(5.8,5.0):p=FP(s,-2.2);y=H(*p);box((p[0],y+.05,p[1]),(.58,.95,.62),'green',rot=.3,nav=True);box((p[0],y+1.0,p[1]),(.64,.08,.7),'green',rot=.3)
# ---------- neighbours ----------
Z['zone']='out'
def block(s0,s1,w0,w1,h,y=-.5):Fbox(s0,s1,w0,w1,y,y+h,'blockw',nav=True)
# unfinished Student Christian Council building (left): bare frame
cs,cw=(-44,-24),(2,16)
for lv in range(3):
    y=-.6+lv*3.2;Fbox(cs[0],cs[1],cw[0],cw[1],y+2.95,y+3.2,'conc') if lv<2 else None
    Fbox(cs[0],cs[1],cw[0],cw[1],-1.2,-.45,'conc') if lv==0 else None
    if lv<2:
        for i in range(6):
            for j in range(4):s=cs[0]+.2+i*3.92;w=cw[0]+.2+j*4.53;Fbox(s-.18,s+.18,w-.18,w+.18,y+.1,y+2.95,'conc',nav=lv==0)
        for i in(0,1,3,4):s=cs[0]+.4+i*3.92;Fbox(s,s+3.5,cw[0]+.1,cw[0]+.28,y+.1,y+(1.1 if (i+lv)%2 else 2.95),'blockw',nav=lv==0)
        for j in(0,2):w=cw[0]+.4+j*4.53;Fbox(cs[1]-.28,cs[1]-.1,w,w+4.1,y+.1,y+(2.95 if (j+lv)%3 else 1.2),'blockw',nav=lv==0)
for i in range(6):
    for j in(0,3):s=cs[0]+.2+i*3.92;w=cw[0]+.2+j*4.53;Fbox(s-.1,s+.1,w-.1,w+.1,5.8,6.7,'conc')
# Faculty of Law across the road (massing only)
lw=(-52,-40);ls=(-6,46);mat('lawroof',None,(.45,.2,.15))
c0=wall(FP(ls[1],lw[1]),FP(ls[0],lw[1]),-.4,8.4,.3,[(1.2+i*3.2,3.2+i*3.2,.9+k*3.6,2.5+k*3.6,'rect',0) for i in range(16) for k in range(2)],mo='law',mi=None,zo='out')
for i in range(16):
    for k in range(2):window(c0,(1.2+i*3.2,3.2+i*3.2,.9+k*3.6,2.5+k*3.6,'rect'),'wrect','wrect_in')
dec(c0,0,52,3.3,3.7,'lawroof',.05,fit=False)
wall(FP(ls[0],lw[1]),FP(ls[0],lw[0]),-.4,8.4,.3,mo='law',mi=None,zo='out');wall(FP(ls[1],lw[0]),FP(ls[1],lw[1]),-.4,8.4,.3,mo='law',mi=None,zo='out')
rr=lambda s,w,y:R3(s,w,y);y0,y1=8.3,11.2;m_=(lw[0]+lw[1])/2
poly([rr(ls[0]-1,lw[0]-1,y0),rr(ls[1]+1,lw[0]-1,y0),rr(ls[1]-4,m_,y1),rr(ls[0]+4,m_,y1)],'lawroof');poly([rr(ls[1]+1,lw[1]+1,y0),rr(ls[0]-1,lw[1]+1,y0),rr(ls[0]+4,m_,y1),rr(ls[1]-4,m_,y1)],'lawroof')
poly([rr(ls[1]+1,lw[0]-1,y0),rr(ls[1]+1,lw[1]+1,y0),rr(ls[1]-4,m_,y1)],'lawroof');poly([rr(ls[0]-1,lw[1]+1,y0),rr(ls[0]-1,lw[0]-1,y0),rr(ls[0]+4,m_,y1)],'lawroof');hpoly([FP(ls[0]-1,lw[0]-1),FP(ls[1]+1,lw[0]-1),FP(ls[1]+1,lw[1]+1),FP(ls[0]-1,lw[1]+1)],y0,'beamp',up=False)
for k in range(24):fline((-68+k*6.2,-35),(-65+k*6.2,-35),.12)
# trees: x,z,height,type
TREES=[(-16.8,16.5,6.0,0),(-17.5,21.5,6.2,0),(*FP(-7,-6),6.5,0),(*FP(-9.5,-14),6.8,0),(*FP(-4,-20),6.2,0),(*FP(31,-1.8),6.4,0),(*FP(38,-1.4),6.0,0),(*FP(45,-1.8),6.6,0),(*FP(29.5,13.5),2.6,1),(*FP(32,24),2.3,1)]
for k in range(15):
    q=-26+k*5.6+(k*37%10)*.12
    if q<11.5 or q>47:TREES.append((*FP(q,-30.35),6.2+(k*53%10)*.15,0))
for k in range(5):TREES.append((*FP(-44+k*8+(k*7%5)*.4,-41.5),7+(k%3)*.4,0))
for k in range(9):TREES.append((-38-(k%2)*6,-22+k*7.2,7.5+(k*31%7)*.3,0))
for k in range(8):TREES.append((*FP(52+(k%3)*3,-24+k*7),7+(k*29%7)*.3,0))
for t in TREES:NAV+= [(t[0]-.2,t[1],t[0]+.2,t[1],-6,6),(t[0],t[1]-.2,t[0],t[1]+.2,-6,6)]
NAV+= [(-60,-55,72,-55,-9,20),(72,-55,72,88,-9,20),(72,88,-60,88,-9,20),(-60,88,-60,-55,-9,20)]
