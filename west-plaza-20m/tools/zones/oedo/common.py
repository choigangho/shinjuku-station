# 오에도선 두 구역(승강장 z_oedo, 지하 4층 통로 z_oedo_b4)이 함께 쓰는 좌표계와 도구. zone.py에서 exec로 읽는다
# 좌표: u 동쪽(선로에 직각), t 북쪽(선로 방향), h 바닥에서 위로. 원점은 신선 쪽 통로와 만나는 점, 북쪽은 방위 344.3도
import sys,zone_polish as ZP
if ODIR not in sys.path:sys.path.insert(0,ODIR)
from zo_atlas import AO,AO2
C0=np.array([-139.8,-130.0]);NA=np.array([-.2706,.9627]);EA=np.array([.9627,.2706]);Z7,Z4=-31.3,-16.2
W=PR.Fr(B,C0,-NA,ZJ['floor'])
R2=lambda u0,u1,t0,t1:Polygon([W.p((a,b,0))[:2] for a,b in((u0,t0),(u1,t0),(u1,t1),(u0,t1))])
def patch(mat,P,res=.12,uvm=(1.,1.),uv0=(0.,0.),col=False):
    """네 점(반시계)으로 만든 면 하나와 라이트맵. P는 (u,t,h)"""
    P=[W.p(p) for p in P];lu=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));lv=max(np.linalg.norm(P[3]-P[0]),np.linalg.norm(P[2]-P[1]));w,h=max(2,int(lu/res)+1),max(2,int(lv/res)+1)
    n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);bl=lambda a,b:P[0]*((1-a)*(1-b))+P[1]*(a*(1-b))+P[2]*(a*b)+P[3]*((1-a)*b)
    a=np.clip(np.linspace(0,1,w),.004,.996)[None,:,None];b=np.clip(np.linspace(0,1,h),.01,.99)[:,None,None];ch=B.chart(bl(a,b)+n*.004,np.broadcast_to(n,(h,w,3)))
    a=np.array([0,1,1,0.]);b=np.array([0,0,1,1.]);B.addfix(mat,np.array(P),np.tile(n,(4,1)),np.c_[uv0[0]+a*lu/uvm[0],uv0[1]-b*lv/uvm[1]],[[0,1,2],[0,2,3]],B.cuv(ch,a,b),col)
def sweep(mat,prof,t0,t1,sg=1,res=.14,uvm=(2.,2.),step=11.,smooth=True):
    """(u,h) 단면을 t로 민 곡면. 법선은 단면 진행 방향의 왼쪽(sg=1) 또는 오른쪽(-1)"""
    p=np.array(prof,float);d=np.diff(p,axis=0);l=np.hypot(*d.T);s=np.r_[0,np.cumsum(l)];sn=np.c_[-d[:,1],d[:,0]]/l[:,None]*sg
    if not smooth and len(p)>2:
        for i in range(len(p)-1):sweep(mat,p[i:i+2],t0,t1,sg,res,uvm,step)
        return
    vn=np.array([(sn[max(i-1,0)]+sn[min(i,len(sn)-1)]) for i in range(len(p))]);vn/=np.linalg.norm(vn,axis=1)[:,None];n=max(1,int(round((t1-t0)/step)));m=len(p)
    for i in range(n):
        a,b=t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n;w=max(2,int((b-a)/res)+1);h=max(2,int(s[-1]/res)+1);q=np.clip(np.linspace(0,1,h),.012,.988)*s[-1];I=lambda c:np.interp(q,s,c)
        Q=np.stack([I(p[:,0]),I(p[:,1])],-1);N=np.stack([I(vn[:,0]),I(vn[:,1])],-1);N/=np.linalg.norm(N,axis=1)[:,None];T=np.clip(np.linspace(0,1,w),.003,.997)*(b-a)+a
        L=np.stack(np.broadcast_arrays(Q[:,None,0],T[None,:],Q[:,None,1]),-1);NL=np.stack(np.broadcast_arrays(N[:,None,0],np.zeros((1,w)),N[:,None,1]),-1);NW=NL@W.R.T
        ch=B.chart(L@W.R.T+W.o+NW*.005,NW);V=[];Nn=[];U=[];LM=[]
        for j in range(m):
            for e,t in((0,a),(1,b)):V.append(W.p((p[j,0],t,p[j,1])));Nn.append(W.d((vn[j,0],0,vn[j,1])));U.append((t/uvm[0],-s[j]/uvm[1]));LM.append(B.cuv(ch,e,s[j]/s[-1]))
        B.addfix(mat,V,Nn,U,[f for j in range(m-1) for f in([2*j,2*j+1,2*j+3],[2*j,2*j+3,2*j+2])],np.array(LM))
