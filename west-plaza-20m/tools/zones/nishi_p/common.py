# 신주쿠니시구치역 세 구역(승강장 z_nishi_p, 개찰구 층 z_nishi, 지하 1층 통로 z_nishi_b1)이 함께 쓰는 좌표계와 도구. zone.py에서 exec로 읽는다
# 벽·난간·에스컬레이터 도구는 오에도선 신주쿠역 구역(zones/oedo/common.py)의 것을 그대로 쓴다
# 좌표: u 동쪽, t 북쪽(선로 방향, 방위 347.5도), h 바닥에서 위로. 원점은 (-110, 340)
import sys
NDIR=os.path.join(os.path.dirname(ZDIR),'nishi_p');ODIR=os.path.join(os.path.dirname(ZDIR),'oedo')
for q in(NDIR,ODIR):
    if q not in sys.path:sys.path.insert(0,q)
exec(compile(open(ODIR+'/common.py').read(),'oedo_common','exec'))
_patch=patch
def patch(mat,P,*a,**k):
    """한 변이 0인 네모(세모)는 꼭짓점 순서를 돌려 만들고, 넓이가 없으면 만들지 않는다. 법선이 NaN이 되면 같은 묶음의 빛이 모두 검게 된다"""
    for i in range(4):
        q=[np.array(p,float) for p in [*P[i:],*P[:i]]]
        if np.linalg.norm(np.cross(q[1]-q[0],q[3]-q[0]))>1e-7:return _patch(mat,q,*a,**k)
from zi_atlas import AI
C0=np.array([-110.,340.]);NA=np.array([-.2166,.9763]);EA=np.array([.9763,.2166]);ZP,ZL,ZG,ZB,ZM=-21.,-15.09,-16.,-7.,-2.10     # 바닥 높이: 승강장, 북쪽 에스컬레이터 발치, 개찰구 층, 지하 1층, 메트로 통로
W=PR.Fr(B,C0,-NA,ZJ['floor']);DIR.update(E=EA,W=-EA,N=NA,S=-NA)
D1=(.0925,.9957)                                                          # 지하 1층 통로와 남쪽 홀의 방향(실내지도의 동쪽 벽)
def unframe():frame()
def panel(u,t,h0,w,h,k,face,lit=False,fr='zo_steel',th=.03,mir=False):
    F=PR.Fr(B,W.p((u,t,0))[:2],DIR[face] if isinstance(face,str) else face,ZJ['floor']+h0)
    if fr:F.box(fr,-w/2-.025,w/2+.025,-th,0,-.025,h+.025,'xXyzZ')
    D,s=(AI,('zi_lit','zi_at')) if k in AI else (AO,('zo_lit','zo_at')) if k in AO else (AO2,('zo_lit2','zo_at2'));F.quad(s[0] if lit else s[1],(-w/2,-th-.004,0),(w,0,0),(0,0,h),uv=D[k],sub=(max(1,int(w/.35)),max(1,int(h/.35))))
def hang(u,t,k,w,h,z,faces='NS',lit=True,c=2.85,fr='zo_steel'):
    p=W.box(fr,u-w/2-.03,u+w/2+.03,t-.06,t+.06,z-.03,z+h+.03,'xXyYzZ')
    for f in faces:panel(u,t+(.06 if f=='N' else -.06),z,w,h,k if isinstance(k,str) else k[0 if f==faces[0] else 1],f,lit,fr=None,th=.004)
    if z+h<c-.05:[W.tube('mbase',[(u+o,t,z+h),(u+o,t,c)],.013,6) for o in(-w/3,w/3)]
def hangx(u,t,k,w,h,z,faces='EW',lit=True,c=2.85):
    """동서를 보는 매달린 표지"""
    W.box('zo_steel',u-.06,u+.06,t-w/2-.03,t+w/2+.03,z-.03,z+h+.03,'xXyYzZ')
    for f in faces:panel(u+(.06 if f=='E' else -.06),t,z,w,h,k,f,lit,fr=None,th=.004)
    if z+h<c-.05:[W.tube('mbase',[(u,t+o,z+h),(u,t+o,c)],.013,6) for o in(-w/3,w/3)]
