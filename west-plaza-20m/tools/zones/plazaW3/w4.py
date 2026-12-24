"""서쪽 지하광장 남쪽(plaza_W4)에서 북쪽 구역(W3)과 함께 보이는 것만 새로 짓는다: 초록 광고 기둥, 흰 기둥, 차도 옆 큰 광고 벽.
바닥, 천장, 계단, 소품은 옛 W4를 그대로 가져오고 빛은 모두 새로 굽는다. 쓰는 법: WORK=<임시 폴더> python3 w4.py <국교성 실내지도 폴더> <옛 plaza_W4가 있는 폴더>"""
import pickle
from pzkit import *
import shapefile
from pyproj import Transformer
from shapely.ops import unary_union
from shapely.prepared import prep
from scipy.sparse import csr_matrix;from scipy.sparse.csgraph import connected_components
SHP,OLD=sys.argv[1:3];T=Transformer.from_crs(4326,6677,always_xy=True);ox,oy=T.transform(139.7006,35.6896)
OJ,OM,OC=unit(OLD,'plaza_W4')
GC=[(-139.61,194.46),(-138.86,184.02),(-138.11,173.58),(-128.91,174.22)]                       # 초록 기둥 [확인: 실내지도]
WC=[(-125.9,170.56,.99),(-148.99,162.3,.75),(-137.36,163.13,.75),(-122.53,165.97,.75),(-130.62,163.61,.75)]
AC=[(-151.24,193.52,.88),(-150.48,183.22,.88),(-149.74,172.92,.88)]                            # 광고 벽의 기둥 셋 [확인: 실내지도]
HALF=[(-124.70,195.53),(-130.41,195.12)]                                                       # 경계에 걸친 둘은 W3 파일이 통째로 갖는다
OBS=[]
for q in shapefile.Reader(f'{SHP}/ShinjukuTerminal_B1_Space',encoding='utf-8').iterShapeRecords():
    if q.record.as_dict().get('category')!='B019' or not q.shape.points:continue
    p=np.array([T.transform(*p[:2]) for p in q.shape.points])-(ox,oy);r=list(q.shape.parts)+[len(p)];P=Polygon(p[r[0]:r[1]]).buffer(0)
    if P.intersects(box(-152.5,170,-148.5,195)) and P.area<40:OBS.append(P)
AW=unary_union([o.buffer(.01) for o in OBS]);AWP=prep(AW.buffer(.12));print('광고 벽 외곽',[round(v,2) for v in AW.bounds],round(AW.area,1))
near=lambda c,L,d:np.any([np.hypot(c[:,0]-p[0],c[:,1]-p[1])<d for p in L],0)
COLM={'green','panel','ad','gloss','steel','granite','dark','trim','pz_ad'};kept=0
for m,g in OM.items():
    t=g['v'][g['f']];c=t.mean(1);up=(c[:,2]>.001)&(c[:,2]<2.895)
    k=~(up&(near(c,GC+HALF,1.06)|near(c,[w[:2] for w in WC],1.12)) if m in COLM else np.zeros(len(c),bool))
    if m in('signlit',):k&=~(up&(c[:,2]>1.9)&(abs(c[:,0]+131)<1.2)&(c[:,1]>184))                    # 락커 위 옛 안내판(자리를 사진대로 옮긴다)
    if m in('walltile','stone'):k&=~(up&(t[...,2].max(1)<1.)&np.array([AWP.contains(Point(p)) for p in c[:,:2]]))   # 광고 벽 자리에 대신 있던 낮은 담
    F=g['f'][k]
    if not len(F):continue
    kept+=len(F);u,iv=np.unique(F,return_inverse=True);F=iv.reshape(-1,3);v,n,uv,lm=(g[q][u] for q in('v','n','uv','lm'));LM=np.full((len(v),2),-1.)
    if (lm[:,0]>=0).any():
        L=connected_components(csr_matrix((np.ones(2*len(F)),(np.r_[F[:,0],F[:,0]],np.r_[F[:,1],F[:,2]])),shape=(len(v),)*2),False)[1]
        for q in np.unique(L[lm[:,0]>=0]):
            w=np.flatnonzero(L==q);N=n[w[0]]
            if np.abs(n[w]-N).max()>.02:continue
            a=np.array([-N[1],N[0],0.]) if abs(N[2])<.9 else np.array([1.,0,0]);a/=np.linalg.norm(a);b=np.cross(N,a);P=np.c_[v[w]@a,v[w]@b];lo,hi=P.min(0),P.max(0);d=np.maximum(hi-lo,1e-3)
            if min(d)<.10 or max(d)>150:continue
            o=v[w[0]]+a*(lo[0]-P[0,0])+b*(lo[1]-P[0,1]);ch=B.plane_chart(o,a*d[0],b*d[1],RES if max(d)<60 else .10);LM[w]=B.cuv(ch,(P[:,0]-lo[0])/d[0],(P[:,1]-lo[1])/d[1])
    B.add(m,v,n,uv,LM,F)
