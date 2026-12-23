# 오다큐 두 구역(지하 z_odakyu, 지상 z_odakyu_1f)이 함께 쓰는 선형. 굽은 선로를 따라가는 좌표 (u 동쪽, t 북쪽)
# 근거: 승강장 끝선과 선로는 OSM(ODbL, © OpenStreetMap contributors), 지상 승강장의 폭은 2016-12 사진의 각도로 계산
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
N0=np.array([-.11,1.])/np.hypot(.11,1.)                                 # 북쪽 끝의 곧은 방향(두 층이 같음)
E0=np.array([N0[1],-N0[0]])
class Line:
    """(u,t) -> (x,y). t=0은 y=0, 북쪽으로 갈수록 커짐. 마지막 점 북쪽은 곧은 선"""
    def __init__(s,pts):
        p=np.array(sorted(pts,key=lambda q:q[1]),float);c=CubicSpline(p[:,1],p[:,0],bc_type=('natural',(1,-.11)));y=np.arange(p[0,1]-14,p[-1,1]+1e-6,.25);x=c(y)
        l=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];l-=np.interp(0,y,l);s.y=np.r_[y,y[-1]+N0[1]*120];s.x=np.r_[x,x[-1]+N0[0]*120];s.t=np.r_[l,l[-1]+120]
        g=c(y,1);n=np.c_[np.ones_like(g),-g]/np.hypot(1,g)[:,None];s.e=np.r_[n,n[-1:]]
    def o(s,t):return np.stack([np.interp(t,s.t,s.x),np.interp(t,s.t,s.y)],-1)
    def E(s,t):
        v=np.stack([np.interp(t,s.t,s.e[:,0]),np.interp(t,s.t,s.e[:,1])],-1);return v/np.linalg.norm(v,axis=-1,keepdims=True)
    def p(s,u,t):u,t=np.broadcast_arrays(np.asarray(u,float),np.asarray(t,float));return s.o(t)+s.E(t)*u[...,None]
    def inv(s,q):
        q=np.atleast_2d(np.asarray(q,float));t=np.interp(q[:,1],s.y,s.t)
        for _ in range(12):d=q-s.o(t);e=s.E(t);t=t+d[:,0]*-e[:,1]+d[:,1]*e[:,0]
        return np.c_[((q-s.o(t))*s.E(t)).sum(1),t]
    def fn(s,pts):
        """(x,y) 점들을 지나는 선을 u(t) 함수로"""
        k=s.inv(pts);k=k[np.argsort(k[:,1])];f=PchipInterpolator(k[:,1],k[:,0],extrapolate=False);a,b=k[0],k[-1]
        return lambda t:np.where(np.asarray(t)<=a[1],a[0],np.where(np.asarray(t)>=b[1],b[0],np.nan_to_num(f(np.clip(t,a[1],b[1])))))
# ---------- 지하
UG=Line([(-93.6,57.),(-88.85,18.),(-78.1,-30.),(-71.3,-57.),(-45.3,-137.)])
_m=lambda a,b:[((p[0]+q[0])/2,(p[1]+q[1])/2) for p,q in zip(a,b)]
S1=UG.fn(_m([(-101.6,56),(-96.7,15.7),(-87.8,-32.8),(-82.9,-49.5),(-48.6,-137.4)],[(-97.8,56.4),(-93,17),(-82.2,-30.4),(-77.6,-50.),(-46.5,-137.3)]))      # 9·10번 선로 가운데
S2=UG.fn(_m([(-89.4,57.4),(-84.7,18.8),(-74,-29.3),(-67.5,-56.2),(-44.2,-136.7)],[(-83.9,58),(-79,19.6),(-70.7,-29.1),(-63.9,-55.),(-41.6,-136.1)]))        # 7·8번 선로 가운데
SW=1.6                                                                    # 선로 자리의 반폭
WW=UG.fn([(-105.5,55.6),(-100.7,15.1),(-91.5,-34.),(-85.8,-53.6),(-50.8,-138.)])                # 10번 승강장 벽
WE=UG.fn([(-78.6,52.),(-74.7,20.5),(-65.8,-28.2),(-61.5,-47.6),(-39.6,-135.5)])                # 7번 승강장 벽
LOW=-1.05                                                                 # 지하 승강장 바닥(계단 7단 x .15로 추정)
F1=5.10                                                                   # 지상 승강장 바닥(계단 30단 x .17로 추정)
# ---------- 지상
_wx=[(-114.5,108.2),(-113.1,96.6),(-111.3,81.),(-108.8,58.2),(-107.5,47.4),(-106.8,42.2),(-99.2,1.6),(-94.5,-20.8),(-88.,-43.1),(-85.8,-50.8),(-72.5,-94.3)]
_ex=[(-71.9,113.5),(-71.2,101.2),(-69.1,78.3),(-66.3,53.3),(-61.7,18.2),(-57.4,-4.4),(-51.6,-32.2),(-48.4,-47.9),(-40.6,-84.5)]
GF=Line([(-91.9,100.),(-87.55,55.),(-79.6,8.),(-70.9,-28.),(-57.,-90.)])
GW,GE=GF.fn(_wx),GF.fn(_ex)
_ky=np.array([-94.,-88.,-50.,0.,50.,120.]);_w=lambda *v:PchipInterpolator(_ky,v)
P1,P23,P45,P6=_w(5.8,5.8,4.2,3.2,3.,3.),_w(6.4,6.4,9.3,10.8,11.1,11.1),_w(6.6,6.6,9.6,10.9,11.2,11.2),_w(5.9,5.9,5.4,6.5,7.3,7.3)
GS=3.1                                                                    # 선로 자리의 폭(지상)
def gedges(t):
    """지상 승강장 끝선의 u: (1번 서쪽 끝, 2·3번 동·서, 4·5번 동·서, 6번 동쪽 끝)"""
    q=np.clip(t,-94,120);e=GE(t);a=e-P1(q);b=a-GS;c=b-P23(q);d=c-GS;f=d-P45(q);g=f-GS;w=GW(t);k=(e-w)-(P1(q)+P23(q)+P45(q)+P6(q)+3*GS);r=k/2;return a,b,c-r,d-r,f-2*r,g-2*r
# ---------- 두 층을 잇는 엇갈린 계단: 가운데 (x,y), 앞뒤 14.5m, 폭 4.4m
SCI=dict(L=(-94.76,74.88),S=(-81.41,75.37));SL,SH=14.5,2.2
FL=[(0,10),(5.5,10),(11.,10)];TR,RI=.35,.17                               # 계단참 두 곳을 둔 10단 x 3
def lane(s):
    """아래에서 s m 올라간 곳의 높이(0~5.1)"""
    return sum(np.clip((s-a)/3.5,0,1)*n*RI for a,n in FL)
def scibox(L,k):
    """그 선형 좌표에서 계단 블록의 자리: 서쪽 선, 가운데 선, 동쪽 선(t의 함수), 남쪽 끝 t, 북쪽 끝 t"""
    c=np.array(SCI[k]);q=lambda a:L.fn([c+E0*a-N0*SL/2,c+E0*a+N0*SL/2]);t=[float(L.inv([c+N0*s*SL/2])[0,1]) for s in(-1,1)];return q(-SH),q(0.),q(SH),t[0],t[1]
