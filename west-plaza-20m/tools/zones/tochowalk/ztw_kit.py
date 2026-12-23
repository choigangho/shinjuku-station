# 굽은 통로를 따라가는 (u,t) 좌표의 만들기 도구(오다큐 구역의 common.py에서 가져와 줄임). zone.py에서 exec로 읽는다. LN(선형)을 먼저 정할 것. h는 모두 z 절대 높이
from ztw_atlas import AO
V_=lambda f,t:f(t) if callable(f) else np.full(np.shape(t),float(f)) if np.ndim(t) else float(f)
def XP(u,t,h):return np.concatenate([LN.p(u,t),np.broadcast_to(np.asarray(h,float),np.broadcast(np.asarray(u,float),np.asarray(t,float)).shape)[...,None]],-1)
def br(a,b,st=5.):
    k=[a]+[v for v in np.arange(np.ceil(a/st)*st,b,st) if v>a+.3 and v<b-.3]+[b];return list(zip(k,k[1:]))
def P4(mat,P,res=.12,uvm=(1.,1.),uv=None,col=False,sub=None):
    """세계 좌표 네 점(반시계)의 면. uv는 네 꼭짓점의 그림 좌표나 (u0,v0,u1,v1)"""
    P=np.asarray(P,float);lu=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));lv=max(np.linalg.norm(P[3]-P[0]),np.linalg.norm(P[2]-P[1]))
    n=np.cross(P[2]-P[0],P[3]-P[1]);nl=np.linalg.norm(n)
    if nl<1e-6:return
    n/=nl;bl=lambda a,b:P[0]*((1-a)*(1-b))+P[1]*(a*(1-b))+P[2]*(a*b)+P[3]*((1-a)*b)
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
    F.quad('ztw_lit' if lit else 'ztw_at',(x-w/2,-th-.004,z),(w,0,0),(0,0,h),uv=AO[k],sub=(max(1,int(w/sub)),max(1,int(h/sub))))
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
def rail(P,sup=None,r=.021,m='steel',step=1.2,wall_=None):
    """손잡이: 세계 좌표 점들. wall_이면 그 방향(2D)으로 벽 받침"""
    B.tube(m,P,r,12,.5)
    if wall_ is not None:
        for a,b in zip(P,P[1:]):
            a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a)
            for s in np.arange(.2,L,step):q=a+(b-a)*s/L;B.tube('steel',[q-[0,0,.01],q+np.r_[np.array(wall_)*.06,-.05]],.007,6)
def soft(P):
    """격자에서만 빼는 덩어리: 변을 0.4m보다 잘게 나눠 밀기 검사에서 뺌(계단 줄과 붙은 벽)"""
    c=np.array(P.exterior.coords);return np.concatenate([a+(b-a)*np.arange(n)[:,None]/n for a,b in zip(c,c[1:]) for n in[int(np.hypot(*(b-a))/.4)+1]]+[c[:1]])
# ---------- 나무(지상 구역의 도구)
tube=lambda mat,P,r=.03,n=8:B.tube(mat,P,r,n)
_ico=None
def blob(mat,c,r,sq=.8,seed=0,rough=.22):
    """잎 덩어리: 울퉁불퉁한 공에 작은 잎 조각을 덧붙임"""
    g=np.random.default_rng(seed);nu,nv=12,7;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-1.35,1.5,nv);T,P=np.meshgrid(th,ph);k=1+rough*(np.sin(T*3+seed)*np.cos(P*4+seed*1.7)*.6+np.sin(T*5+seed*2.3)*np.cos(P*2)*.5);D=np.stack([np.cos(P)*np.cos(T),np.cos(P)*np.sin(T),np.sin(P)*sq],-1);V=(np.array(c)+D*(r*k)[...,None]).reshape(-1,3);N=D.reshape(-1,3)/np.linalg.norm(D.reshape(-1,3),axis=1,keepdims=True);w=nu+1
    F=[f for j in range(nv-1) for i in range(nu) for q in[j*w+i] for f in([q,q+1,q+w+1],[q,q+w+1,q+w])];B.addfix(mat,V,N,np.c_[T.ravel()/6.283*3*max(1,round(r)),P.ravel()*r*.45],F)
    m=int(46*r);t=g.uniform(0,6.283,m);p=g.uniform(-1.1,1.5,m);d=np.stack([np.cos(p)*np.cos(t),np.cos(p)*np.sin(t),np.sin(p)*sq],-1);o=np.array(c)+d*r*g.uniform(.95,1.22,m)[:,None];a=g.normal(0,1,(m,3));a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(a,d);b/=np.linalg.norm(b,axis=1,keepdims=True);s=g.uniform(.16,.34,m)[:,None]*min(1.2,r**.5);V=np.stack([o-a*s,o+a*s,o+b*s*1.3],1);n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    for sg in(1,-1):B.addfix(mat,V.reshape(-1,3),np.repeat(n*sg,3,0),g.random((m*3,2))*.4,np.arange(m*3).reshape(-1,3))
def tree(x,y,z,h,r,seed,lf=('zg_leaf','zg_leaf2')):
    g=np.random.default_rng(seed);tube('zg_trunk',[(x,y,z-.2),(x+.05,y,z+h*.3),(x+.1,y+.1,z+h*.7)],.09+h*.012,8);n=5+int(r*1.4)
    for i in range(n):a=i*2.4+g.uniform(0,1);q=r*.62*np.sqrt((i+.3)/n);blob(lf[0] if (i+seed)%3 else lf[1],(x+q*np.cos(a),y+q*np.sin(a),z+h*(.50+.42*(1-q/r)*g.uniform(.75,1.1))),r*g.uniform(.42,.56),.82,seed*31+i)
