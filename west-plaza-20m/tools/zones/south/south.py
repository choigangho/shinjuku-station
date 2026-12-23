"""고슈카이도와 신남쪽 개찰구. 근거와 확인·계산·추정 구분은 NOTES.md. 좌표는 JR 남쪽 출구와 같은 건물 축(u 동쪽, v 북쪽)"""
import pickle,json,os,sys
from lib import *
_g=globals()
for f in('common.py','road.py','hall.py'):exec(compile(open(os.path.join(D_,f)).read(),f,'exec'),_g)
DZ=12.15
flat('zu_far',box(-64.,-20.3,59.,43.),Z(7.2),True,.5,8.)                                                           # JR 남쪽 출구의 지붕. 위에서 내려다볼 때만 보인다(추정)
if MERGE:flat('zu_asph',box(55.4,-20.2,75.5,-19.99),-.55,True,.16,3.,True)                      # 동남쪽 출구 데크 끝(v -20)과 이 구역의 보도(v -20.2) 사이
out(CON);out(SX);out(EX);out(S26);out(WALKN.buffer(-.001));out(WALKS);out(CROSS)
WS=box(UW+.32,-78.38,-57.5,-70.);out(WS.difference(S26))
for a,b in(G1,G2,G3):out(LineString([a,b]).buffer(.05))
OUTD=unary_union([WALKN,WALKS,CROSS,WS.difference(S26)]).buffer(.03,join_style=2);[rsd(-.55,True,g) for g in polys(OUTD)]
if MERGE:
    for g in(box(-49.7,vN-.1,-.1,vN+.1),box(55.5,vN-.1,75.2,vN+.1)):out(g);rsd(-.55,True,g.buffer(.02,join_style=2))
SOL_=[p for p in SOL]
U=unary_union(OUT).buffer(.01,join_style=2).buffer(-.008,join_style=2);print('떨어진 조각',[round(p.area,2) for p in sorted(polys(U),key=lambda p:-p.area)][:8])
o=orient(max(polys(U),key=lambda p:p.area));Oo=np.array(o.exterior.coords);S=[np.array(p.exterior.coords) for p in SOL]+[np.array(r.coords) for r in o.interiors]
# 검사 프로그램의 벽 밀기는 경사 바닥과 겹친 층의 높이를 모르므로, 계단·에스컬레이터 자리 둘레의 변만 0.45m로 잘게 나눠 그 검사에서 뺀다(벽 자체는 그대로)
SLP=unary_union([Polygon(p) for z,sl,p in RSD if p[:,0].size and(z<-1 or (sl and z>-.5))]).buffer(.8)
def cutw(p):
    o=[];p=p[:-1] if np.allclose(p[0],p[-1]) else p
    for a,b in zip(p,np.roll(p,-1,0)):
        L=np.hypot(*(b-a));m=Ci(*((a+b)/2));k=int(L/.45)+1 if L>=.5 and (SLP.intersects(Point(*((a+b)/2))) or os.environ.get('BUS')=='1' and abs(m[0]+50.)<.2 and -78.6<m[1]<-75.) else 1;o+=[a+(b-a)*i/k for i in range(k)]
    return np.array(o+[o[0]])
if os.environ.get('BUS')=='1':                                                            # 위층 버스터미널로 오르는 에스컬레이터 입구의 변도 잘게 나눈다
    q=[]
    for a,b in zip(Oo,Oo[1:]):m=Ci(*((a+b)/2));k=int(np.hypot(*(b-a))/.4)+1 if abs(m[0]+50.)<.1 and -78.5<m[1]<-75. else 1;q+=[a+(b-a)*i/k for i in range(k)]
    Oo=np.array(q+[q[0]])
S=[cutw(p) for p in S];ME=B.done();LAMPS[:]=[(float(l[0]),float(l[1]),float(l[2]),*l[3:]) for l in LAMPS]
nt=sum(len(g['f']) for g in ME.values());print('삼각형',nt,'조명',len(LAMPS),'라이트맵',[round(k/4096,2) for k in B.sys],'텍셀',sum(c[2]*c[3] for c in B.charts),'넓이',round(o.area))
print('많은 재질',sorted(((len(g['f']),k) for k,g in ME.items()),reverse=True)[:12])
ZJ=json.load(open(D_+'/zone.json'))
P=lambda *k:[[*map(float,C(a,b)),z_(a,b)] for a,b in k]
OD=OUTD.buffer(-.02)
def z_(a,b):return float(gz(a,b)) if OD.contains(Point(a,b)) and not CROSS.contains(Point(a,b)) else (float(gd(a,b)) if CROSS.contains(Point(a,b)) else 0.)
go=lambda *k:P(*k)
def there(nm):r=[];[r.extend([[float(a[0]),float(a[1]),0.],[float(b[0]),float(b[1]),ZB],[float(a[0]),float(a[1]),0.]]) for n,(a,b) in LANES if n==nm];return r
def gt(i):q,m=LG[i];return P(tuple(q+m*1.9),tuple(q-m*1.9))
io=lambda *k:sum((gt(i)+gt(i)[:1] for i in k),[])
json.dump(dict(gates=[[*map(float,q),*map(float,m)] for q,m in LG]),open(os.environ.get('WORK','/tmp/w')+'/lay.json','w'))
exec(open(D_+'/route.py').read())
def fine(r):
    o=[r[0]]
    for a,b in zip(r,r[1:]):
        L=np.hypot(a[0]-b[0],a[1]-b[1]);fl=abs(a[2]-b[2])<1.5;m=max(1,int(np.ceil(L/9.))) if fl else 1
        for k in range(1,m+1):
            q=[a[i]+(b[i]-a[i])*k/m for i in range(3)]
            if fl:q[2]=z_(*Ci(q[0],q[1]))
            o.append(q)
    return o
ZJ['seeds']=[[float(x) for x in C(*(q+m*k))[:2]] for q,m in LG for k in(-1.4,0.,1.4)]+[[float(b[i]+(a[i]-b[i])*k/13.) for i in(0,1)] for n,(a,b) in LANES for k in((0.,.7) if n=='p78' else (0.,))]+[[56.2,-75.6]]  # 칸이 0.4m라 개찰기 통로와 에스컬레이터 끝에서 끊긴다. 지나갈 수 있는지는 걷기에서 확인
_shut=[(136.44,288.28),(138.30,287.89),(139.23,287.69),(147.58,333.50),(196.27,302.24),(195.68,299.46)];ZJ['seeds']=[q for q in ZJ['seeds'] if min(np.hypot(q[0]+120-a,200-q[1]-b) for a,b in _shut)>.1]      # 격자 칸이 개찰기에 걸리는 여섯 자리는 뺀다
ZJ['route']=fine(R0);e=C(-7.,-95.);ZJ['env']=[float(e[0]),float(e[1]),1.6]
pickle.dump(dict(mesh=ME,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=CYL,raised=[(0.,False,Oo)]+RSD,solids=S,outline=Oo,zones=[],zone=ZJ,DZ=DZ,DROP=['zu_tmp','zu_tmpf']+(['zu_sky'] if os.environ.get('SKY','1')=='0' else []) if MERGE else [],tri=(nt,0)),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'))
