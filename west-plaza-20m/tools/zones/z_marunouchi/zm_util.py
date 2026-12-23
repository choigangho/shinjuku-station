# 마루노우치선 두 구역(승강장, 위층 통로)이 함께 쓰는 도구. zone.py가 exec로 불러온다
# 승강장 좌표 W(u,v,h): u는 가운데 선을 따라 동쪽, v는 북쪽(왼쪽), h는 승강장 바닥에서 위로.
# 가운데 선과 폭은 실내지도 B2의 기둥 두 줄(확인)에서 구함: x 15까지 곧고 그 동쪽은 남쪽으로 휘며(R 약 360m) 좁아진다
sys.path.insert(0,os.path.join(ZDIR,'../z_marunouchi'));import zone_polish as ZPL
from tex import O as _O
import importlib.util as _iz;_q=_iz.spec_from_file_location('zm_tex',os.path.join(ZDIR,'../z_marunouchi/tex.py'));_t=_iz.module_from_spec(_q);_q.loader.exec_module(_t);ZA=_t.ZA
ZP=-5.40;ZU=-2.10;ZUC=.63;PCH=2.50                                                        # 승강장 바닥(계단 20단 x .165, 추정), 위층 바닥과 천장, 승강장 천장(사진 계산)
O0=np.array([-43.13,286.55]);A0=np.arctan2(.1187,1.);UB=58.6;KC=.00276                       # 시작점, 방향, 휘기 시작하는 u, 휜 정도
_u=np.arange(-60,140,.1);_a=A0-KC*np.maximum(_u-UB,0);_c=O0+np.c_[np.cumsum(np.cos(_a)),np.cumsum(np.sin(_a))]*.1;_c-=[np.interp(0,_u,_c[:,k]) for k in(0,1)]-O0
_cu,_cv=np.array([(-60,3.51),(58,3.51),(64,3.44),(69,3.41),(74,3.33),(79,3.18),(84,3.06),(94,3.13),(109,2.43),(114,2.29),(119,2.12),(140,1.9)]).T            # 기둥 줄까지의 거리(실내지도)
def ctr(u):return np.array([np.interp(u,_u,_c[:,0]),np.interp(u,_u,_c[:,1])]),np.interp(u,_u,_a)
def W3(u,v,h):
    """W 좌표를 세계 좌표로. 기둥 줄 안쪽은 폭에 맞춰 줄고 바깥쪽은 같은 거리만큼 밀린다"""
    p,a=ctr(u);k=np.interp(u,_cu,_cv);v=v*k/3.51 if abs(v)<3.51 else v+np.sign(v)*(k-3.51);return np.array([p[0]-np.sin(a)*v,p[1]+np.cos(a)*v,ZP+h])
def Winv(x,y):
    """세계 좌표의 u, v(늘임 없이)"""
    i=np.argmin((_c[:,0]-x)**2+(_c[:,1]-y)**2);d=np.array([x,y])-_c[i];a=_a[i];return _u[i]+d@[np.cos(a),np.sin(a)],d@[-np.sin(a),np.cos(a)]
def q4(mat,P,res=None,uvm=1.,uv=None,sub=(1,1),collide=False,UV=None):
    """네 점(반시계, 앞에서 보아)의 면. 휘어 있어도 된다. UV: 네 점의 그림 좌표"""
    P=np.asarray(P,float);nu,nv=sub;a,b=[k.ravel() for k in np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1))]
    f=lambda a,b:P[0]*((1-a)*(1-b))[...,None]+P[1]*(a*(1-b))[...,None]+P[2]*(a*b)[...,None]+P[3]*((1-a)*b)[...,None]
    n=np.cross(P[2]-P[0],P[3]-P[1]);n/=np.linalg.norm(n);V=f(a,b);lu,lv=np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[3]-P[0])
    if UV is not None:U=np.asarray(UV,float);t=U[0]*((1-a)*(1-b))[:,None]+U[1]*(a*(1-b))[:,None]+U[2]*(a*b)[:,None]+U[3]*((1-a)*b)[:,None]
    elif uv is not None:t=np.c_[uv[0]+a*(uv[2]-uv[0]),uv[3]+b*(uv[1]-uv[3])]
    else:t=np.c_[a*lu/uvm,-b*lv/uvm]
    L=None
    if res:
        w,h=max(2,int(round(lu/res))+1),max(2,int(round(lv/res))+1);g,k=np.meshgrid(np.linspace(.004,.996,w),np.linspace(.004,.996,h));Q=f(g,k)+n*.003;L=B.cuv(B.chart(Q,np.broadcast_to(n,Q.shape)),a,b)
    F=[t_ for j in range(nv) for i in range(nu) for k in[j*(nu+1)+i] for t_ in([k,k+1,k+nu+2],[k,k+nu+2,k+nu+1])];B.addfix(mat,V,np.tile(n,(len(V),1)),t,F,L,collide)
