import sys,struct,json,subprocess,time;from pathlib import Path;ROOT=str(Path(__file__).resolve().parent.parent);sys.path.insert(0,ROOT+'/build')
t0=time.time();exec(open(ROOT+'/build/model.py',encoding='utf8').read());print('model',round(time.time()-t0,1),len(POLYS),'terr',len(TERR),'nav',len(NAV),'walk',len(WALK))
import cv2,shapely
from shapely import prepared
SPP=int(sys.argv[1]) if len(sys.argv)>1 else 16
GI=dict(out=0,arc=1,**{'in':2,'base':3});DENS=dict(out=4,arc=5,base=4,**{'in':5})
x2=lambda a,b:a[:,0]*b[:,1]-a[:,1]*b[:,0]
def Hn(x,z):
    w=(x-FL[0])*FI[0]+(z-FL[1])*FI[1];s=(x-FL[0])*FA[0]+(z-FL[1])*FA[1]
    r=np.interp(w,[2,28,34],[-.45,-3.25,-3.42]);l=np.interp(z,[2,12.1,12.2,24],[-3.42,-3.3,-1.75,-.55]);k=np.clip((s-6)/6,0,1)
    return np.where(w<1.0,-.45+np.maximum(0,-w-26)*.02,l*(1-k)+r*k)
names=list(MATS);mid={n:i for i,n in enumerate(names)}
def texavg(n):
    m=MATS[n]
    if m['alb']:return m['alb']
    c=np.array(m['col'],float)
    if m['tex']:
        t=cv2.imread(f"{ROOT}/web/tex/{m['tex']}.webp",-1);t=((t[...,:3][...,::-1]/255.)**2.2);c=(t.reshape(-1,3).mean(0))*c**2.2
    else:c=c**2.2
    return np.clip(c,0,.9)
alb=np.array([texavg(n) for n in names])
tris=[];tm=[];charts=[]   # chart: w,h,pos(h,w,3),nrm,jit,valid,zone
out={n:dict(p=[],n=[],uv=[],l=[],i=[],c=0) for n in names};walk=[]
def addmesh(m,P,N,UV,LUV,I,chart):
    o=out[m];o['p'].append(np.asarray(P,np.float32));o['n'].append(np.asarray(N,np.float32));o['uv'].append(np.asarray(UV,np.float32));o['l'].append((np.asarray(LUV,float),chart));o['i'].append(np.asarray(I,np.int64)+o['c']);o['c']+=len(P)
    if not MATS[m]['noocc']:
        P=np.asarray(P,float);
        for a,b,c in np.asarray(I).reshape(-1,3):tris.append((P[a],P[b],P[c]));tm.append(mid[m])