c=OC.mean(1);zt=OC[...,2].max(1);B.col.append(OC[~((zt>.1)&(near(c,HALF,1.15)|((zt<1.05)&np.array([AWP.contains(Point(p)) for p in c[:,:2]]))))])
LAMPS+=[(l[0]-120,200-l[2],l[1],0 if abs(l[1]-2.89)<.03 else 2 if l[1]<2.5 else 3) for l in OJ['lamps']]
print('가져온 세모',kept)
def ring(x,y,r):
    t=np.linspace(0,2*np.pi,17);p=np.c_[x+(r+.02)*np.cos(t),y+(r+.02)*np.sin(t)]
    for a,c in zip(p,p[1:]):B.col.append(np.array([[[*a,0],[*c,0],[*c,2.9]],[[*a,0],[*c,2.9],[*a,2.9]]]))
for i,(x,y) in enumerate(GC):adcol(x,y,.90,np.radians(17+R.integers(-3,4)),i+3)
for x,y,r in WC:whitecol(x,y,r)
for x,y,r in AC:whitecol(x,y,r,.35);ring(x,y,r)
# ================= 차도 옆 광고 벽 [확인: 외곽, 계산: 판의 자리와 높이(비공개 참고 사진의 각도), 추정: 그림]
core=max(polys(AW.difference(unary_union([Point(x,y).buffer(r+.012) for x,y,r in AC]))),key=lambda p:p.area)
for p in polys(AW.difference(unary_union([Point(x,y).buffer(r+.012) for x,y,r in AC]))):
    if p.area<.8:continue
    q=np.array(p.simplify(.03).exterior.coords)[:-1]
    if Polygon(q).exterior.is_ccw:q=q[::-1]
    E=[]
    for a,b in zip(q[::1],np.roll(q,-1,0)):
        L=np.hypot(*(b-a))
        if L<.35 and min(np.hypot(*(np.array(c[:2])-(a+b)/2)) for c in AC)<1.05:continue                 # 기둥에 가린 짧은 변
        # 다각형을 시계 방향으로 돌면 바깥이 왼쪽: wall은 오른쪽을 보므로 뒤집어 넣는다
        wall('mwall' if 0 else 'pz_wall',b,a,0,H,uvm=3.6);base(b,a);E.append((L,b,a))
    for L,a,b in sorted(E,key=lambda e:-e[0])[:3]:
        if L<3:continue
        u=(b-a)/L;n=np.array([u[1],-u[0]]);F=Fr(B,(a+b)/2,n);east=n[0]>0
        if east:                                                                                 # 광장 쪽: 북쪽 칸은 빛나는 큰 광고 하나, 남쪽 칸은 옅은 보라 포스터 둘
            z0,z1=.36,2.40;h=z1-z0
            if (a+b)[1]/2>188:
                F.box('pz_gd',-L/2+.12,L/2-.12,-.10,0,z0-.12,z1+.12,'xXyzZ');s_=1 if u[1]>0 else -1;w=L-1.9;x0=-w/2-s_*.62;U=A['wide2'];ar=1900/900
                m_=2 if w/h>ar*1.6 else 1;pw=w/m_
                for i in range(m_):
                    q_=min(1,(pw/h)/ar);v_=min(1,ar/(pw/h));cu,cv=(U[0]+U[2])/2,(U[1]+U[3])/2;uw,uh=(U[2]-U[0])*q_,(U[3]-U[1])*v_;K_='wide2' if i==(0 if s_>0 else m_-1) else 'wide';V_=A[K_];uw2,uh2=(V_[2]-V_[0])*min(1,(pw/h)/2.5),(V_[3]-V_[1]);cu2,cv2=V_[2]-uw2/2,(V_[1]+V_[3])/2
                    uv=(cu-uw/2,cv-uh/2,cu+uw/2,cv+uh/2) if K_=='wide2' else (cu2-uw2/2,cv2-uh2/2,cu2+uw2/2,cv2+uh2/2);F.quad('pz_adw',(x0+i*pw+.02,-.102,z0),(pw-.04,0,0),(0,0,h),uv=uv,sub=(10,5))
            else:
                w=(L-1.4)/2
                for i in range(2):
                    x0=-L/2+.45+i*(w+.5);hh=min(h,w*.9);F.box('pz_frame',x0-.05,x0+w+.05,-.06,0,z0-.05,z0+hh+.05,'xXyzZ');F.quad('pz_adw',(x0,-.062,z0),(w,0,0),(0,0,hh),uv=A[f'lav{i}'],sub=(6,5))
        else:
            k=int(L//2.4)
            for i in range(k):poster(F,-L/2+(i+.5)*L/k,1.10,.95,1.123,ADK[(i*2+1)%6],True,'pz_ad')
a_=np.arctan2(203.4-193.52,-137.85+151.24)                                                     # 북쪽 흰 기둥의 안내문들 [계산: 자리]
oncol(-151.24,193.52,.88,a_+.10,'pz_at','exit11',.62,1.62,.62*240/1040*1.0);oncol(-151.24,193.52,.88,a_+.10,'pz_at','note0',.40,.98,.56);oncol(-151.24,193.52,.88,a_-.48,'pz_at','note1',.36,1.05,.50);oncol(-151.24,193.52,.88,a_+.72,'pz_at','smoke',.30,1.5,.30)
# ================= 매단 안내판 둘 [계산: 비공개 참고 사진의 각도, 추정: 글귀]
hang((-141.3,194.8),(-148.6,194.7),'signB','signBb',2.265,2.845)
hang((-128.0,195.55),(-132.0,192.45),'signA','signB',2.265,2.845)
FL=unary_union([Polygon(t[:,:2]).buffer(.002) for m in('floor','asphalt','cobble') if m in B.v for v_,f_ in((np.concatenate(B.v[m]),np.concatenate(B.f[m])),) for t in v_[f_] if abs(t[:,2]).max()<.05 and Polygon(t[:,:2]).area>1e-4]);WP=prep(FL);print('벽',dress(lambda x,y:WP.contains(Point(x,y)) and 165<y<195.5 and x>-149,9))
M=B.done()
if 'pz_adw' in M:
    g=M.pop('pz_adw');h=M['pz_ad'];k=len(h['v']);M['pz_ad']={q:np.concatenate([h[q],g[q]+(k if q=='f' else 0)]) for q in h}
nt={m:len(g['f']) for m,g in M.items()};print('삼각형',sum(nt.values()),'재질',len(M),'라이트맵 높이',B.sys[0],'등',len(LAMPS))
pickle.dump(dict(mesh=M,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=AC,solids=[np.array(p.exterior.coords) for p in polys(AW)]),open(os.environ.get('WORK','/tmp/w4')+'/scene.pkl','wb'))