def poly(mat,P,h,up=True,res=.12,uvm=3.6,step=8.,col=None):
    """(지금 좌표계의) 다각형 바닥이나 천장. 라이트맵을 step마다 나눈다"""
    P=P.buffer(0);x0,y0,x1,y1=P.bounds;n=max(1,int(np.ceil((y1-y0)/step)))
    for i in range(n):
        for q in polys(P.intersection(box(x0-1,y0+(y1-y0)*i/n,x1+1,y0+(y1-y0)*(i+1)/n))):
            a0,b0,a1,b1=q.bounds
            if (a1-a0)*(b1-b0)<1e-4 or q.area<1e-3:continue
            v,f=tri(q);w=max(2,int((a1-a0)/res)+1);k=max(2,int((b1-b0)/res)+1);A=np.clip(np.linspace(0,1,w),.003,.997)*(a1-a0)+a0;T=np.clip(np.linspace(0,1,k),.003,.997)*(b1-b0)+b0;nn=np.array([0,0,1. if up else -1.])
            L=np.stack(np.broadcast_arrays(A[None,:],T[:,None],h+nn[2]*.004),-1);ch=B.chart(L@W.R.T+W.o,np.broadcast_to(nn,(k,w,3)));V=np.array([W.p((a,b,h)) for a,b in v])
            B.addfix(mat,V,np.tile(nn,(len(v),1)),np.c_[v[:,0]/uvm,-v[:,1]/uvm],f if up else f[:,::-1],B.cuv(ch,(v[:,0]-a0)/(a1-a0),(v[:,1]-b0)/(b1-b0)),up if col is None else col)
def ring(P,fn,h0=0.,h1=3.,uvm=(2.4,2.6),res=.12,base=True,skip=()):
    """다각형 둘레의 벽(안쪽을 봄). fn(x,y)는 재질 이름이나 None(벽 없음). skip은 벽을 세우지 않을 도형들"""
    S=unary_union([q.buffer(.03) for q in skip]) if len(skip) else None
    for p in polys(P):
        p=orient(p)
        for r in[p.exterior,*p.interiors]:
            c=np.array(r.coords)
            for a,b in zip(c,c[1:]):
                L=np.hypot(*(b-a))
                if L<.02:continue
                sg=[LineString([a,b])] if S is None else [g for g in getattr(LineString([a,b]).difference(S),'geoms',[LineString([a,b]).difference(S)]) if g.length>.03]
                for g in sg:
                    g=np.array(g.coords);g=g if (g[-1]-g[0])@(b-a)>0 else g[::-1];m=fn(*((g[0]+g[-1])/2))
                    if m:wallt(m,g[0],g[-1],h0,h1,uvm,res,base,True,8.)
def column(u,t,r,top,mat,h0=0.,steel=True,n=16):
    c=W.p((u,t,h0));z=c[2]
    if steel:B.lathe('zo_steel',c[0],c[1],[(r+.008,z),(r+.008,z+.11)],40,res=.12);B.lathe('zo_steel',c[0],c[1],[(r+.01,z+top-.10),(r+.01,z+top)],40,res=.12)
    B.lathe(mat,c[0],c[1],[(r,z+(.11 if steel else 0)),(r,z+top-(.10 if steel else 0))],48,res=.09);P=[c[:2]+np.array([np.cos(a),np.sin(a)])*r for a in np.linspace(0,2*np.pi,n+1)]
    for k in range(4 if steel else 0):a=np.radians(20+90*k);p=c[:2]+np.array([np.cos(a),np.sin(a)])*r;B.box('mbase',(*p,z+.11),(.006,0),(0,.006),top-.21)
    for p,q in zip(P,P[1:]):B.col.append(np.array([[[*p,z],[*q,z],[*q,z+2.4]],[[*p,z],[*q,z+2.4],[*p,z+2.4]]]))
    KCOLS.append((c[0],c[1],r,z));return c
