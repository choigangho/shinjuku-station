# 가부키초 입구 거리 구역의 평면. 세계 좌표(x 동, y 북, m)
# 근거: 길 가운데 선은 OSM, 길의 폭과 차도 가장자리는 점군과 사진 각도로 계산, 건물 윤곽은 PLATEAU
import numpy as np,json,os
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
PD=os.path.dirname(os.path.abspath(__file__));GB=(0.,322.,164.,536.);XG=np.arange(-60.17,184,4.);YG=np.arange(291.83,552,4.)      # 칸 줄은 동쪽 광장 구역과 같고 검사 격자와 겹치지 않음
class Ground:
    def __init__(s,path,X,Y):
        q=np.load(path);h=q['h'];xs=float(q['x0'])+np.arange(h.shape[0]);ys=float(q['y0'])+np.arange(h.shape[1]);s.X,s.Y=X,Y
        a=np.clip(X-xs[0],0,len(xs)-1.001);b=np.clip(Y-ys[0],0,len(ys)-1.001);s.g=s.bi(h,a[:,None],b[None]).copy()
        for i,x in enumerate(X):
            for j,y in enumerate(Y):
                u=np.abs(q['ex']-x).argmin();v=np.abs(q['ey']-y).argmin()
                if abs(q['ex'][u]-x)<.01 and abs(q['ey'][v]-y)<.01:s.g[i,j]=q['eg'][u,v]
    @staticmethod
    def bi(h,a,b):
        i,j=np.floor(a).astype(int),np.floor(b).astype(int);u,v=a-i,b-j;return h[i,j]*(1-u)*(1-v)+h[i+1,j]*u*(1-v)+h[i,j+1]*(1-u)*v+h[i+1,j+1]*u*v
    def __call__(s,x,y):
        a=np.clip((np.asarray(x,float)-s.X[0])/4,0,len(s.X)-1.0001);b=np.clip((np.asarray(y,float)-s.Y[0])/4,0,len(s.Y)-1.0001);return s.bi(s.g,a,b)
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1e-6]
# 야스쿠니도리: u는 길을 따라 동쪽, v는 가로질러 북쪽
YD=np.array([.966,-.2585]);YD=YD/np.hypot(*YD);YN=np.array([-YD[1],YD[0]]);Y=lambda u,v:tuple(YD*u+YN*v);V0,V1,M0,M1,V2,V3=423.,431.8,444.4,447.2,460.8,468.   # 남쪽 건물선, 차도 끝, 가운데 띠, 차도 끝, 북쪽 건물선
yb=lambda u0,u1,v0,v1:Polygon([Y(u0,v0),Y(u1,v0),Y(u1,v1),Y(u0,v1)])
uv=lambda x,y:(float(np.dot((x,y),YD)),float(np.dot((x,y),YN)))
BG=json.load(open(PD+'/bldg.json'));FOOT={}
for b in BG:FOOT[b['id']]=unary_union([Polygon(np.array(R[0])[:,:2]).buffer(.01) for t,R in b['P'] if t=='R']).buffer(.05).buffer(-.05)
WB=Polygon([(41.2,384.8),(33.0,364.3),(8.6,374.4),(12.4,393.)])                              # 2024년 사진에만 있는 새 건물(자리는 점군의 빈터)
KEEP=[Polygon([(41.,327.3),(48.2,348.8),(51.2,348.),(63.1,370.8),(82.6,365.6),(78.6,357.),(85.6,354.),(80.,344.6),(73.3,347.3),(61.4,322.)]),Polygon([(75.3,318.5),(85.7,341.6),(82.,343.2),(86.2,352.),(89.,350.4),(92.6,357.4),(95.,357.),(95.6,359.2),(110.8,355.2),(113.2,349.6),(97.6,318.)])]   # 동쪽 광장 구역에 남는 건물 둘
ALLB=unary_union([*FOOT.values(),WB,*KEEP])
L_=lambda P,w:LineString(P).buffer(w,cap_style=2,join_style=1)
MOA=L_([(21.,318.),(47.,381.),(68.,430.)],10.5).intersection(box(14.3,322.02,90,Y(0,0)[1]+500));CEN=L_([(44.,381.),(75.,373.2),(104.5,365.6)],7.5);WAL=L_([(48.,383.),(36.,389.2),(3.,398.)],5.5);SID=L_([(74.6,371.),(96.,421.)],4.2)
SSW=yb(-107+3,12,420.,V1);NSW=yb(-116.5+3,2,V2,470.)
ICH=L_([Y(-83.5,459.),(45.6,489.5),(52.4,515.),(56.2,528.)],6.2);CRD=L_([(83.6,455.),(93.4,490.4),(102.6,524.)],10.8);LNK=L_([(44.,493.),(90.,481.4)],3.4)
