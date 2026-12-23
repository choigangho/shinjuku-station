# 두 구역이 함께 쓰는 도구. zone.py에서 exec로 읽는다. LN(선형)을 먼저 정할 것. h는 모두 z 절대 높이
from zd_atlas import AO
V_=lambda f,t:f(t) if callable(f) else np.full(np.shape(t),float(f)) if np.ndim(t) else float(f)
def XP(u,t,h):return np.concatenate([LN.p(u,t),np.broadcast_to(np.asarray(h,float),np.broadcast(np.asarray(u,float),np.asarray(t,float)).shape)[...,None]],-1)
def br(a,b,st=5.):
    k=[a]+[v for v in np.arange(np.ceil(a/st)*st,b,st) if v>a+.3 and v<b-.3]+[b];return list(zip(k,k[1:]))
def P4(mat,P,res=.12,uvm=(1.,1.),uv=None,col=False,sub=None):
    """세계 좌표 네 점(반시계)의 면. uv는 네 꼭짓점의 그림 좌표나 (u0,v0,u1,v1)"""
    P=np.asarray(P,float);lu=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));lv=max(np.linalg.norm(P[3]-P[0]),np.linalg.norm(P[2]-P[1]))
    n=np.cross(P[2]-P[0],P[3]-P[1]);n/=np.linalg.norm(n);bl=lambda a,b:P[0]*((1-a)*(1-b))+P[1]*(a*(1-b))+P[2]*(a*b)+P[3]*((1-a)*b)
    nu,nv=sub or (1,1);a,b=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));a=a.ravel();b=b.ravel();LM=None
    if res:
        w,h=max(2,int(lu/res)+1),max(2,int(lv/res)+1);A=np.clip(np.linspace(0,1,w),.004,.996)[None,:,None];Q=np.clip(np.linspace(0,1,h),.01,.99)[:,None,None];LM=B.cuv(B.chart(bl(A,Q)+n*.004,np.broadcast_to(n,(h,w,3))),a,b)
    if uv is None:U=np.c_[a*lu/uvm[0],-b*lv/uvm[1]]
    elif np.ndim(uv)==1:U=np.c_[uv[0]+a*(uv[2]-uv[0]),uv[3]+b*(uv[1]-uv[3])]
    else:q=np.asarray(uv,float);A,Q=a[:,None],b[:,None];U=q[0]*((1-A)*(1-Q))+q[1]*(A*(1-Q))+q[2]*(A*Q)+q[3]*((1-A)*Q)
    F=[f for j in range(nv) for i in range(nu) for k in[j*(nu+1)+i] for f in([k,k+1,k+nu+2],[k,k+nu+2,k+nu+1])]
    B.addfix(mat,bl(a[:,None],b[:,None]),np.tile(n,(len(a),1)),U,F,LM,col)
def flat(mat,u0,u1,t0,t1,h,res=.10,uvm=3.6,col=True,up=True,st=5.):
    """굽은 선을 따라가는 바닥이나 천장. u0<u1은 숫자나 t의 함수"""
    for a,b in br(t0,t1,st):
        q=[(V_(u0,a),a),(V_(u1,a),a),(V_(u1,b),b),(V_(u0,b),b)]
        if min(q[1][0]-q[0][0],q[2][0]-q[3][0])<-1e-6 or max(q[1][0]-q[0][0],q[2][0]-q[3][0])<.01:continue
        if not up:q=[q[3],q[2],q[1],q[0]]
        P4(mat,[XP(u,t,h) for u,t in q],res,uv=[(u/uvm,-t/uvm) for u,t in q],col=col and up)
def wall(mat,u,t0,t1,h0,h1,face,res=.13,uvm=(1.,1.),col=False,st=5.,v0=0.):
    """선을 따라가는 세로 벽. face 'E'는 동쪽을 봄"""
    for a,b in br(t0,t1,st):
        q=[(a,h0),(b,h0),(b,h1),(a,h1)] if face=='E' else [(b,h0),(a,h0),(a,h1),(b,h1)]
        P4(mat,[XP(V_(u,t),t,V_(h,t)) for t,h in q],res,uv=[((t if face=='E' else -t)/uvm[0],-(V_(h,t)-v0)/uvm[1]) for t,h in q],col=col)
