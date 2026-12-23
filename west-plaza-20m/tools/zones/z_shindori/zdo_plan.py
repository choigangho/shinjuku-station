# 신주쿠도리 구역의 평면. 길에 맞춘 좌표(u 동남동, v 북북동, m). 세계 좌표는 xy(u,v)
# 근거: 연석과 건널목·차선은 도쿄도 점군의 높이와 색 그림에서 읽음(계산), 건물 앞선은 PLATEAU, 출구·가로등·나무 자리는 OpenStreetMap
import numpy as np
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
O0=np.array([240.,220.]);DU=np.array([.8751,-.4839]);DU=DU/np.hypot(*DU);DV=np.array([-DU[1],DU[0]])
xy=lambda u,v:O0+np.multiply.outer(np.asarray(u,float),DU)+np.multiply.outer(np.asarray(v,float),DV)
CU,CV=4.,2.
class Ground:
    def __init__(s,path):
        q=np.load(path);h=q['h'];xs=float(q['x0'])+np.arange(h.shape[0]);ys=float(q['y0'])+np.arange(h.shape[1]);s.X=np.arange(-45,58)*CU-.17;s.Y=np.arange(-27,28)*CV-.17
        a=np.clip(s.X-xs[0],0,len(xs)-1.001);b=np.clip(s.Y-ys[0],0,len(ys)-1.001);s.g=s.bi(h,a[:,None],b[None])
    @staticmethod
    def bi(h,a,b):
        i,j=np.floor(a).astype(int),np.floor(b).astype(int);u,v=a-i,b-j;return h[i,j]*(1-u)*(1-v)+h[i+1,j]*u*(1-v)+h[i,j+1]*(1-u)*v+h[i+1,j+1]*u*v
    def __call__(s,x,y):
        a=np.clip((np.asarray(x,float)-s.X[0])/CU,0,len(s.X)-1.0001);b=np.clip((np.asarray(y,float)-s.Y[0])/CV,0,len(s.Y)-1.0001);return s.bi(s.g,a,b)