wset=set(WALK);tot=0
for k,q in enumerate(POLYS):
    m=q['m'];M=MATS[m];z=GI[q['zone']]
    if q.get('patch'):
        G=q['G'];nu,nv=G.shape[0]-1,G.shape[1]-1;du=np.gradient(G,axis=0);dv=np.gradient(G,axis=1)
        if np.linalg.norm(G[0]-G[-1])<1e-6*1 and nu>4:
            e=(G[1]-G[-2])/2;du[0]=e;du[-1]=e
        N=np.cross(du,dv);L=np.linalg.norm(N,axis=2,keepdims=True)
        for j in range(nv+1):
            bad=L[:,j,0]<1e-9
            if bad.any():N[bad,j]=N[bad,max(0,j-1)] if j else N[bad,1]
        N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9)
        su=np.linalg.norm(np.diff(G,axis=0),axis=2).sum(0).max();sv=np.linalg.norm(np.diff(G,axis=1),axis=2).sum(1).max()
        uu,vv=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1),indexing='ij');sz=M['size']
        if q['uv']:UV=np.stack([uu*q['uv'][0],vv*q['uv'][1]],-1)
        else:UV=np.stack([uu*su/sz[0],vv*sv/sz[1]],-1)
        d=q['dens'] or DENS[q['zone']]*(1 if su>1.5 else .8);w=int(np.clip(su*d,2,160))+1;h=int(np.clip(sv*d,1,120))+1
        a=np.clip(np.linspace(0,1,w),.01,.99)*nu;b=np.clip(np.linspace(0,1,h),.02,.98)*nv;i0=np.minimum(a.astype(int),nu-1);j0=np.minimum(b.astype(int),nv-1);fa=(a-i0)[None,:,None];fb=(b-j0)[:,None,None]
        def smp(T):t=lambda i,j:T[np.ix_(i,j)].transpose(1,0,2);return (t(i0,j0)*(1-fa)+t(i0+1,j0)*fa)*(1-fb)+(t(i0,j0+1)*(1-fa)+t(i0+1,j0+1)*fa)*fb
        Pp=smp(G);Nn=smp(N);Nn/=np.linalg.norm(Nn,axis=2,keepdims=True);ch=len(charts);charts.append([w,h,Pp+Nn*.012,Nn,.02,np.ones((h,w),bool),z])
        idx=lambda i,j:i*(nv+1)+j;I=[]
        for i in range(nu):
            for j in range(nv):I+=[idx(i,j),idx(i+1,j),idx(i+1,j+1),idx(i,j),idx(i+1,j+1),idx(i,j+1)]
        addmesh(m,G.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),np.stack([uu,vv],-1).reshape(-1,2),I,ch);continue
    P=q['P'];H_=[h for h in q['H'] if len(h)>2];u,v,n=q['u'],q['v'],q['n'];allp=np.vstack([P]+H_);o=P[0];U=np.stack([(allp-o)@u,(allp-o)@v],1)
    ends=np.cumsum([len(P)]+[len(h) for h in H_]).astype(np.uint32);I=ec.triangulate_float64(U,ends).reshape(-1,3)
    if len(I)==0:continue
    c=x2(U[I[:,1]]-U[I[:,0]],U[I[:,2]]-U[I[:,0]]);I[c<0]=I[c<0][:,::-1]
    lo,hi=U.min(0),U.max(0);S=np.maximum(hi-lo,1e-4)
    if q['fit'] or MATS[m]['tex'] and MATS[m]['size']==(1,1):
        UV=(U-lo)/S
        if q['flipu']:UV[:,0]=1-UV[:,0]
    else:
        W_=np.stack([allp@u,allp@v],1)
        if q['uvo'] is not None and m=='brick':W_=(U-lo)
        if m in('jali','lattice'):W_=(U-lo);W_[:,0]*=M['size'][0]/S[0]*(1 if S[0]<1.6 else round(S[0]/M['size'][0]))
        UV=W_/np.array(M['size'])
    if q['nolm']:ch=-1;LUV=np.zeros((len(U),2))
    else:
        d=q['dens'] or DENS[q['zone']];w=max(2,int(math.ceil(S[0]*d))+1);h=max(2,int(math.ceil(S[1]*d))+1)
        if S[0]*S[1]<.02:w=h=2
        w,h=min(w,400),min(h,400);gx=np.clip(np.linspace(0,S[0],w),min(.025,S[0]*.3),max(S[0]-.025,S[0]*.7))+lo[0];gy=np.clip(np.linspace(0,S[1],h),min(.025,S[1]*.3),max(S[1]-.025,S[1]*.7))+lo[1]
        X,Y=np.meshgrid(gx,gy);Pp=o+X[...,None]*u+Y[...,None]*v;ok=np.ones((h,w),bool)
        if len(P)!=4 or H_:
            pg=Polygon(U[:len(P)],[U[a:b] for a,b in zip(ends[:-1],ends[1:])]).buffer(.75*max(S[0]/(w-1),S[1]/(h-1)));shapely.prepare(pg);ok=shapely.contains_xy(pg,X,Y)
        ch=len(charts);charts.append([w,h,Pp,np.broadcast_to(n,Pp.shape),min(.5*S[0]/(w-1),.12),ok,z]);LUV=(U-lo)/S
    addmesh(m,allp,np.broadcast_to(n,allp.shape),UV,LUV,I,ch)
    if k in wset:walk+= [allp[t] for t in I]
for r in RAMPS:r=np.array(r);walk+=[r[[0,1,2]],r[[0,2,3]]]
# terrain charts
nb=near.bounds
def tchart(b,d,z=0):
    w=int((b[2]-b[0])*d)+1;h=int((b[3]-b[1])*d)+1;X,Z_=np.meshgrid(np.linspace(b[0],b[2],w),np.linspace(b[1],b[3],h));Y=Hn(X,Z_)+.045
    e=.3;N=np.stack([-(Hn(X+e,Z_)-Hn(X-e,Z_))/(2*e),np.ones_like(X),-(Hn(X,Z_+e)-Hn(X,Z_-e))/(2*e)],-1);N/=np.linalg.norm(N,axis=2,keepdims=True)
    f=foot.buffer(-.3);shapely.prepare(f);ok=~shapely.contains_xy(f,X,Z_);charts.append([w,h,np.stack([X,Y,Z_],-1),N,.5/d,ok,z]);return len(charts)-1
