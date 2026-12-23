# 도청 방향 지하 보행로(남쪽)의 선형. 굽은 좌표 (u 북쪽=찻길 쪽, t 서쪽). u=0은 남쪽 벽, u=7은 움직이는 보도 앞, u=10은 찻길 쪽 벽
# 근거: 동쪽 끝(x -235)에서 x -367까지는 국교성 실내지도의 벽선. 그 서쪽은 도쿄도 점군으로 잰 지상 도로와 서쪽 출구 옆 지하 도로의 가운데 선에서 같은 거리(17.7m)를 뺀 선(계산)
import numpy as np
from scipy.interpolate import PchipInterpolator
class Line:
    def __init__(s,pts):
        p=np.array(sorted(pts,key=lambda q:-q[0]),float);w=-p[:,0];f=PchipInterpolator(w,p[:,1]);g=np.arange(w[0],w[-1]+1e-6,.5);y=f(g)
        k=np.ones(41)/41;Y=np.convolve(np.pad(y,20,'reflect',reflect_type='odd'),k,'valid')          # 20m에 걸쳐 부드럽게 꺾임
        x=-g;l=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(Y)))];d0=np.array([x[0]-x[4],Y[0]-Y[4]]);d0/=np.hypot(*d0);d1=np.array([x[-1]-x[-5],Y[-1]-Y[-5]]);d1/=np.hypot(*d1)
        s.x=np.r_[x[0]+d0[0]*80,x,x[-1]+d1[0]*160];s.y=np.r_[Y[0]+d0[1]*80,Y,Y[-1]+d1[1]*160];s.t=np.r_[-80,l,l[-1]+160];s.len=l[-1]
        dx,dy=np.gradient(s.x,s.t),np.gradient(s.y,s.t);h=np.hypot(dx,dy);s.e=np.c_[dy/h,-dx/h]                                          # 북쪽을 보는 단위 벡터
        s.e[0]=s.e[1]=[d0[1]*-1,d0[0]];s.e[-1]=s.e[-2]=[d1[1],-d1[0]]
    def o(s,t):return np.stack([np.interp(t,s.t,s.x),np.interp(t,s.t,s.y)],-1)
    def E(s,t):
        v=np.stack([np.interp(t,s.t,s.e[:,0]),np.interp(t,s.t,s.e[:,1])],-1);return v/np.linalg.norm(v,axis=-1,keepdims=True)
    def p(s,u,t):u,t=np.broadcast_arrays(np.asarray(u,float),np.asarray(t,float));return s.o(t)+s.E(t)*u[...,None]
    def inv(s,q):
        q=np.atleast_2d(np.asarray(q,float));t=np.interp(-q[:,0],-s.x,s.t)
        for _ in range(12):d=q-s.o(t);e=s.E(t);t=t+d[:,0]*-e[:,1]+d[:,1]*e[:,0]
        return np.c_[((q-s.o(t))*s.E(t)).sum(1),t]
TW=Line([(-231.4,159.8),(-300.,156.87),(-367.1,154.0),(-410.,148.2),(-456.,141.2),(-502.,134.2),(-541.,127.8)])
tx=lambda x:float(np.interp(-x,-TW.x,TW.t))
T1=round(tx(-538.),2)                                                      # 서쪽 출구의 문(점군: 위 도로의 가장자리)
PI=5.2;C0=8.                                                               # 기둥 간격(사진 각도로 계산 4.6~5.3)과 첫 기둥
KC=[C0+PI*k for k in range(200) if C0+PI*k<T1-1.]
A0,A1=KC[0],KC[27];B0,B1=KC[31],KC[-4]                                      # 움직이는 보도 두 구간(추정)
H,HC,HM=3.33,3.80,3.45                                                     # 낮은 천장, 등이 있는 홈, 움직이는 보도 천장(사진 각도로 계산)
MZ=.40                                                                     # 움직이는 보도 높이(계산)
RL=4.                                                                      # 앞뒤 경사 길이
R1=(KC[19]-2.6,KC[19]-2.6+PI*5)                                            # 가게와 건물 입구가 있는 들어간 곳
ST=[(tx(-379.8)-1.6,tx(-379.8)+1.6),(tx(-394.8)-1.6,tx(-394.8)+1.6)]       # 지상 계단 두 곳(OSM)
R2=(tx(-431.)-4.2,tx(-431.)+4.2)                                           # 서쪽 건물 입구(OSM)
if __name__=='__main__':print('길이',TW.len,'T1',T1,'R1',R1,'ST',ST,'R2',R2,'MW',A0,A1,B0,B1);[print(t,TW.p(0,t).round(1),TW.p(10,t).round(1),TW.E(t).round(3)) for t in(-5,0,6,50,130,136,150,200,300,T1,T1+20)]