def floor(mat,u0,u1,t0,t1,h=0.,res=.10,uvm=3.6,step=10.8,col=True,up=True):
    n=max(1,int(np.ceil((t1-t0)/step-1e-6)))
    for i in range(n):
        a,b=t0+i*step,min(t0+(i+1)*step,t1)
        if up:patch(mat,[(u0,a,h),(u1,a,h),(u1,b,h),(u0,b,h)],res,(uvm,uvm),(u0/uvm,-a/uvm),col)
        else:patch(mat,[(u0,b,h),(u1,b,h),(u1,a,h),(u0,a,h)],res,(uvm,uvm),(u0/uvm,b/uvm))
def wallc(u0,t0,u1,t1,h0=0.,h1=2.4):
    a,b,c,d=(W.p(q) for q in((u0,t0,h0),(u1,t1,h0),(u1,t1,h1),(u0,t0,h1)));B.col.append(np.array([[a,b,c],[a,c,d]]))
def boxc(u0,u1,t0,t1,h1=2.4,h0=0.):
    for q in((u0,t0,u1,t0),(u1,t0,u1,t1),(u1,t1,u0,t1),(u0,t1,u0,t0),(u0,t0,u1,t1),(u0,t1,u1,t0)):wallc(*q,h0,h1)
def seg(mat,u0,u1,t0,t1,h0,h1,faces,step=5.5,res=None,**k):
    n=max(1,int(round((t1-t0)/step)))
    for i in range(n):W.box(mat,u0,u1,t0+(t1-t0)*i/n,t0+(t1-t0)*(i+1)/n,h0,h1,faces,res=res,**k)
DIR={'E':EA,'W':-EA,'N':NA,'S':-NA}
def panel(u,t,h0,w,h,k,face,lit=False,fr='zo_steel',th=.03,mir=False):
    """벽이나 판에 붙은 그림. 방향 face를 봄. (u,t)는 뒷면 가운데"""
    F=PR.Fr(B,W.p((u,t,0))[:2],DIR[face] if isinstance(face,str) else face,ZJ['floor']+h0)
    if fr:F.box(fr,-w/2-.025,w/2+.025,-th,0,-.025,h+.025,'xXyzZ')
    F.quad(('zo_lit' if lit else 'zo_at')+('' if k in AO else '2'),(-w/2,-th-.004,0),(w,0,0),(0,0,h),uv=AO[k] if k in AO else AO2[k],sub=(max(1,int(w/.35)),max(1,int(h/.35))))
def pdoor(u,t,face,w=1.0,h=2.1,leaf='jdoor',pair=False,sg=True,kick=True,h0=0.):
    """벽의 기계실 문: 문틀, 문짝, 손잡이. (u,t)는 벽면"""
    ZP.door(PR.Fr(B,W.p((u,t,0))[:2],DIR[face],ZJ['floor']+h0),-w/2,w/2,0,h,leaf,pair,plate=False,kick=kick)
    if sg:panel(u,t,h0+1.5,.3,.14,'door',face,fr=None,th=.036)
def guide(S,h=.0,pads=()):
    """점자블록. (u,t) 가운데 선들과 멈춤 줄"""
    g=lambda L:[(W.p((*a,0))[:2],W.p((*b,0))[:2]) for a,b in L];ZP.tactile(B,g(S),ZJ['floor']+h,pads=g(pads))
def put(name,u,t,face,h=0.,col=True):p=W.p((u,t,h));PP.place(B,name,p[0],p[1],PP.facing(*DIR[face]),p[2],col)
def lamp(u,t,h,k):LAMPS.append((*W.p((u,t,h)),k))
def fixture(u,t,h,L=1.25,axis='t',k=3):
    """형광등 두 줄이 든 등기구"""
    a,b=(.16,L/2) if axis=='t' else (L/2,.16);W.box('trim',u-a,u+a,t-b,t+b,h-.05,h,'xXyYz')
    for o in(-.075,.075):W.box('tube',*((u+o-.03,u+o+.03,t-b+.03,t+b-.03) if axis=='t' else (u-a+.03,u+a-.03,t+o-.03,t+o+.03)),h-.085,h-.05,'xXyYz')
    lamp(u,t,h-.10,k)
# ---------- 넓힌 구역(z_oedo_s, z_oedo_n)이 함께 쓰는 도구
def frame(o=(0.,0.),d=(0.,1.)):
    """그리는 좌표계를 옮긴다. o는 원점 (u,t), d는 새 북쪽(오르는 쪽) 방향. 모두 처음 좌표계 기준. 인자 없이 부르면 처음으로 돌아온다"""
    global W,DIR
    n=EA*d[0]+NA*d[1];e=np.array([n[1],-n[0]]);W=PR.Fr(B,C0+EA*o[0]+NA*o[1],-n,ZJ['floor']);DIR={'E':e,'W':-e,'N':n,'S':-n}