ab_=allg.bounds;cn=tchart(nb,6);cf=tchart(ab_,1.4)
TT={}
for m,h,off,d in TERR:
    e=np.array(h.exterior.coords)[:-1];rs=[np.array(r.coords)[:-1] for r in h.interiors];a=np.vstack([e]+rs);I=ec.triangulate_float64(a,np.cumsum([len(e)]+[len(r) for r in rs]).astype(np.uint32)).reshape(-1,3)
    if len(I)==0:continue
    c=x2(a[I[:,1]]-a[I[:,0]],a[I[:,2]]-a[I[:,0]]);I[c>0]=I[c>0][:,::-1]
    TT.setdefault((m,d>1,off),[]).append((a,I))
for (m,nr,off),L in TT.items():
    b=nb if nr else ab_;V_=np.vstack([a for a,_ in L]);o=0;I=[]
    for a,i in L:I.append(i+o);o+=len(a)
    I=np.vstack(I);P=np.stack([V_[:,0],Hn(V_[:,0],V_[:,1])+off,V_[:,1]],1);N=np.tile([0,1.,0],(len(P),1));sz=np.array(MATS[m]['size'])
    addmesh(m,P,N,V_/sz*np.array([1,-1]),(V_-np.array(b[:2]))/np.array([b[2]-b[0],b[3]-b[1]]),I,cn if nr else cf)
# tree occluders for the bake
MATS['_leaf']=dict(tex=None);names.append('_leaf');mid['_leaf']=len(names)-1;alb=np.vstack([alb,[.05,.09,.03]])
def ell(x,y,z,rx,ry):
    n=8
    for i in range(n):
        for j in range(4):
            f=lambda a,b:np.array([x+rx*math.cos(b)*math.sin(a),y+ry*math.sin(b),z+rx*math.cos(b)*math.cos(a)]);a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;b0,b1=-math.pi/2+math.pi*j/4,-math.pi/2+math.pi*(j+1)/4
            q=[f(a0,b0),f(a1,b0),f(a1,b1),f(a0,b1)];tris.append((q[0],q[1],q[2]));tris.append((q[0],q[2],q[3]));tm.extend([mid['_leaf']]*2)
for x,z,h,k in TREES:
    y=float(Hn(np.array(x),np.array(z)));ell(x,y+h*(.62 if k==0 else .55),z,h*(.42 if k==0 else .5),h*(.34 if k==0 else .42))
print('tris',len(tris),'charts',len(charts))
# pack
order=sorted(range(len(charts)),key=lambda i:-charts[i][1]);AW=2048;x=y=rh=0;pos={}
for i in order:
    w,h=charts[i][0]+2,charts[i][1]+2
    if x+w>AW:x=0;y+=rh;rh=0
    pos[i]=(x+1,y+1);x+=w;rh=max(rh,h)
AH=y+rh;AH=int(math.ceil(AH/64)*64);print('atlas',AW,AH,'lux',sum(int(c[5].sum()) for c in charts),round(time.time()-t0,1))
# luxel + probe file
lx=[];ref=[]
for i,(w,h,P,N,j,ok,z) in enumerate(charts):
    a=np.empty((h*w,7),np.float32);a[:,:3]=P.reshape(-1,3);a[:,3:6]=N.reshape(-1,3);a[:,6]=j;f=ok.reshape(-1);lx.append(a[f]);X,Y=np.meshgrid(np.arange(w)+pos[i][0],np.arange(h)+pos[i][1]);ref.append(np.stack([X.reshape(-1)[f],Y.reshape(-1)[f],np.full(f.sum(),z)],1))
PGX,PGZ=np.meshgrid(np.arange(-36,48)+.5,np.arange(-24,60)+.5);pr=[];pz=[]
fz=foot;shapely.prepare(fz);inf=shapely.contains_xy(fz,PGX,PGZ);hin=(np.abs(PGX)<8.8)&(PGZ>.2)
for lv,Y0 in enumerate((0,U0,B0)):
    Y=np.where(inf,Y0,Hn(PGX,PGZ)) if lv==0 else np.full_like(PGX,Y0)
    zz=np.where(inf,np.where(hin&(PGZ<19.4),2,1),0) if lv==0 else np.where(hin&(PGZ>10)&(PGZ<24),2,1) if lv==1 else np.where(inf&~((PGX>9)&(PGZ<9)),3,1)
    a=np.zeros((PGX.size,7),np.float32);a[:,0]=PGX.ravel();a[:,1]=Y.ravel()+1.0;a[:,2]=PGZ.ravel();a[:,4]=1;a[:,6]=.2;pr.append(a);pz.append(zz.ravel())
