"""신남쪽 개찰구 앞 홀, 바깥 광장, 서쪽 길, 서던테라스, 선로 위 다리, 동쪽 데크. 근거와 확인·계산·추정 구분은 NOTES.md. 축은 고슈카이도 구역과 같다(u 동쪽, v 북쪽)"""
import pickle,json,os,sys,importlib.util as _iu
TD=os.path.dirname(os.path.abspath(__file__));SD=os.path.join(TD,'../south');sys.path.insert(0,SD)
from lib import *
_g=globals()
exec(compile(open(os.path.join(SD,'common.py')).read(),'common.py','exec'),_g)
for f in('base.py','hallt.py','plaza.py','walk.py','east.py','back.py'):n0=sum(len(x) for v in B.f.values() for x in v);exec(compile(open(os.path.join(TD,f)).read(),f,'exec'),_g);print(f,'삼각형',sum(len(x) for v in B.f.values() for x in v)-n0)
DZ=12.15
# 계단 끝과 평평한 바닥 사이의 좁은 이음매(충돌만)
def colq(u0,u1,v0,v1,z):R_=M([(u0,v0,z),(u0,v1,z),(u1,v1,z),(u1,v0,z)]);B.col.append(np.array([R_[[0,1,2]],R_[[0,2,3]]]))
colq(-.3,17.3,-185.62,-185.3,1.15);colq(71.6,72.2,-270.4,-269.6,float(zz_(71.5,-270.)));colq(-57.45,-57.1,-316.,-315.,float(zz_(-57.6,-315.5)))
with frame(tuple(A0),np.degrees(np.arctan2(_p[1],_p[0]))):colq(2.2,2.9,6.6,10.6,1.15)
with frame((-62.1,-272.),4.16):colq(1.58,2.2,-22.07,-.02,2.4)
solid((-66.9,-149.85),(-65.,-150.),.8,4.)
# 걸을 수 없는 자리의 둘레는 모두 막는다(긴 의자나 난간의 짧은 끝으로 파고들지 않게)
UK_=unary_union([g for n,g,*_ in REG+STR])
for g_ in list(SOL):
    c_=np.array(orient(Polygon(g_.exterior)).exterior.coords)
    for a,b in zip(c_,c_[1:]):
        if np.hypot(*(b-a))<.3:continue
        m_=(a+b)/2;x_,y_=b-a;n_=np.array([y_,-x_])/np.hypot(x_,y_)*.12;k_=[Ci(*(a+n_)),Ci(*(b+n_)),Ci(*(m_+n_))]
        if not UK_.contains(Point(*k_[2])):continue
        h_=[float(zz_(*q)) for q in k_];solid(Ci(*a),Ci(*b),min(h_)-.1,max(h_)+1.2)
for n,g,*_ in REG+STR:out(g)
U=unary_union(OUT).buffer(.012,join_style=2).buffer(-.01,join_style=2);print('떨어진 조각',[(round(p.area,2),[round(x) for x in p.centroid.coords[0]]) for p in sorted(polys(U),key=lambda p:-p.area)][:8])
o=orient(max(polys(U),key=lambda p:p.area));Oo=np.array(o.exterior.coords);S=[np.array(p.exterior.coords) for p in SOL]+[np.array(r.coords) for r in o.interiors]
# 벽 밀기 검사가 쓰는 바닥 높이(16m 조각마다 가장 높은 값)와, 격자 검사가 쓰는 자리(광선으로 바닥을 찾는다)
RSD[:]=[]
for n,g,f in REG:
    a,b,c,d=g.bounds;k=1 if n in('TD','RT','ED','SP') else 0
    for i in range(1 if k else int((c-a)/16)+1):
        for j in range(1 if k else int((d-b)/16)+1):
            for q in polys(g if k else g.intersection(box(a+i*16,b+j*16,a+i*16+16,b+j*16+16))):
                e=np.array(q.exterior.coords);rsd(float(np.max(f(e[:,0],e[:,1])))+.01,False,Polygon(q.exterior))
NF=len(RSD)
for n,g,f in REG:e=np.concatenate([np.array(p.exterior.coords) for p in polys(g)]);z=f(e[:,0],e[:,1]);[rsd(float((z.min()+z.max())/2),True,Polygon(p.exterior).buffer(.04,join_style=2)) for p in polys(g) if n!='BR']
for k in range(-60,80,12):
    for q in polys(dict((n,g) for n,g,*_ in REG)['BR'].intersection(box(k,-400,k+12,-200))):e=np.array(q.exterior.coords);rsd(float(np.max(zB(e[:,0],e[:,1]))),True,q.buffer(.04,join_style=2))
for n,g,z in STR:rsd(z,True,g.buffer(.15,join_style=2))
RSD.sort(key=lambda r:(r[1],0));SLP=unary_union([p for n,g,z in STR for p in W2(g)]).buffer(1.6)
def cutw(p):
    r=[];p=p[:-1] if np.allclose(p[0],p[-1]) else p
    for a,b in zip(p,np.roll(p,-1,0)):
        L=np.hypot(*(b-a));k=int(L/.45)+1 if L>=.5 and SLP.intersects(LineString([a,b])) else 1;r+=[a+(b-a)*i/k for i in range(k)]
    return np.array(r+[r[0]])
S=[cutw(p) for p in S];ME=B.done();LAMPS[:]=[(float(l[0]),float(l[1]),float(l[2]),*l[3:]) for l in LAMPS]
nt=sum(len(g['f']) for g in ME.values());print('삼각형',nt,'조명',len(LAMPS),'라이트맵',[round(k/4096,2) for k in B.sys],'텍셀',sum(c[2]*c[3] for c in B.charts),'정점',sum((g['lm'][:,0]<0).sum() for g in ME.values()),'넓이',round(o.area),'덩어리',len(S),'높이 조각',NF)
print('많은 재질',sorted(((len(g['f']),k) for k,g in ME.items()),reverse=True)[:12])
ZJ=json.load(open(TD+'/zone.json'))
def P(*k):
    r=[]
    for a in k:x,y=C(a[0],a[1]);r.append([float(x),float(y),float(a[2]) if len(a)>2 else zz_(a[0],a[1])])
    return r
exec(open(TD+'/route.py').read())
def fine(r):
    o=[r[0]]
    for a,b in zip(r,r[1:]):
        L=np.hypot(a[0]-b[0],a[1]-b[1]);m=max(1,int(np.ceil(L/9.)))
        for k in range(1,m+1):
            q=[a[i]+(b[i]-a[i])*k/m for i in range(3)]
            if 0<k<m:z=zz_(*Ci(q[0],q[1]));q[2]=z if abs(z-q[2])<1.2 else q[2]
            o.append(q)
    return o
ZJ['route']=fine(R0);ZJ['seeds']=[];e=C(-10.,-150.);ZJ['env']=[float(e[0]),float(e[1]),1.8]
SKY=os.environ.get('SKY','0')=='1'
pickle.dump(dict(mesh=ME,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=CYL,raised=[(0.,False,Oo)]+RSD,solids=S,outline=Oo,zones=[],zone=ZJ,DZ=DZ,DROP=['zu_tmp','zu_tmpf']+([] if SKY else ['zt_sky']),tri=(nt,0)),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'))