def wq(mat,pts,**k):q4(mat,[W3(*p) for p in pts],**k)
def wbox(mat,u0,u1,v0,v1,h0,h1,faces='uUvVZ',res=None,uvm=1.,collide=False,sub=None,step=5.1):
    """W 좌표의 상자. u 서쪽 면, U 동쪽 면, v 남쪽 면, V 북쪽 면, Z 위, z 아래. 길면 step마다 나눠 휜 선을 따른다"""
    n=max(1,int(np.ceil((u1-u0)/step)));e=np.linspace(u0,u1,n+1)
    for i,(a,b) in enumerate(zip(e,e[1:])):
        F=dict(v=((a,v0,h0),(b,v0,h0),(b,v0,h1),(a,v0,h1)),V=((b,v1,h0),(a,v1,h0),(a,v1,h1),(b,v1,h1)),Z=((a,v0,h1),(b,v0,h1),(b,v1,h1),(a,v1,h1)),z=((a,v1,h0),(b,v1,h0),(b,v0,h0),(a,v0,h0)))
        if i==0:F['u']=((a,v1,h0),(a,v0,h0),(a,v0,h1),(a,v1,h1))
        if i==n-1:F['U']=((b,v0,h0),(b,v1,h0),(b,v1,h1),(b,v0,h1))
        for k in faces:
            if k in F:wq(mat,F[k],res=res,uvm=uvm,sub=sub or (max(1,int((b-a)/1.2)) if k in'vVZz' and not res else 1,1))
        if collide:wcol((a,v0),(b,v0),h0,h1);wcol((a,v1),(b,v1),h0,h1);wcol((a,v0),(b,v1),h0,h1);wcol((a,v1),(b,v0),h0,h1)
    if collide:wcol((u0,v0),(u0,v1),h0,h1);wcol((u1,v0),(u1,v1),h0,h1)
def wcol(p,q,h0=0.,h1=2.3):
    a,b=[W3(*k,h) for k in(p,q) for h in(h0,h1)][::2],[W3(*k,h) for k in(p,q) for h in(h0,h1)][1::2];B.col.append(np.array([[a[0],a[1],b[1]],[a[0],b[1],b[0]]]))
def wpoly(u0,u1,v0,v1,step=2.):
    n=max(1,int(np.ceil((u1-u0)/step)));e=np.linspace(u0,u1,n+1);return Polygon([W3(u,v0,0)[:2] for u in e]+[W3(u,v1,0)[:2] for u in e[::-1]])
def wfrm(u,v,f,h=0.):
    """W의 (u,v)에 놓는 물건의 좌표틀. f: 보는 쪽 u 서, U 동, v 남, V 북"""
    p=W3(u,v,h);a=ctr(u)[1];e=np.array([np.cos(a),np.sin(a)]);n=np.array([-e[1],e[0]]);return PR.Fr(B,p[:2],dict(u=-e,U=e,v=-n,V=n)[f],ZP+h)
def zsign(F,x,z,w,h,k,lit=True,fr='msteel',th=.04,sub=None):
    """벽에 붙은 판 하나. F의 앞면"""
    if fr:F.box(fr,x-w/2-.03,x+w/2+.03,-th,0,z-.03,z+h+.03,'xXyzZ')
    F.quad('zm_atlit' if lit else 'zm_at',(x-w/2,-(th if fr else 0)-.004,z),(w,0,0),(0,0,h),uv=ZA[k],sub=sub or (max(1,int(w/.5)),max(1,int(h/.5))))
def zhang(F,w,h,z,k1,k2,top,dark='mnavy'):
    """천장에 매단 안내판: 앞뒤 그림"""
    F.box(dark,-w/2-.02,w/2+.02,-.07,.07,z-.02,z+h+.02,'xXyYzZ');F.quad('zm_atlit',(-w/2,-.074,z),(w,0,0),(0,0,h),uv=ZA[k1],sub=(6,2));F.quad('zm_atlit',(w/2,.074,z),(-w,0,0),(0,0,h),uv=ZA[k2],sub=(6,2))
    for x in(-w*.36,w*.36):F.box('blackm',x-.02,x+.02,-.02,.02,z+h+.02,top,'xXyY')
def flight(P,n,rise,run,x0,x1,mat='zm_step',nose='kstrip',dy=0.):
    """P(x,y,z)->세계. y 앞으로 가며 내려가는 n단. 걷는 면은 매끈한 경사"""
    f=lambda *p:P(*p)
    for i in range(n):
        y=i*run;q4(mat,[f(x1,y,-(i+1)*rise),f(x0,y,-(i+1)*rise),f(x0,y,-i*rise),f(x1,y,-i*rise)],res=.12,uvm=2.5)
        q4(mat,[f(x0,y,-(i+1)*rise),f(x1,y,-(i+1)*rise),f(x1,y+run,-(i+1)*rise),f(x0,y+run,-(i+1)*rise)],res=.12,uvm=2.5)
        q4(nose,[f(x0,y-.05,-i*rise+.004),f(x1,y-.05,-i*rise+.004),f(x1,y,-i*rise+.004),f(x0,y,-i*rise+.004)],sub=(4,1))
def scol(P,x0,x1,y0,z0,y1,z1):a,b,c,d=P(x0,y0,z0),P(x1,y0,z0),P(x1,y1,z1),P(x0,y1,z1);B.col.append(np.array([[a,b,c],[a,c,d]]))
def grips(P,x,pts,hs=((.86,.021),(.64,.017))):
    for h,r in hs:B.tube('steel',[P(x,y,z+h) for y,z in pts],r,8)
UW1=Winv(-75.86,281.77)[0]                                                                  # 서쪽 계단 위 끝(기존 모형의 막힌 계단 구멍 서쪽 변)
UE1=Winv(53.13,296.2)[0];SR,ST,SN=.165,.30,20;SL=SR*0+ST*SN                                  # 동쪽 계단 위 끝(실내지도), 단 높이·너비·수
WV0,WV1=-3.11,1.36;EV=2.90;UE0=UE1-10.0                                                    # 서쪽 계단의 남북 끝, 동쪽 계단 칸의 절반 폭과 서쪽 끝
WELLE=wpoly(UE0,UE1,-EV,EV)