npr=sum(map(len,pr));A=np.vstack(lx+pr);R=np.vstack(ref)
SUN=np.array([.0,0,0]);az=math.radians(246-65-180+0) # sun direction in model space
# world azimuths: -Z is 65deg, +X is 155deg
sa,se=math.radians(236),math.radians(37);dz=-math.cos(sa-math.radians(65));dx=math.cos(sa-math.radians(155));SUN=np.array([dx*math.cos(se),math.sin(se),dz*math.cos(se)]);print('sun',SUN)
SUNC=np.array([4.6,4.05,3.2]);SKZ=np.array([.40,.51,.72]);SKH=np.array([1.0,1.0,1.0]);GN=np.array([.02,.02,.02])
b=ROOT+'/build/'
with open(b+'scene.bin','wb') as f:
    f.write(np.concatenate([SUN,SUNC,SKZ,SKH,GN]).astype(np.float32).tobytes());f.write(struct.pack('ii',len(names),len(tris)))
    for i,n in enumerate(names):
        e=MATS[n].get('bem',MATS[n].get('em',0));c=np.array(MATS[n].get('col',(1,1,1)));f.write(np.array([*alb[i],*(c*e if n in('lamp','tube') else np.array([1,1.02,1.0])*e),.5 if n=='_leaf' else 1],np.float32).tobytes())
    T=np.empty(len(tris),dtype=[('p','<f4',9),('m','<i4')]);T['p']=np.array(tris,np.float32).reshape(-1,9);T['m']=tm;f.write(T.tobytes())
with open(b+'lux.bin','wb') as f:f.write(struct.pack('i',len(A)));f.write(A.tobytes())
subprocess.run([b+'bake',b+'scene.bin',b+'lux.bin',b+'out.bin',str(SPP),'4'],check=True)
O=np.fromfile(b+'out.bin',np.float32).reshape(-1,5);L=O[:-npr];Q=O[-npr:]
img=np.zeros((AH,AW,3),np.float32);w8=np.zeros((AH,AW),np.float32);zn=np.zeros((AH,AW),np.uint8);good=L[:,3]<.35;xy=R[good];img[xy[:,1],xy[:,0]]=L[good,:3]/math.pi;w8[xy[:,1],xy[:,0]]=1;zn[R[:,1],R[:,0]]=R[:,2]
gain=[1.,1,1,1];tgt=[None,.62,.64,.66]
for z in(1,2,3):
    s=L[good][xy[:,2]==z][:,:3].mean(1)/math.pi;med=np.median(s[s>.002]);gain[z]=float(min(max(1,tgt[z]/med),[0,4.6,8,7][z]));print('zone',z,'median',round(float(med),3),'gain',round(gain[z],2))
gm=np.array(gain,np.float32)
if 'dump' not in sys.argv:pass
# split off direct sun (clean), smooth only the bounced light
sund=np.zeros_like(img);NL=np.clip(A[:-npr][:,3:6]@SUN,0,None);sund[R[:,1],R[:,0]]=(L[:,4]*NL)[:,None]*SUNC/math.pi;sund*=w8[...,None];img=np.maximum(img-sund,0)
def sh2(a,dy,dx):
    o=np.zeros_like(a);H,W=a.shape[:2]
    if abs(dy)>=H or abs(dx)>=W:return o
    o[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]=a[max(0,-dy):H+min(0,-dy),max(0,-dx):W+min(0,-dx)];return o