def wrap(c,r,ang,w,h,h0,key,seg=14):
    """둥근 기둥을 감싼 그림. ang는 지금 좌표계의 북쪽에서 시계 방향 각도"""
    f=np.array([np.sin(np.radians(ang)),np.cos(np.radians(ang))]);f=DIR['E']*f[0]+DIR['N']*f[1];a0=np.arctan2(f[1],f[0]);z=c[2]+h0;t=np.linspace(-w/2/r,w/2/r,seg+1);D,m=(AI,'zi_at') if key in AI else (AO,'zo_at') if key in AO else (AO2,'zo_at2');u=D[key];V=[];N=[];U=[];k=seg+1
    for j in range(5):
        for q in t:d=np.array([np.cos(a0+q),np.sin(a0+q)]);V.append([*(c[:2]+d*(r+.006)),z+h*j/4]);N.append([*d,0]);U.append([u[0]+(q/(w/r)+.5)*(u[2]-u[0]),u[3]+(u[1]-u[3])*j/4])
    B.addfix(m,V,N,U,[g for j in range(4) for i in range(seg) for g in([j*k+i,j*k+i+1,j*k+i+k+1],[j*k+i,j*k+i+k+1,j*k+i+k])])
def flat(u,t,h,L=1.25,w=.30,axis='t',k=3,fill=True):
    """천장에 묻힌 등"""
    a,b=(w/2,L/2) if axis=='t' else (L/2,w/2);W.box('trim',u-a-.03,u+a+.03,t-b-.03,t+b+.03,h-.012,h,'xXyYz');W.box('tube',u-a,u+a,t-b,t+b,h-.018,h-.012,'xXyYz');lamp(u,t,h-.08,k)
def down(u,t,h,r=.10,k=(8,2)):
    c=W.p((u,t,h));B.lathe('trim',c[0],c[1],[(r+.05,c[2]),(r+.045,c[2]-.02),(r,c[2]-.012)],20);q=np.linspace(0,2*np.pi,17)[:-1];V=np.c_[c[0]+r*np.cos(q),c[1]+r*np.sin(q),np.full(16,c[2]-.013)];B.addfix('lamp',np.r_[V,[[c[0],c[1],c[2]-.013]]],np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[i,(i+1)%16,16] for i in range(16)]);[lamp(u,t,h-.04,x) for x in k]
def rail(P,r=.02,h=.8,base=None,step=1.4):
    """손잡이: P는 (u,t,바닥 높이) 점들"""
    W.tube('zo_steel',[(a,b,c+h) for a,b,c in P],r,8)
    if base:
        for (a,b,c),(d,e,f) in zip(P,P[1:]):n=max(1,int(np.hypot(d-a,e-b)/step));[W.tube('zo_steel',[(a+(d-a)*i/n,b+(e-b)*i/n,c+(f-c)*i/n),(a+(d-a)*i/n,b+(e-b)*i/n,c+(f-c)*i/n+h)],.014,6) for i in range(n+1)]
def glassrail(p,q,h=1.05,both=True,h0=0.,col=True,mat='kglasst'):
    """유리 난간. (u,t) p에서 q로"""
    p,q=np.array(p,float),np.array(q,float);d=(q-p)/np.hypot(*(q-p));m=np.array([-d[1],d[0]])*.02
    for s in(-1,1):quad3(mat,[(*(p+m*s),h0+.1),(*(q+m*s),h0+.1),(*(q+m*s),h0+h-.03),(*(p+m*s),h0+h-.03)][::s*-1 if s>0 else 1],(*(m*s/.02),0))
    W.tube('zo_steel',[(*p,h0+h),(*q,h0+h)],.026,8);n=max(1,int(np.hypot(*(q-p))/1.3))
    for i in range(n+1):a=p+(q-p)*i/n;W.tube('zo_steel',[(*a,h0),(*a,h0+h)],.018,6)
    if col:wallc(*p,*q,h0,h0+2.4)