bx=lambda u0,u1,v0,v1:box(min(u0,u1),min(v0,v1),max(u0,u1),max(v0,v1))
VE=47.
NK=[(-180,6.6),(68,6.6),(80,7.8),(230,7.6)];SK=[(-180,-4.4),(66,-4.6),(80,-5.6),(230,-5.6)]                 # 북쪽·남쪽 연석선(점군 높이)
MAIN=Polygon([*NK,*SK[::-1]])
SIDE=[bx(-130.2,-123.8,0,VE),bx(-78.4,-71.2,0,VE),bx(10.9,14.1,0,VE),bx(45.4,53.4,0,VE),bx(157.6,176.8,-VE,VE),bx(-62.6,-55.2,-VE,0),bx(34.6,40.8,-VE,0),bx(-156,-141.6,-VE,0)]
ROAD=unary_union([MAIN,*SIDE]);ROAD=unary_union([ROAD.buffer(4.,quad_segs=8).buffer(-4.,quad_segs=8),bx(157.6,176.8,-20,20).buffer(9,quad_segs=1).intersection(bx(150,184,-14,16)).intersection(Polygon([(157.6,16.5),(157.6,-14.5),(150.5,-5.6),(150.5,7.8)]).union(Polygon([(176.8,17),(176.8,-14),(184,-5.6),(184,7.6)])))]).buffer(1.5).buffer(-1.5)
# 건널목: (u0,u1,v0,v1,줄 방향). 'u'는 줄이 길 방향으로 김
XW=[(-144.9,-139.3,-4,6.2,'u'),(-128.2,-124.7,8.2,14.7,'v'),(-81,-75.5,-3.3,6.2,'u'),(-76.4,-71.4,7.1,13.2,'v'),(-55.2,-50.2,-4.1,6.3,'u'),(-64.5,-57.8,-10.,-4.6,'v'),(11.,14.9,8.2,12.1,'v'),(23.8,32.6,-3.5,6.1,'u'),(33.3,41.8,-9.1,-5.,'v'),(45.5,54.2,6.6,13.,'v'),(57.8,65.4,-3.6,6.2,'u'),(145.,153.4,-5.,7.4,'u'),(159.8,175.,17.,24.,'v'),(160.,174.,-20.,-12.5,'v'),(181.,189.5,-5.4,6.8,'u')]
XD=[((-62.4,5.4),(-72.6,-3.2),4.),((-60.5,1.2),(-54.8,-4.4),4.),((-60.6,4.2),(-56.2,6.),3.6),((38.2,6.),(54.,-3.6),4.),((35.,-4.6),(48.6,7.6),4.)]              # 비스듬한 건널목: 두 끝, 폭
CENTER=[(-138,-84.5),(-49.4,19.),(69,142),(192.6,226)]
cy=lambda u:np.interp(u,(60,100,142,190,230),(1.25,.5,.45,1.6,1.6))
STOP=[(-136.6,-4.,.9),(-84.,1.5,6.2),(-46.6,-4.2,1.),(19.4,1.5,6.2),(68.6,-4.2,1.),(142.2,.7,7.4),(192.6,-5.4,1.4)]
BAYN=[(-114,-107),(-105.6,-98.6),(-46.4,-38.6),(-17.2,-10.2),(-8.8,-1.8)];BAYS=[(-126,-119),(-117.5,-110.5),(-40.4,-33.4),(-31.6,-24.8),(-23.2,-16.4),(-14.8,-8),(-1.6,5.2),(78,85)]
# 지하철 출구: 이름, 아래쪽 통로 끝의 가운데 u, 벽 v, 폭, 길 쪽 앞면 v, 올라온 계단이 놓이는 쪽
EX=[('A2',123.,-12.6,3.2,-12.75,1),('A4',72.15,-12.6,3.3,-12.8,1),('B5',55.,15.4,4.,12.72,1),('B6',-36.,12.4,4.,13.2,1),('B7',-53.,12.4,4.,13.2,1)]
UL=-2.10
class Exit:
    """두 번 꺾이는 계단. s는 벽에서 건물 안쪽으로, w는 옆으로(u 방향). 아래쪽 계단은 w가 -W/2~W/2, 위쪽 계단은 그 옆"""
    T=.29;LB=1.3;LM=1.8;GAP=.3
    def __init__(s,k,uc,v0,W,vf,side,F):
        s.k,s.uc,s.v0,s.W,s.vf=k,uc,v0,W,vf;s.d=1 if v0>0 else -1;s.sf=(vf-v0)*s.d;s.w0,s.w1=-W/2,W/2;s.w2,s.w3=W/2+s.GAP,W/2+s.GAP+W;s.sb=max(0.,s.sf)+s.LB
        s.g=float(F(uc+(s.w2+s.w3)/2,vf));s.zl=s.g+.0;n=int(round((s.zl-UL)/.165));s.n1=n//2;s.n2=n-s.n1;s.r=(s.zl-UL)/n;s.sm=s.sb+s.n1*s.T;s.zm=UL+s.n1*s.r;s.st=s.sm-s.n2*s.T;s.se=s.sm+s.LM
    def P(s,q,w,z=0.):return np.array([s.uc+w,s.v0+s.d*q,z])
    def rect(s,q0,q1,w0,w1):return bx(s.uc+w0,s.uc+w1,s.v0+s.d*q0,s.v0+s.d*q1)
    def z(s,q,w):
        if w<s.w1+s.GAP/2 and q<s.sm:return UL+max(0.,q-s.sb)/s.T*s.r
        if q>=s.sm:return s.zm
        return min(s.zl,s.zm+(s.sm-q)/s.T*s.r)
    def zones(s):return [s.rect(max(0.,s.sf),s.sm,s.w0,s.w1),s.rect(s.sm,s.se,s.w0,s.w3),s.rect(s.sf,s.sm,s.w2,s.w3)]