for i,(w,h,*_) in enumerate(charts):
    x,y=pos[i];s=np.s_[y:y+h,x:x+w];a=img[s];m=w8[s]
    if w*h>9 and m.any():
        z=charts[i][6];sg=.55 if z else .3
        for it in range(3 if z else 2):
            st=2**it;l=cv2.GaussianBlur(a.mean(2),(3,3),0);acc=np.zeros_like(a);wt=np.zeros_like(m)
            for dy in(-1,0,1):
                for dx_ in(-1,0,1):
                    M_=sh2(m,dy*st,dx_*st);q=sh2(a,dy*st,dx_*st);d=np.abs(sh2(l,dy*st,dx_*st)-l)/(l+.01);k=M_*m*np.exp(-(d/sg)**2)*(1.5 if not(dx_ or dy) else 1 if dx_*dy==0 else .7);acc+=q*k[...,None];wt+=k
            a=np.where(wt[...,None]>0,acc/np.maximum(wt,1e-6)[...,None],a);sg*=.7
    a=a+sund[s]
    x0,y0=x-1,y-1;S=np.s_[y0:y0+h+2,x0:x0+w+2];img[s]=a;B=img[S];C=w8[S]>0
    for _ in range(max(w,h)):
        if C.all() or not C.any():break
        ac=np.zeros_like(B);ct=np.zeros(C.shape,np.float32)
        for dy,dx_ in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
            t=np.zeros_like(B);c=np.zeros(C.shape,np.float32);ys,yd=(slice(0,-1),slice(1,None)) if dy==1 else (slice(1,None),slice(0,-1)) if dy==-1 else (slice(None),)*2;xs,xd=(slice(0,-1),slice(1,None)) if dx_==1 else (slice(1,None),slice(0,-1)) if dx_==-1 else (slice(None),)*2
            t[yd,xd]=B[ys,xs]*C[ys,xs][...,None];c[yd,xd]=C[ys,xs];ac+=t;ct+=c
        f=(~C)&(ct>0);B[f]=ac[f]/ct[f][:,None];C|=f
        if _>6 and C.mean()>.999:break
    img[S]=B*gm[charts[i][6]]
LM=3.2;e=np.sqrt(np.clip(img/LM,0,1));cv2.imwrite(ROOT+'/web/light.webp',(e[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])
pz=np.concatenate(pz);sunE=np.clip(Q[:,4],0,1);amb=np.clip((Q[:,:3]-np.outer(sunE,SUNC*SUN[1]))/math.pi*gm[pz][:,None],0,3.2);pb=np.concatenate([np.sqrt(amb/3.2),sunE[:,None]],1);pb=(pb*255+.5).astype(np.uint8)
# geometry file
buf=bytearray();meshes=[]
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return [o,int(a.size)]
for n in names:
    if n.startswith('bakelt'):continue   # lights that exist only for the bake
    o=out.get(n)
    if not o or not o['c']:continue
    P=np.vstack(o['p']);N=np.vstack(o['n']);UV=np.vstack(o['uv']);Lv=[]
    for l,c in o['l']:
        if c<0:Lv.append(np.zeros_like(l));continue
        w,h=charts[c][:2];x,y=pos[c];Lv.append((np.array([x+.5,y+.5])+l*np.array([w-1,h-1]))/np.array([AW,AH]))
    Lv=np.vstack(Lv);I=np.concatenate([i.reshape(-1) for i in o['i']]);N8=np.zeros((len(N),4),np.int8);N8[:,:3]=np.round(N*127);M=MATS[n]
    meshes.append(dict(n=n,tex=M['tex'],col=[round(float(c),4) for c in M['col']],gloss=M['gloss'],em=M['em'],alpha=M['alpha'],mirror=M['mirror'],p=put(P.astype(np.float32)),nr=put(N8),uv=put(UV.astype(np.float32)),l=put(np.round(Lv*65535).astype(np.uint16)),i=put(I.astype(np.uint32))))
walk=np.array(walk,np.float32).reshape(-1,9);nav=np.array(NAV,np.float32)
fp=[[round(float(c),3) for c in p] for p in list(foot.buffer(.01).union(ramp.buffer(.01)).exterior.coords)[:-1]]
lawnpts=None
meta=dict(meshes=meshes,walk=put(walk),nav=put(nav),probe=put(pb),foot=fp,trees=[[round(float(v),2) for v in (t[0],float(Hn(np.array(t[0]),np.array(t[1]))),t[1],t[2],t[3])] for t in TREES],sun=[float(s) for s in SUN],LM=LM,gain=gain,atlas=[AW,AH],pg=[-36,-24,84,84])
# grass mask (near area, 4/m)
gw=np.zeros((84*3,84*3),np.uint8);X,Y=np.meshgrid(np.arange(252)/3+nb[0]+1/6,np.arange(252)/3+nb[1]+1/6);lb=lawn.buffer(-.12);shapely.prepare(lb);gw[shapely.contains_xy(lb,X,Y)]=255;cv2.imwrite(ROOT+'/web/gmask.png',gw)
open(ROOT+'/web/scene.bin','wb').write(buf);json.dump(meta,open(ROOT+'/web/scene.json','w'),separators=(',',':'))
print('verts',sum(m['p'][1] for m in meshes)//3,'idx',sum(m['i'][1] for m in meshes)//3,'bin',len(buf)>>10,'KB',round(time.time()-t0,1),'s')