def quad3(mat,Q,n,uv=None):Q=[W.p(x) for x in Q];n=W.d(n);n=n/np.linalg.norm(n);B.addfix(mat,Q,np.tile(n,(4,1)),np.zeros((4,2)) if uv is None else uv,[[0,1,2],[0,2,3]])
def esc(uc,t0,t1,h0,h1,OX):
    """멈춘 에스컬레이터 한 대. +t로 오른다. OX는 손잡이 밑 판의 폭 {1:(안,밖),-1:(밖,안)}"""
    ns=max(3,int(round((h1-h0)/.232)));dt=(t1-t0)/ns;dz=(h1-h0)/ns;hh=lambda t:np.interp(t,(t0,t1),(h0,h1))
    W.quad('mbase',(uc-.95,t0,h0-.42),(1.9,0,0),(0,t1-t0,h1-h0))      # 발판과 옆판 사이로 바깥이 보이지 않게
    for i in range(ns):
        t=t0+i*dt;h=h0+(i+1)*dz;W.quad('msteel',(uc-.5,t,h),(1.,0,0),(0,dt,0));W.quad('mbase',(uc-.5,t,h-dz),(1.,0,0),(0,0,dz));W.quad('yellowm',(uc-.5,t,h+.003),(1.,0,0),(0,.03,0))
        for o in(-.485,.46):W.quad('yellowm',(uc+o,t,h+.003),(.025,0,0),(0,dt,0))
    a,b=[W.p((uc-.62,t0,h0)),W.p((uc+.62,t0,h0))],[W.p((uc-.62,t1,h1)),W.p((uc+.62,t1,h1))];B.col.append(np.array([[a[0],a[1],b[1]],[a[0],b[1],b[0]]]))
    W.quad('msteel',(uc-.5,t0-.9,h0+.004),(1.,0,0),(0,.9,0));W.quad('msteel',(uc-.5,t1,h1+.004),(1.,0,0),(0,.9,0));pts=[(t0-.55,h0),(t0,h0),(t1,h1),(t1+.55,h1)]
    for s in(-1,1):
        x=uc+s*.62
        for (ta,ha),(tb,hb) in zip(pts,pts[1:]):
            n=max(1,int((tb-ta)/2.5));T=np.linspace(ta,tb,n+1);H=np.linspace(ha,hb,n+1);F=[g for i in range(n) for g in([2*i,2*i+2,2*i+3],[2*i,2*i+3,2*i+1])]
            for sg in(-1,1):
                for m,p,q,o in(('zo_steel',-.40,.30,.05 if sg==s else .115),('kglasst',.30,.88,.05)):B.addfix(m,[W.p((x+sg*o,a,c+e)) for a,c in zip(T,H) for e in(p,q)],np.tile(W.d((sg,0,0)),(2*n+2,1)),np.zeros((2*n+2,2)),F)
            nn=W.d((0,-(hb-ha),tb-ta));B.addfix('zo_steel',[W.p((x+o,a,c+.30)) for a,c in zip(T,H) for o in OX[s]],np.tile(nn/np.linalg.norm(nn),(2*n+2,1)),np.zeros((2*n+2,2)),[g for i in range(n) for g in([2*i,2*i+1,2*i+3],[2*i,2*i+3,2*i+2])])
            a,b=W.p((x,ta,ha-.2)),W.p((x,tb,hb-.2));B.col.append(np.array([[a,b,b+[0,0,1.5]],[a,b+[0,0,1.5],a+[0,0,1.5]]]))
        a,b=x+OX[s][0],x+OX[s][1]
        for P_ in([(a,t0-.55,h0),(b,t0-.55,h0),(b,t0-.55,h0+.3),(a,t0-.55,h0+.3)],[(b,t1+.55,h1),(a,t1+.55,h1),(a,t1+.55,h1+.3),(b,t1+.55,h1+.3)]):patch('zo_steel',P_,.15)
        W.tube('rubber',[(x,t0+d,h0+z) for d,z in((-.50,.22),(-.68,.42),(-.70,.62),(-.58,.83),(-.40,.91))]+[(x,t,hh(t)+.91) for t in np.linspace(t0,t1,8)]+[(x,t1+d,h1+z) for d,z in((.40,.91),(.58,.83),(.70,.62),(.68,.42),(.50,.22))],.038,10)
