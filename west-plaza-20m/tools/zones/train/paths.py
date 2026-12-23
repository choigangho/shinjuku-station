"""노선마다 선로 가운데 선을 구해 paths.json에 적는다. 선형은 이미 만든 승강장 구역의 코드에서 가져온다(새로 잰 값 없음).
점은 s가 늘어나는 순서. 왼쪽은 그 방향을 보고 선 왼쪽이다."""
import os,json,sys,numpy as np
D=os.path.dirname(os.path.abspath(__file__));Z=os.path.join(D,'..');OUT={}
def put(k,P,rail,floor,**x):OUT[k]=dict(rail_z=round(rail,3),platform_z=round(floor,3),**x,pts=np.round(np.asarray(P,float),3).tolist())
# 게이오선 2번선: 내리는 승강장과 2번선 승강장 사이(kplat.py의 휘는 좌표)
src=open(Z+'/../kplat.py').read();a,b=src.index('CURVE={'),src.index('THI=-57.');ns=dict(np=np);exec(src[a:b].rstrip().rstrip(';'),ns)
CS,X,K=ns['_CS'],ns['_X'],ns['_K']
def wu(u,t):
    if t>-40:return u
    q=max(t,-160.);y=np.array([float(CS[k](q))+(t-q)*float(CS[k](-160.,1)) for k in('S3','SW','SE','S2','S1')])-X;return u+float(np.interp(u,X,y))*min(1.,(-40-t)/6)
KE,KN,KO=np.array([.995,.0994]),np.array([-.0994,.995]),np.array([-136.04,100.3])
T=np.r_[np.arange(-177.,-47.,4.),np.arange(-46,-38,1.),np.arange(-38,42.1,4.)];P=np.array([KO+KE*wu(5.3,t)+KN*t for t in T])
S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
put('keio2',P,-3.88-.90,-3.88,door_u=[round(float(np.interp(-161.1+4.95*i+3.70,T,S)),3) for i in range(40)])   # 승강장 문 가운데(kplat.py의 doors)
# 오다큐선 지상 4·5번 승강장이 쓰는 선로(zd_line.py)
sys.path.insert(0,Z+'/odakyu');import zd_line as O
t=np.arange(-98.,110.,2.);g=O.gedges(t)
for i,(a,b) in enumerate(((0,1),(2,3),(4,5))):
    P=O.GF.p((g[a]+g[b])/2,t);S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];put('odakyu%d'%(i+1),P,O.F1-1.1+.293,O.F1,door_u=[round(float(np.interp(104.1-5*j,t,S)),3) for j in range(39,-1,-1)])   # 승강장 문 사이의 틈(5m마다)
# 마루노우치선(zm_util.py): 서쪽에서 동쪽으로
s2=open(Z+'/z_marunouchi/zm_util.py').read();ns=dict(np=np);exec(s2[s2.index('ZP=-5.40'):s2.index('def Winv')],ns);u=np.arange(-45,128,2.)
for k,v in(('maru_n',8.15),('maru_s',-8.15)):
    P=np.array([ns['W3'](a,v,0)[:2] for a in u]);S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];put(k,P,-6.30,-5.40,door_u=[round(float(np.interp(3.4+6*i,u,S)),3) for i in range(-4,14)])
# 오에도선(oedo/common.py): 남쪽에서 북쪽으로. 선로는 곧다
C0,NA,EA=np.array([-139.8,-130.0]),np.array([-.2706,.9627]),np.array([.9627,.2706]);u=np.arange(-112,40.,4.)
for k,c in(('oedo_e',7.2),('oedo_w',-7.2)):put(k,[C0+EA*c+NA*q for q in u],-31.3-.82,-31.3,door_u=[round(4.55+5.5*i+112,3) for i in range(-19,5)])
# 신선·신주쿠선(shinsen/lib.py): 동쪽에서 서쪽으로
s3=open(Z+'/shinsen/lib.py').read();ns=dict(np=np);exec(s3[s3.index('O=np.array([-85.1'):s3.index('def Ci(')],ns);u=np.arange(-20.,232.,3.)
for k,n in(('shinjuku_n',5.83+1.65),('shinjuku_s',-5.83-1.65)):
    P=ns['C'](u,n);S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];put(k,P,-21.2-.90,-21.2,start=round(float(np.interp(5.,u,S)),3))
json.dump(OUT,open(D+'/paths.json','w'))
if __name__=='__main__':
    for k,v in OUT.items():p=np.array(v['pts']);print(k,len(p),'길이',np.hypot(*np.diff(p,axis=0).T).sum().round(1),p[0],p[-1],v['rail_z'],v.get('door_u',v.get('start','')))