def cross(mat,u0,u1,t,h0,h1,face,res=.13,uvm=(1.,1.),col=False,v0=0.):
    """선에 직각인 벽. face 'S'는 남쪽을 봄"""
    q=[(u0,h0),(u1,h0),(u1,h1),(u0,h1)] if face=='S' else [(u1,h0),(u0,h0),(u0,h1),(u1,h1)]
    P4(mat,[XP(u,t,h) for u,h in q],res,uv=[((u if face=='S' else -u)/uvm[0],-(h-v0)/uvm[1]) for u,h in q],col=col)
def bx(mat,u0,u1,t0,t1,h0,h1,faces='xXyYZ',res=None,uvm=(1.,1.),st=5.,col=False,mats={}):
    """상자. x X y Y z Z는 서 동 남 북 아래 위"""
    m=lambda k:mats.get(k,mat)
    if 'x' in faces:wall(m('x'),u0,t0,t1,h0,h1,'W',res,uvm,st=st)
    if 'X' in faces:wall(m('X'),u1,t0,t1,h0,h1,'E',res,uvm,st=st)
    if 'y' in faces:cross(m('y'),V_(u0,t0),V_(u1,t0),t0,h0,h1,'S',res,uvm)
    if 'Y' in faces:cross(m('Y'),V_(u0,t1),V_(u1,t1),t1,h0,h1,'N',res,uvm)
    if 'Z' in faces:flat(m('Z'),u0,u1,t0,t1,h1,res,uvm[0],False,True,st)
    if 'z' in faces:flat(m('z'),u0,u1,t0,t1,h0,res,uvm[0],False,False,st)
    if col:colbox(u0,u1,t0,t1,h0,min(h1,h0+2.4))
def cw(p,q,h0,h1):
    """충돌만 있는 벽: 세계 좌표 두 점"""
    a,b=np.r_[p,h0],np.r_[q,h0];z=np.array([0,0,h1-h0]);B.col.append(np.array([[a,b,b+z],[a,b+z,a+z]]))
def cwu(u,t0,t1,h0,h1):[cw(LN.p(V_(u,a),a),LN.p(V_(u,b),b),h0,h1) for a,b in br(t0,t1)]
def cwt(u0,u1,t,h0,h1):cw(LN.p(u0,t),LN.p(u1,t),h0,h1)
def colbox(u0,u1,t0,t1,h0,h1):
    c=[LN.p(V_(u,t),t) for u,t in((u0,t0),(u1,t0),(u1,t1),(u0,t1))]
    for i,j in((0,1),(1,2),(2,3),(3,0),(0,2),(1,3)):cw(c[i],c[j],h0,h1)
def rz(u0,u1,t0,t1,st=5.):
    k=[t0]+[b for a,b in br(t0,t1,st)];return Polygon([LN.p(V_(u1,t),t) for t in k]+[LN.p(V_(u0,t),t) for t in k[::-1]])
def solidbox(u0,u1,t0,t1):SOLIDZ.append(np.array(rz(u0,u1,t0,t1).exterior.coords))
def fr(u,t,face,h=0.):
    e=LN.E(t);n=np.array([-e[1],e[0]]);d={'E':e,'W':-e,'N':n,'S':-n}[face] if isinstance(face,str) else face;return PR.Fr(B,LN.p(V_(u,t),t),d,h)
def pan(F,k,w,h,z,x=0.,lit=False,frm='steel',th=.03,e=.025,sub=.35):
    """F 앞면에 붙인 그림"""
    if frm:F.box(frm,x-w/2-e,x+w/2+e,-th,0,z-e,z+h+e,'xXyzZ')
    F.quad('zd_lit' if lit else 'zd_at',(x-w/2,-th-.004,z),(w,0,0),(0,0,h),uv=AO[k],sub=(max(1,int(w/sub)),max(1,int(h/sub))))
