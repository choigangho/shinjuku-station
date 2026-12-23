"""신남쪽 개찰구 위의 고속버스터미널. FLOOR=3이면 도착·택시층과 남쪽 데크(z_busterm3), 4면 출발층(z_busterm4). 근거와 확인·계산·추정 구분은 NOTES.md. 축은 고슈카이도 구역과 같다(u 동쪽, v 북쪽)"""
import pickle,json,os,sys,importlib.util as _iu
HD=os.path.dirname(os.path.abspath(__file__));SD=os.path.join(HD,'../south');sys.path.insert(0,SD)
from lib import *
_g=globals();FL=int(os.environ.get('FLOOR','4'));Z0={4:12.93,3:6.70}[FL];DZ=12.15+Z0
run=lambda d,f:exec(compile(open(os.path.join(d,f)).read(),f,'exec'),_g)
TD=os.path.join(HD,'../terrace');run(SD,'common.py');run(TD,'base.py');TD=HD;run(HD,'kitb.py');RG=[];zz_=lambda u,v:0.;NR=[]
def P(*k):return [[*map(float,C(a[0],a[1])),float(a[2]) if len(a)>2 else 0.] for a in k]
run(HD,'f%d.py'%FL)
SKY=os.environ.get('SKY','0')=='1'
def dome():
    nU,nV_=72,20;th=np.linspace(0,2*np.pi,nU+1);el=np.radians(np.r_[-6,np.linspace(0,90,nV_)]);c0=np.array([-60.,-20.,-Z0]);R_=640.;D3=lambda e,t:np.array([np.cos(e)*np.cos(t),np.cos(e)*np.sin(t),np.sin(e)])
    V=np.array([c0+R_*D3(e,t) for e in el for t in th]);N_=np.array([-D3(e,t) for e in el for t in th]);uv=np.array([[t/(2*np.pi)*2,.999-.998*max(0,e)/(np.pi/2)] for e in el for t in th]);B.addfix('zt_sky',V,N_,uv,[t for j in range(len(el)-1) for i in range(nU) for k in(j*(nU+1)+i,) for t in((k,k+1,k+nU+2),(k,k+nU+2,k+nU+1))])
dome();q4('zu_tmp' if FL==3 else 'zu_tmp',[(-400,-500,-Z0-8),(400,-500,-Z0-8),(400,400,-Z0-8),(-400,400,-Z0-8)],(0,0,1),None,None,20.)
# 걸을 수 없는 자리의 둘레는 모두 막는다
UW_=WALKA.buffer(.02)
for g_ in list(SOL):
    c_=np.array(orient(Polygon(g_.exterior)).exterior.coords)
    for a,b in zip(c_,c_[1:]):
        if np.hypot(*(b-a))<.3:continue
        m_=(a+b)/2;x_,y_=b-a;n_=np.array([y_,-x_])/np.hypot(x_,y_)*.12
        if UW_.contains(Point(*Ci(*(m_+n_)))) and not any(p.buffer(.2).contains(Point(*Ci(*(m_+n_)))) for p in NR):solid(Ci(*a),Ci(*b),0,1.6)
out(WALKA)
U=unary_union(OUT).buffer(.012,join_style=2).buffer(-.01,join_style=2);print('떨어진 조각',[(round(p.area,2),[round(x) for x in Ci(*p.centroid.coords[0])]) for p in sorted(polys(U),key=lambda p:-p.area)][:8])
o=orient(max(polys(U),key=lambda p:p.area));Oo=np.array(o.exterior.coords);S_=[np.array(p.exterior.coords) for p in SOL]+[np.array(r.coords) for r in o.interiors]
SLP=unary_union([p for g in NR for p in W2(g)]).buffer(1.2) if NR else None
def cutw(p):
    r=[];p=p[:-1] if np.allclose(p[0],p[-1]) else p
    for a,b in zip(p,np.roll(p,-1,0)):
        L=np.hypot(*(b-a));k=int(L/.45)+1 if SLP is not None and L>=.45 and SLP.intersects(LineString([a,b])) else 1;r+=[a+(b-a)*i/k for i in range(k)]
    return np.array(r+[r[0]])
Oo=cutw(Oo);S_=[cutw(p) for p in S_];ME=B.done();LAMPS[:]=[(float(l[0]),float(l[1]),float(l[2]),*l[3:]) for l in LAMPS]
nt=sum(len(g['f']) for g in ME.values());print('삼각형',nt,'조명',len(LAMPS),'라이트맵',[round(k/4096,2) for k in B.sys],'넓이',round(o.area),'덩어리',len(S_))
print('많은 재질',sorted(((len(g['f']),k) for k,g in ME.items()),reverse=True)[:12])
ZJ=json.load(open(HD+'/zone%d.json'%FL))
def fine(r):
    o=[r[0]]
    for a,b in zip(r,r[1:]):
        L=np.hypot(a[0]-b[0],a[1]-b[1]);m=max(1,int(np.ceil(L/9.))) if abs(a[2]-b[2])<.01 else 1;o+=[[a[i]+(b[i]-a[i])*k/m for i in range(3)] for k in range(1,m+1)]
    return o
ZJ['route']=fine(R0);ZJ['seeds']=[];e=C(*ENV);ZJ['env']=[float(e[0]),float(e[1]),1.7]
pickle.dump(dict(mesh=ME,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=CYL,raised=[(0.,False,Oo)]+RSD,solids=S_,outline=Oo,zones=[],zone=ZJ,DZ=DZ,DROP=['zu_tmp','zu_tmpf']+([] if SKY else ['zt_sky']),tri=(nt,0)),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'))