def shaft(t0,t1,h0,h1,a,b,fa,fb,so=1.75,ch=2.6,wall='zo_white',ads=()):
    """에스컬레이터 두 대가 든 경사 통로. a~t0는 아래 평평한 곳(바닥 재질 fa), t1~b는 위 평평한 곳(fb)"""
    sl=(h1-h0)/(t1-t0);hf=lambda t:float(np.interp(t,(t0,t1),(h0,h1)));c0,c1=t0-.4,t1-.4;hc=lambda t:float(np.interp(t,(c0,c1),(h0+ch,h1+ch)))
    if fa:floor(fa,-so,so,a,t0,h0)
    if fb:floor(fb,-so,so,t1,b,h1)
    K=sorted({a,t0,t1,b,c0,c1,*np.linspace(t0+4,t1-3,max(2,int((t1-t0)/5)))})
    for p,q in zip(K,K[1:]):
        for s in(-1,1):
            P_=[(s*so,p,hf(p)-.05),(s*so,q,hf(q)-.05),(s*so,q,hc(q)),(s*so,p,hc(p))];patch(wall,P_[::-1] if s>0 else P_,.12,(2.4,2.4));x=[W.p(z) for z in((s*so,p,hf(p)),(s*so,q,hf(q)),(s*so,q,hf(q)+2.2),(s*so,p,hf(p)+2.2))];B.col.append(np.array([[x[0],x[1],x[2]],[x[0],x[2],x[3]]]))
        patch('zo_slat',[(-so,q,hc(q)),(so,q,hc(q)),(so,p,hc(p)),(-so,p,hc(p))],.14,(2.,2.))
    for uc in(-.82,.82):esc(uc,t0,t1,h0,h1,{1:(-.115,so-1.44 if uc>0 else .20),-1:(-.20 if uc>0 else 1.44-so,.115)})
    for t in np.arange(t0+1.2,t1-.6,2.6):
        for s in(-1,1):
            q=lambda t_,o,d:(s*1.2+o,t_,hc(t_)-d)
            for m,w,d in(('trim',.16,.02),('tube',.07,.05)):quad3(m,[q(t-.6,-w,d),q(t+.6,-w,d),q(t+.6,w,d),q(t-.6,w,d)],(0,sl,-1.))
            LAMPS.extend((*W.p(q(t,0,.09)),k) for k in(8,2,2))
    for i,t in enumerate(ads):
        s=1 if i%2 else -1;h=hf(t)+1.15;x=s*(so-.012);u=AO[('ad2','ad4','ad1','ad3')[i%4]];U=np.array([(u[0],u[3]),(u[2],u[3]),(u[2],u[1]),(u[0],u[1])]);quad3('zo_at',[(x,t-.35,h-.35*sl),(x,t+.35,h+.35*sl),(x,t+.35,h+.85+.35*sl),(x,t-.35,h+.85-.35*sl)],(-s,0,0),U if s<0 else U[[1,0,3,2]])
    d=(t1-t0)/3;Z=ZJ['floor'];RAISEDZ.extend([(Z+h0,False,R2(-so,so,a,t0)),*[(Z+h0+(h1-h0)*(i+1)/3,True,R2(-so,so,t0+d*i,t0+d*(i+1))) for i in range(3)],(Z+h1,False,R2(-so,so,t1,b))])
    for x,y in((-.20,.20),(-so,-1.44),(1.44,so)):soft(x,y,t0-.55,t1+.55)
def soft(u0,u1,t0,t1,hard=''):
    """격자에서 빼는 덩어리. hard에 적지 않은 면은 0.4m보다 잘게 나눠 밀기 검사에서 뺀다(경사로 쪽과 열린 면)"""
    P=[]
    for f,a,b in(('S',(u0,t0),(u1,t0)),('E',(u1,t0),(u1,t1)),('N',(u1,t1),(u0,t1)),('W',(u0,t1),(u0,t0))):
        n=1 if f in hard else int(np.hypot(b[0]-a[0],b[1]-a[1])/.4)+1;P+=[W.p((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,0))[:2] for i in range(n)]
    SOLIDZ.append(np.array(P+P[:1]))
def wallt(mat,p,q,h0,h1,uvm=(2.4,2.6),res=.12,base=True,col=True,step=11.):
    """(u,t) p에서 q로 가는 벽. 진행 방향의 왼쪽을 봄"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p));n=max(1,int(np.ceil(L/step)));d=(q-p)/L;m=np.array([-d[1],d[0]])
    for i in range(n):a,b=p+(q-p)*i/n,p+(q-p)*(i+1)/n;patch(mat,[(*b,h0),(*a,h0),(*a,h1),(*b,h1)],res,uvm)
    if base:o=m*.012;quad3('mbase',[(*(q+o),h0),(*(p+o),h0),(*(p+o),h0+.10),(*(q+o),h0+.10)],(*m,0))
    if col:wallc(*p,*q,h0,h0+2.4)