def panel(u,t,face,k,w,h,z,**o):pan(fr(u,t,face,0.),k,w,h,z,**o)
def hang(u,t,k,w,h,z,top,faces='NS',lit=True,frm='trim',k2=None,rods=True,tk=.07):
    """천장에 매단 표지. z는 아래 높이"""
    for i,f in enumerate(faces):
        F=fr(u,t,f,0.);F.box(frm,-w/2-.02,w/2+.02,-tk,0,z-.02,z+h+.02,'xXyzZ');pan(F,(k2 if i and k2 else k),w,h,z,lit=lit,frm=None,th=tk)
    F=fr(u,t,faces[0],0.)
    if len(faces)==1:F.box(frm,-w/2-.02,w/2+.02,0,.01,z-.02,z+h+.02,'Y')
    if rods:[F.tube('mbase',[(x,0,z+h),(x,0,top)],.012,6) for x in(-w/2+.15,w/2-.15)]
def put(name,u,t,face,h,col=True):p=LN.p(V_(u,t),t);e=LN.E(t);n=np.array([-e[1],e[0]]);d={'E':e,'W':-e,'N':n,'S':-n}[face];PP.place(B,name,p[0],p[1],PP.facing(*d),h,col)
def lamp(u,t,h,k):LAMPS.append((*LN.p(V_(u,t),t),h,k))
def down(u,t,h,r=.10,k=5,m='lamp'):
    """둥근 매입등"""
    c=LN.p(V_(u,t),t);B.lathe('trim',c[0],c[1],[(r+.02,h),(r+.02,h-.006),(r,h-.006)],20);a=np.linspace(0,2*np.pi,17)[:-1];V=np.c_[c[0]+r*np.cos(a),c[1]+r*np.sin(a),np.full(16,h-.005)]
    B.addfix(m,np.r_[V,[[c[0],c[1],h-.005]]],np.tile([0,0,-1.],(17,1)),np.zeros((17,2)),[[i,(i+1)%16,16] for i in range(16)]);LAMPS.append((c[0],c[1],h-.03,k))
def line_lamp(u,t0,t1,h,w=.18,k=3,d=.05,step=1.25):
    """길게 이어진 형광등"""
    bx('trim',lambda t:V_(u,t)-w/2-.03,lambda t:V_(u,t)+w/2+.03,t0,t1,h-d,h,'xXyYz');bx('tube',lambda t:V_(u,t)-w/2,lambda t:V_(u,t)+w/2,t0+.02,t1-.02,h-d-.02,h-d+.001,'xXyYz')
    n=max(1,int(round((t1-t0)/step)));[lamp(u,t0+(i+.5)*(t1-t0)/n,h-d-.05,k) for i in range(n)]
def tac(u0,u1,t0,t1,h,kind='zd_tacd'):flat(kind,u0,u1,t0,t1,h+.004,None,.3,False)
def tacw(p,q,h,kind='zd_tacl',w=.3):
    """(u,t) 두 점을 잇는 점자블록 줄"""
    a,b=np.array(p,float),np.array(q,float);d=(b-a)/np.hypot(*(b-a));n=np.array([-d[1],d[0]])*w/2;L=np.hypot(*(b-a));c=[a+n*-1,b+n*-1,b+n,a+n]
    P4(kind,[XP(*v,h+.0045) for v in c],None,uv=[(0,0),(0,L/.3),(1,L/.3),(1,0)],sub=None)
def rail(P,sup=None,r=.021,m='zd_wood',step=1.2,wall_=None):
    """손잡이: 세계 좌표 점들. wall_이면 그 방향(2D)으로 벽 받침"""
    B.tube(m,P,r,12,.5)
    if wall_ is not None:
        for a,b in zip(P,P[1:]):
            a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a)
            for s in np.arange(.2,L,step):q=a+(b-a)*s/L;B.tube('steel',[q-[0,0,.01],q+np.r_[np.array(wall_)*.06,-.05]],.007,6)