def stairs(x0,x1,R0,h0=0.,rise=.1613,mat='zi_step',noseL='yellowm'):
    """+t로 오르는 계단. R0는 [(시작 t, 단 수), ...], 단 너비 0.30. 돌려주는 값은 [(t, 높이)] 꺾은선"""
    h=h0;K=[]
    for j,(t,n) in enumerate(R0):
        K.append((t,h))
        for i in range(n):
            y=t+i*.3;patch(mat,[(x0,y,h),(x1,y,h),(x1,y,h+rise),(x0,y,h+rise)],.12,(3.6,3.6));h+=rise
            if i<n-1:patch(mat,[(x0,y,h),(x1,y,h),(x1,y+.3,h),(x0,y+.3,h)],.12,(3.6,3.6));W.quad(noseL,(x0+.03,y+.005,h+.003),(x1-x0-.06,0,0),(0,.045,0)) if noseL else None
        e=t+(n-1)*.3;K.append((e,h))
        if j+1<len(R0):patch(mat,[(x0,e,h),(x1,e,h),(x1,R0[j+1][0],h),(x0,R0[j+1][0],h)],.12,(3.6,3.6))
    for (a,ha),(b,hb) in zip(K,K[1:]):
        p=[W.p(q) for q in((x0,a,ha),(x1,a,ha),(x1,b,hb),(x0,b,hb))]
        if b>a+1e-6:B.col.append(np.array([[p[0],p[1],p[2]],[p[0],p[2],p[3]]]))
    return K

# ---------- 지하 1층 통로와 출구 구역이 함께 쓰는 도구
def fr(a,b):a,b=np.array(a),np.array(b);L=float(np.hypot(*(b-a)));frame(tuple(a),(b-a)/L);return L
def tr(P):Q=[W.p((*p,0)) for p in P];return Polygon([((q[:2]-C0)@EA,(q[:2]-C0)@NA) for q in Q])
def ccol(x,P):
    """경사 옆벽의 충돌면. P는 (y, 바닥 높이)"""
    for (a,ha),(b,hb) in zip(P,P[1:]):k=[W.p(z) for z in((x,a,ha-.3),(x,b,hb-.3),(x,b,hb+2.4),(x,a,ha+2.4))];B.col.append(np.array([[k[0],k[1],k[2]],[k[0],k[2],k[3]]]))
def slabs(xa,xb,P,h0=0.):
    """경사를 1m보다 얇은 판으로 나눠 걷기 검사에 알림"""
    for (a,ha),(b,hb) in zip(P,P[1:]):
        if abs(hb-ha)<.01:
            if b-a>.05:RAISEDZ.append((Z+ha,False,R2(xa,xb,a,b)))
            continue
        n=int(np.ceil(abs(hb-ha)/.92));RAISEDZ.extend([(Z+ha+(hb-ha)*(i+1)/n,True,R2(xa,xb,a+(b-a)*i/n,a+(b-a)*(i+1)/n)) for i in range(n)])
def fine(c):
    """경사로와 맞닿은 면은 잘게 나눔(벽 밀기 검사가 경사의 높이를 읽지 못함)"""
    c=[np.array(q[:2],float) for q in c];o=[]
    for a,b in zip(c,c[1:]):n=int(np.ceil(np.hypot(*(b-a))/.4)) if np.hypot(*(b-a))>.45 and LineString([a,b]).intersects(SLP) else 1;o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o+[c[-1]])
UU=lambda g:unary_union(g).buffer(.02,join_style=2).buffer(-.02,join_style=2)
TX=lambda P:Polygon([W.p((*p,0))[:2] for p in orient(P).exterior.coords],[[W.p((*p,0))[:2] for p in r.coords] for r in P.interiors])