def track(uc,t0,t1,zf,wid,cat=True,ztop=None,slab='ballast'):
    """선로 한 줄: 바닥, 침목, 레일. zf는 승강장 바닥 높이, wid는 반폭"""
    z=zf-1.1;U=lambda o:(lambda t:V_(uc,t)+o);flat('zd_bed',U(-wid),U(wid),t0,t1,z,.25,2.,False)
    for o in(-.5335,.5335):bx('rail',U(o-.032),U(o+.032),t0,t1,z+.14,z+.29,'xXZ');bx('msteel',U(o-.028),U(o+.028),t0,t1,z+.288,z+.293,'Z')
    for t in np.arange(t0+.5,t1,.85):bx('zd_tie',U(-1.0)(t),U(1.0)(t),t-.11,t+.11,z,z+.14,'xXyYZ')
    for s in(-1,1):wall('zd_pit',U(s*wid),t0,t1,z,zf-.28,'E' if s<0 else 'W',.2,(2.,2.))
def edge(u,t0,t1,h,side):
    """승강장 끝: 콘크리트 턱, 고무 줄, 미끄럼 막는 판, 점자블록, 흰 점선. side 1이면 선로가 동쪽"""
    U=lambda o:(lambda t:V_(u,t)-side*o);sw=lambda a,b:(U(b),U(a)) if side>0 else (U(a),U(b))
    wall('bwall',u,t0,t1,h-.28,h-.001,'E' if side>0 else 'W',.2,(2.,2.))
    flat('zd_grip',*sw(.02,.56),t0,t1,h+.003,None,.6,False);flat('zd_tacd',*sw(.86,1.16),t0,t1,h+.004,None,.3,False)
    for a,b in br(t0,t1):
        k=np.arange(a,b-.2,.42);V=[];
        for t in k:V+=[XP(U(.70)(t),t,h+.004),XP(U(.76)(t),t,h+.004),XP(U(.76)(t+.22),t+.22,h+.004),XP(U(.70)(t+.22),t+.22,h+.004)]
        B.addfix('white',V,np.tile([0,0,1.],(len(V),1)),np.zeros((len(V),2)),[f for i in range(len(k)) for f in([4*i,4*i+1,4*i+2],[4*i,4*i+2,4*i+3])])
def soft(P):
    """격자에서만 빼는 덩어리: 변을 0.4m보다 잘게 나눠 밀기 검사에서 뺌(계단 줄과 붙은 벽)"""
    c=np.array(P.exterior.coords);return np.concatenate([a+(b-a)*np.arange(n)[:,None]/n for a,b in zip(c,c[1:]) for n in[int(np.hypot(*(b-a))/.4)+1]]+[c[:1]])
def pillar(u,t,s,z,top,mat='zd_cream',base=True,uvm=(1.,1.),solid=True):
    bx(mat,u-s,u+s,t-s,t+s,z,top,'xXyY',.10,uvm);colbox(u-s,u+s,t-s,t+s,z,z+2.4)
    if base:bx('zd_base',u-s-.012,u+s+.012,t-s-.012,t+s+.012,z,z+.14,'xXyYZ')
    if solid:solidbox(u-s,u+s,t-s,t+s)
# ---------- 엇갈린 계단
class Sci:
    """두 줄이 나란히 붙어 서로 반대로 오르는 계단. 동쪽 줄은 남에서 북으로, 서쪽 줄은 북에서 남으로 오른다"""
    def __init__(s,k):
        s.c=np.array(SCI[k]);s.F=PR.Fr(B,s.c,-N0,0.);s.k=k
    def w(s,x,y,z):return s.F.p((x,y,z))
    def poly(s,x0,x1,y0,y1):return Polygon([s.w(a,b,0)[:2] for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
    def lanes(s):return((.12,SH-.14,1),(-SH+.14,-.12,-1))                    # x0,x1,오르는 방향(+1 북쪽)
    def build(s):
        F=s.F;hy=SL/2;Y=lambda d,q:d*(q-hy)
        for x0,x1,d in s.lanes():
            W_=x1-x0;a,b=(x0,x1) if d>0 else (x1,x0);w=b-a                          # 오르는 쪽에서 본 왼쪽에서 오른쪽
            for q0,n in FL:
                z=lane(q0)
                for i in range(n):
                    y=q0+i*TR;F.quad('zd_step',(a,Y(d,y),z+i*RI),(w,0,0),(0,0,RI),res=.12,uvm=1.2);F.quad('zd_step',(a,Y(d,y),z+(i+1)*RI),(w,0,0),(0,d*TR,0),res=.12,uvm=1.2);F.quad('zd_nose',(a,Y(d,y)-d*.003,z+(i+1)*RI+.003),(w,0,0),(0,d*.045,0),sub=(3,1))
                p=[s.w(a,Y(d,q0),z),s.w(b,Y(d,q0),z),s.w(b,Y(d,q0+3.5),z+n*RI),s.w(a,Y(d,q0+3.5),z+n*RI)];B.col.append(np.array([[p[0],p[1],p[2]],[p[0],p[2],p[3]]]));RAISEDZ.append((z+n*RI,True,s.poly(x0,x1,*sorted((Y(d,q0),Y(d,q0+3.5))))))
            p=[s.w(a,Y(d,SL),F1),s.w(b,Y(d,SL),F1),s.w(b,Y(d,SL+.06),F1),s.w(a,Y(d,SL+.06),F1)];B.col.append(np.array([[p[0],p[1],p[2]],[p[0],p[2],p[3]]]))       # 위층 바닥과 6cm 겹치는 턱(충돌만)
            for q0 in(3.5,9.):
                z=lane(q0);F.quad('zd_step',(a,Y(d,q0),z),(w,0,0),(0,d*2.,0),res=.12,uvm=1.2,collide=True);RAISEDZ.append((z,False,s.poly(x0,x1,*sorted((Y(d,q0),Y(d,q0+2.))))))
            # 옆벽: 계단 줄에서 보이는 면. 바닥은 계단을 따라감
            K=[0,3.5,5.5,9.,11.,SL]
            for x,sg in((x0,1),(x1,-1)):
                for q,r in zip(K,K[1:]):
                    P=[s.w(x,Y(d,q),lane(q)-.02),s.w(x,Y(d,r),lane(r)-.02),s.w(x,Y(d,r),F1+.95),s.w(x,Y(d,q),F1+.95)];U=[(Y(d,q_)/1.2,-z_/1.2) for q_,z_ in((q,lane(q)),(r,lane(r)),(r,F1+.95),(q,F1+.95))]
                    if (d>0)!=(sg>0):P=[P[1],P[0],P[3],P[2]];U=[U[1],U[0],U[3],U[2]]
                    P4('zd_tilew',P,.12,uv=U)
                    a_,b_=s.w(x,Y(d,q),lane(q)-.1),s.w(x,Y(d,r),lane(r)-.1);t_=np.array([0,0,2.3]);B.col.append(np.array([[a_,b_,b_+t_],[a_,b_+t_,a_+t_]]))
                f=F.d((-sg,0,0))[:2]
                for h_ in(.85,.62):rail([s.w(x+sg*.07,Y(d,-.25+.25 if q==0 else q),lane(q)+h_) for q in K],wall_=f)
            # 아래쪽 끝: 천장(2.5)부터 위를 막는 벽, 위쪽 끝: 아래를 막는 벽(콩코스에서 보임)
            y=Y(d,0);F.quad('zd_white',(b,y,2.5),(-w,0,0),(0,0,F1+.95-2.5),res=.13)
        # 줄 사이 벽과 난간 윗면
        for x0,x1 in((-SH,-SH+.14),(-.12,.12),(SH-.14,SH)):F.quad('zd_step',(x0,-hy,F1+.95),(x1-x0,0,0),(0,SL,0),res=.13,uvm=1.2)
        for y,f in((-hy,'y'),(hy,'Y')):F.box('zd_tilew',-.12,.12,y,y,0,F1+.95,f,uvm=1.2,res=.12)
