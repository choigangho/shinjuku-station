"""서쪽 지하광장 남쪽(plaza_W4) 새 판. 천장, 바닥, 차도, 택시 쪽 소품은 앞 판의 모양을 가져오고, 광고 기둥, 흰 기둥, 광고 벽 둘, 계단과 그 둘레, 안내판을 새로 짓는다.
쓰는 법: WORK=<임시 폴더> python3 w4n.py <국교성 실내지도 폴더> <23차의 plaza_W4가 있는 폴더(건물선에서 자른 것)>
[확인] 평면은 실내지도, [계산] 비공개 참고 사진의 각도로 잰 자리와 높이, [추정] 그림과 글귀, 사진에 안 보이는 면"""
import pickle,sys,os
HERE4=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE4+'/../plazaW3')
from pzkit import *
import shapefile
from pyproj import Transformer
from shapely.ops import unary_union
from shapely.prepared import prep
from scipy.sparse import csr_matrix;from scipy.sparse.csgraph import connected_components
A4=json.load(open(HERE4+'/atlas4.json'));SHP,OLD=sys.argv[1:3];T=Transformer.from_crs(4326,6677,always_xy=True);ox,oy=T.transform(139.7006,35.6896)
OJ,OM,OC=unit(OLD,'plaza_W4');BL=lambda y:-148.404+.1816*y
GC=[(-139.61,194.46),(-138.86,184.02),(-138.11,173.58),(-128.91,174.22)]                       # 초록 기둥 [확인: 실내지도]
WC=[(-125.9,170.56,.99),(-148.99,162.3,.75),(-137.36,163.13,.75),(-122.53,165.97,.75),(-130.62,163.61,.75)]
NEWC=[(-117.1,195.6,.75)]                                                                       # 실내지도에 없는 흰 기둥 [계산: 사진 세 장의 방향선이 만나는 자리와 보이는 너비]
AC=[(-151.24,193.52,.88),(-150.48,183.22,.88),(-149.74,172.92,.88)];HALF=[(-124.70,195.53),(-130.41,195.12)]
OBS,EWS=[],[]
for q in shapefile.Reader(f'{SHP}/ShinjukuTerminal_B1_Space',encoding='utf-8').iterShapeRecords():
    if q.record.as_dict().get('category')!='B019' or not q.shape.points:continue
    p=np.array([T.transform(*p[:2]) for p in q.shape.points])-(ox,oy);r=list(q.shape.parts)+[len(p)];P=Polygon(p[r[0]:r[1]]).buffer(0)
    if P.intersects(box(-152.5,170,-148.5,195)) and P.area<40:OBS.append(P)
    if P.intersects(box(-121,175,-120,178)) and P.area<30:EWS.append(P)
AW=unary_union([o.buffer(.01) for o in OBS]);EW=unary_union(EWS);print('동쪽 벽',[round(v,2) for v in EW.bounds],round(EW.area,1))
EC=[(-119.24,183.76,.65),(-121.80,169.96,.65)]                                                 # 동쪽 벽의 둥근 두 끝 [확인: 실내지도]
BK=np.array([(-125.67,186.08),(-130.26,185.75),(-130.03,182.62),(-128.11,176.23),(-124.06,175.43),(-122.15,185.10),(-122.74,185.21)])      # 계단을 감싼 덩어리의 바깥 줄
near=lambda c,L,d:np.any([np.hypot(c[:,0]-p[0],c[:,1]-p[1])<d for p in L],0)
STH=Polygon([(-126.45,182.5),(-123.25,181.85),(-124.6,175.0),(-127.8,175.6)]).buffer(.05)     # 계단이 천장 위로 올라가는 자리
def onseg(q,a,b,e=.03):u=(b-a)/np.hypot(*(b-a));w=q-a;return (np.abs(w[...,0]*u[1]-w[...,1]*u[0])<e).all(-1)
NEWM={'gloss','green','panel','granite','wood','pz_ad','pz_adw','pz_at','pz_atlit','pz_hdg','pz_wall','pz_frame','pz_gd','pz_tile'};kept=0
OUT_=[(BK[i],BK[i+1]) for i in range(len(BK)-1)]
for m,g in OM.items():
    t=g['v'][g['f']];c=t.mean(1);z=c[:,2];sz=(t.max(1)-t.min(1)).max(1);k=np.ones(len(c),bool);md=(z>.0005)&(z<2.897)
    if m in NEWM:k&=~md
    if m in('steel','dark'):k&=~(md&(sz<1.6)&(c[:,0]<-121.5))
    if m.startswith('prop_'):k&=~((c[:,0]>-119.95)&(c[:,0]<-116.9)&(c[:,1]>178.3)&(c[:,1]<184.7)&(z<2.2))                       # 가운데 떠 있던 로커 줄
    if m in('mbase','pz_at','pz_frame','walltile') or m in('white','prop_white','prop_black'):                                   # 옛 벽에 박혀 있던 거푸집 구멍과 포스터
        for a,b in OUT_[:-1]:L=np.hypot(*(b-a));u_=(b-a)/L;w=c[:,:2]-a;s=w@u_;k&=~((np.abs(w[:,0]*u_[1]-w[:,1]*u_[0])<.05)&(s>0)&(s<L)&md&(sz<.35)&(m=='mbase'))
    if m=='dark':                                                                              # 천장 위 어두운 판이 계단을 가로지르지 않게 구멍을 낸다
        q=md_=(np.abs(t[...,2]-3.10)<.012).all(1)
        for sg in(1,-1):
            nz=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])[:,2]*sg>0;U_=unary_union([Polygon(x[:,:2]) for x in t[q&nz] if Polygon(x[:,:2]).area>1e-6])
            if not U_.is_empty:flat('dark',U_.difference(STH),3.10,sg>0,res=None)
        k&=~q
    F=g['f'][k];t=t[k]
    if not len(F):continue
    parts=[(m,np.ones(len(F),bool))]
    if m=='asphalt':o=(t[...,0]>-152.3).all(1);parts=[(m,~o),('p4_asph',o)]                    # 광장을 가로지르는 차도만 따로(바깥 찻길과 밝기가 다르다)
    if m in('walltile','stone'):
        o=np.zeros(len(F),bool)
        if m=='walltile':
            for a,b in OUT_:o|=onseg(t[...,:2],a,b)
        parts=[('p4_brick' if m=='walltile' else m,~o)]                                         # 바깥 벽은 아래에서 새로 짓고, 계단 옆벽은 벽돌로
    for m2,q_ in parts:
        F_=F[q_]
        if not len(F_):continue
        kept+=len(F_);u,iv=np.unique(F_,return_inverse=True);F_=iv.reshape(-1,3);v,n,uv,lm=(g[q][u] for q in('v','n','uv','lm'));LM=np.full((len(v),2),-1.)
        if m2=='p4_brick':a=np.c_[-n[:,1],n[:,0]];uv=np.c_[(v[:,:2]*a).sum(1)/2.,-v[:,2]/2.]
        if (lm[:,0]>=0).any():
            L=connected_components(csr_matrix((np.ones(2*len(F_)),(np.r_[F_[:,0],F_[:,0]],np.r_[F_[:,1],F_[:,2]])),shape=(len(v),)*2),False)[1]
            for q in np.unique(L[lm[:,0]>=0]):
                w=np.flatnonzero(L==q);N=n[w[0]]
                if np.abs(n[w]-N).max()>.02:continue
                a=np.array([-N[1],N[0],0.]) if abs(N[2])<.9 else np.array([1.,0,0]);a/=np.linalg.norm(a);b=np.cross(N,a);P=np.c_[v[w]@a,v[w]@b];lo,hi=P.min(0),P.max(0);d=np.maximum(hi-lo,1e-3)
                if min(d)<.10 or max(d)>150:continue
                o=v[w[0]]+a*(lo[0]-P[0,0])+b*(lo[1]-P[0,1]);ch=B.plane_chart(o,a*d[0],b*d[1],RES if max(d)<60 else .10);LM[w]=B.cuv(ch,(P[:,0]-lo[0])/d[0],(P[:,1]-lo[1])/d[1])
        B.add(m2,v,n,uv,LM,F_)
c=OC.mean(1);zt=OC[...,2].max(1);B.col.append(OC[~((zt>.1)&(c[:,0]>-119.95)&(c[:,0]<-116.9)&(c[:,1]>178.3)&(c[:,1]<184.7))])
LAMPS+=[(l[0]-120,200-l[2],l[1],0 if abs(l[1]-2.89)<.03 else 2 if l[1]<2.5 else 3) for l in OJ['lamps']]
print('가져온 세모',kept)
# ================= 기둥 광고: 라임 셋에 다른 광고를 섞는다 [추정: 그림]
MIX=[['c6','c0',None,'c4'],['c3',None,'c1','c5'],[None,'c6','c5','c2'],['c7','c3','c4',None]];_lathe=B.lathe;NOW=[None,0]
def lathe(mat,*a,**k):
    if mat=='pz_ad' and NOW[0] is not None:
        s=NOW[0][NOW[1]%4];NOW[1]+=1
        if s:mat='p4_ad';k['uv']=A4[s]
    return _lathe(mat,*a,**k)
B.lathe=lathe
for i,(x,y) in enumerate(GC):NOW[:]=[MIX[i],0];adcol(x,y,.90,np.radians(17+R.integers(-3,4)),i+3)
NOW[0]=None
for x,y,r in WC+NEWC:whitecol(x,y,r)
for x,y,r in NEWC:                                                                             # 새 기둥의 충돌면(24각, 앞뒤 모두)
    a=np.linspace(0,2*np.pi,25);p=np.c_[x+r*np.cos(a),y+r*np.sin(a)];lo=np.c_[p,np.zeros(25)];hi=np.c_[p,np.full(25,H)];t=np.concatenate([np.stack([lo[:-1],lo[1:],hi[1:]],1),np.stack([lo[:-1],hi[1:],hi[:-1]],1)]);B.col+=[t,t[:,::-1]]
for x,y,r in AC:whitecol(x,y,r,.35)
for x,y,r in EC:whitecol(x,y,r,.62)
# ================= 판 벽: 90cm 너비의 흰 판, 6mm 틈
def panels(a,b,z0=0.,z1=H,mat='p4_pan',step=.90,rows=(1.29,2.49),collide=True):
    """a에서 b로 갈 때 오른쪽을 보는 판 벽"""
    a,b=np.array(a,float),np.array(b,float);L=np.hypot(*(b-a));wall(mat,a,b,z0,z1,uvm=3.6,collide=collide);F=Fr(B,(a+b)/2,((b-a)[1]/L,-(b-a)[0]/L));n=max(1,round(L/step))
    for i in range(1,n):x=-L/2+L*i/n;F.quad('pz_gd',(x-.003,-.0015,z0),(.006,0,0),(0,0,z1-z0),sub=(1,6))
    for z in rows:F.quad('pz_gd',(-L/2,-.0015,z-.003),(L,0,0),(0,0,.006),sub=(max(1,int(L/.5)),1))
    if z0<.01:base(a,b)
    return F,L
def adbox(F,x0,x1,z0,z1,key,at=None,mat='p4_ad',t=.06,d=.09,sub=(12,5)):
    """벽에 걸린 켜진 광고 상자. 그림은 비율에 맞게 가운데를 쓴다"""
    U=(at or A4)[key];w,h=x1-x0,z1-z0;ar=(U[2]-U[0])*4096/((U[3]-U[1])*(3328 if at is None else 6144));q=min(1,(w/h)/ar);v=min(1,ar/(w/h));cu,cv=(U[0]+U[2])/2,(U[1]+U[3])/2;uw,uh=(U[2]-U[0])*q/2,(U[3]-U[1])*v/2
    F.box('pz_gd',x0-t,x1+t,-d,0,z0-t,z1+t,'xXyzZ');frame2(F,x0,x1,z0,z1,.018,.004,'steel',-d);F.quad(mat,(x0,-d-.003,z0),(w,0,0),(0,0,h),uv=(cu-uw,cv-uh,cu+uw,cv+uh),sub=sub)
# ================= 차도 옆 광고 벽 [확인: 외곽, 계산: 판의 자리와 높이, 추정: 그림]
for p in polys(AW.difference(unary_union([Point(x,y).buffer(r+.012) for x,y,r in AC]))):
    if p.area<.8:continue
    q=np.array(p.simplify(.03).exterior.coords)[:-1]
    if Polygon(q).exterior.is_ccw:q=q[::-1]
    E=[]
    for a,b in zip(q,np.roll(q,-1,0)):
        L=np.hypot(*(b-a))
        if L<.35 and min(np.hypot(*(np.array(c[:2])-(a+b)/2)) for c in AC)<1.05:continue
        E.append((L,*panels(b,a),b,a))
    for L,F,_,a,b in sorted(E,key=lambda e:-e[0])[:3]:
        if L<3:continue
        u=(b-a)/L;n=np.array([u[1],-u[0]])
        if n[0]>0:                                                                             # 광장 쪽
            z0,z1=.36,2.40;h=z1-z0
            if (a+b)[1]/2>188:
                adbox(F,-L/2+.17,L/2-.17,z0,z1,'b0',t=.06,d=.10,sub=(24,6))                      # 틀을 꽉 채우는 긴 광고 [계산: 자리, 추정: 그림]
            else:                                                                              # 남쪽 칸: 북쪽 끝에 안내 단말, 그 남쪽으로 포스터 둘
                s_=1 if u[1]>0 else -1;TW=1.62;w=(L-TW-1.75)/2;xs=[s_*(L/2-TW-.35-w*(i+.5)-i*.45) for i in range(2)]
                for i,x in enumerate(xs):hh=min(h,w*.9);adbox(F,x-w/2,x+w/2,z0,z0+hh,f'lav{i}',A,'pz_adl',.05,.06,(6,5))
                xc=s_*(L/2-TW/2-.18);G=Fr(B,F.p((xc,0,0))[:2],-F.ey[:2])                        # 안내 단말: 흰 몸통, 비스듬한 화면과 서 있는 지도
                G.box('gloss',-.80,.80,-.42,0,.10,.92,'xXyZ',res=.05,collide=True);G.box('pz_gd',-.76,.76,-.36,0,0,.10,'xXy');G.box('gloss',-.80,.80,-.16,0,.92,2.18,'xXyZ',res=.05);G.box('pz_gd',-.80,.80,-.165,-.16,1.985,1.992,'y')
                G.quad('pz_at',(-.72,-.1625,2.02),(1.44,0,0),(0,0,.12),uv=(A['police'][0]+.0005,A['police'][1],A['police'][0]+.002,A['police'][1]+.002))
                for x,k_ in((-.40,'s0'),(.40,'s1')):
                    hh=.90;ww=hh*620/860;G.box('pz_gd',x-ww/2-.03,x+ww/2+.03,-.178,-.166,1.0,1.06+hh,'xXyzZ');G.quad('p4_lit',(x-ww/2,-.180,1.03),(ww,0,0),(0,0,hh),uv=A4[k_],sub=(3,4))
                G.box('pz_frame',-.72,.72,-.40,-.18,.918,.932,'xXyZ')
        else:
            k=int(L//2.4)
            for i in range(k):poster(F,-L/2+(i+.5)*L/k,1.10,.95,1.123,ADK[(i*2+1)%6] if i%2 else f'b1_{(i*3)%8}',bool(i%2),'pz_ad' if i%2 else 'pz_at')
a_=np.arctan2(203.4-193.52,-137.85+151.24)                                                     # 북쪽 흰 기둥의 안내문들 [계산: 자리]
oncol(-151.24,193.52,.88,a_+.10,'pz_at','exit11',.62,1.62,.62*240/1040*1.0);oncol(-151.24,193.52,.88,a_+.10,'pz_at','note0',.40,.98,.56);oncol(-151.24,193.52,.88,a_-.48,'pz_at','note1',.36,1.05,.50);oncol(-151.24,193.52,.88,a_+.72,'pz_at','smoke',.30,1.5,.30)
oncol(-125.9,170.56,.99,2.2,'pz_at','note2',.40,1.25,.56);oncol(-122.53,165.97,.75,1.9,'pz_at','exit12',.62,1.75,.143);oncol(-137.36,163.13,.75,1.4,'pz_at','smoke',.30,1.5,.30);oncol(-148.99,162.3,.75,.6,'pz_at','note0',.40,1.2,.56)
# ================= 동쪽 광고 벽 [확인: 외곽, 계산: 북쪽 끝의 흰 판과 로커의 자리(2017·2020 사진), 추정: 광고와 동쪽 면]
core=max(polys(EW.difference(unary_union([Point(x,y).buffer(r+.010) for x,y,r in EC]))),key=lambda p:p.area);q=np.array(core.simplify(.04).exterior.coords)[:-1]
if Polygon(q).exterior.is_ccw:q=q[::-1]
for a,b in zip(q,np.roll(q,-1,0)):
    L=np.hypot(*(b-a))
    if L<3:continue
    F,L=panels(b,a);n=-F.ey[:2];s_=1 if (b-a)[1]<0 else -1                                      # s_: +x가 북쪽이면 1
    if n[0]<0:                                                                                 # 서쪽 면: 북쪽 4.4m는 흰 판만, 남쪽에 긴 광고와 포스터 셋
        F_=lambda t:s_*(L/2-t)
        x0,x1=sorted((F_(4.6),F_(9.6)));adbox(F,x0,x1,.42,2.42,'w1',sub=(14,6))
        for i,k in enumerate(('b1_0','b1_5','b1_2')):x=F_(10.35+i*.86);F.box('pz_frame',x-.364-.028,x+.364+.028,-.022,0,.93-.028,.93+1.031+.028,'xXyzZ');F.quad('pz_at',(x-.364,-.0235,.93),(.728,0,0),(0,0,1.031),uv=A[k],sub=(4,5))
        x=F_(3.4);F.box('steel',x-.29,x+.29,-.012,0,1.44,1.76,'xXyzZ');F.quad('p4_at',(x-.28,-.0135,1.45),(.56,0,0),(0,0,.30),uv=A4['n2'])
    else:                                                                                      # 동쪽 면: 북쪽에 로커 줄, 남쪽에 포스터와 설비
        t=.9
        for k in('locker_end','pl_locker_ic','locker_8','pl_locker_old','locker_end'):
            I=PP.INFO[k];w=I['max'][0]-I['min'][0]
            if k=='locker_end':continue
            p=F.p((s_*(L/2-t-w/2),-I['max'][1]-.02,0));PP.place(B,k,p[0],p[1],PP.facing(*n));t+=w+.04
        t+=.6
        for k in('hydrant','extinguisher','aed_box'):I=PP.INFO[k];w=I['max'][0]-I['min'][0];p=F.p((s_*(L/2-t-w/2),0,0));PP.place(B,k,p[0],p[1],PP.facing(*n));t+=w+.22
        for i,k in enumerate(('b1_7','b1_3','b1_4')):
            x=s_*(L/2-t-.6-i*.86)
            if abs(x)+.4<L/2:F.box('pz_frame',x-.392,x+.392,-.022,0,.902,1.989,'xXyzZ');F.quad('pz_at',(x-.364,-.0235,.93),(.728,0,0),(0,0,1.031),uv=A[k],sub=(4,5))
# ================= 계단 덩어리의 바깥 벽 [확인: 외곽, 추정: 판과 걸린 것]
W_=[panels(a,b,collide=False) for a,b in OUT_[:-1]]
F,L=W_[2];adbox(F,-2.35,2.35,.45,2.33,'w0',sub=(13,6))                                          # 서쪽 긴 면
F,L=W_[1];PP.place(B,'pl_evac',*F.p((0,0,0))[:2],PP.facing(*-F.ey[:2]),1.55);x=-.9;F.box('pz_frame',x-.392,x+.392,-.022,0,.902,1.989,'xXyzZ');F.quad('pz_at',(x-.364,-.0235,.93),(.728,0,0),(0,0,1.031),uv=A['b1_6'],sub=(4,5))
F,L=W_[3]
for i,k in enumerate(('b1_1','b1_6','b1_3')):x=-.95+i*.86;F.box('pz_frame',x-.392,x+.392,-.022,0,.902,1.989,'xXyzZ');F.quad('pz_at',(x-.364,-.0235,.93),(.728,0,0),(0,0,1.031),uv=A[k],sub=(4,5))
F,L=W_[4];PP.place(B,'pl_map_wall',*F.p((-2.6,0,0))[:2],PP.facing(*-F.ey[:2]),1.55)
for i,k in enumerate(('c1','c5','c7')):x=.1+i*1.35;adbox(F,x-.5,x+.5,.95,1.97,k,t=.045,d=.05,sub=(5,5))
# ================= 계단 난간: 양쪽에 두 줄, 아래 끝은 둥글게 이어진다 [계산: 2017 사진]
ux=np.array([.194,.981]);ux/=np.hypot(*ux);nx=np.array([ux[1],-ux[0]])                           # ux: 계단 위에서 아래로(북쪽)
for a,b,s in(((-123.5,181.98),(-122.56,186.73),-1),((-126.25,182.52),(-125.31,187.28),1)):
    a,b=np.array(a)+nx*s*.085,np.array(b)+nx*s*.085;L=np.hypot(*(b-a));zt=lambda t:3.45-(3.45-.92)*t/L-.10;pt=lambda t,z:(*(a+ux*t),z)
    hi=[pt(t,zt(t)) for t in(.05,L*.33,L*.66,L-.12)];e1=[pt(L+.10,.79),pt(L+.40,.78),pt(L+.47,.74),pt(L+.49,.67),pt(L+.47,.60),pt(L+.40,.56),pt(L+.10,.57)];lo=[pt(t,zt(t)-.235) for t in(L-.12,L*.66,L*.33,.05)]
    B.tube('steel',hi+e1+lo,.0185,10)
    for t in np.linspace(.35,L-.35,6):
        for dz in(0,-.235):B.tube('steel',[pt(t,zt(t)+dz-.018),pt(t,zt(t)+dz-.055),(*(a+ux*t-nx*s*.08),zt(t)+dz-.055)],.007,6)
    p=pt(L+.30,0);B.tube('steel',[p,(p[0],p[1],.78)],.0185,10);B.lathe('steel',p[0],p[1],[(.05,.0),(.05,.006),(.018,.012)],16)
for i,(k,s) in enumerate((('n1',1),('n0',1))):                                                    # 계단 옆벽 앞 끝의 작은 안내
    pass
F=Fr(B,(-122.50,186.735),ux);F.box('steel',-.062,.062,-.012,0,.30,.80,'xXyzZ')
F=Fr(B,(-125.37,187.305),ux);F.box('steel',-.062,.062,-.012,0,.30,.80,'xXyzZ')
# 지상 계단(G2)의 맨 아랫단은 옛 판에서 막혀 있어 까맣게 구워져 있다. 그 앞과 위에 같은 단을 얇게 덧댄다
for a,b,z_ in(((-126.24,182.515),(-123.50,181.965),2.53),((-126.30,182.222),(-123.56,181.674),2.697)):
    a,b=np.array(a)+ux*.014,np.array(b)+ux*.014;B.quad('step',(*b,z_),(*(a-b),0),(0,0,.150),.04,2.)
# ================= 매단 안내판 [계산: 비공개 참고 사진의 각도, 추정: 글귀]
hang((-141.3,194.8),(-148.6,194.7),'signB','signBb',2.265,2.845);hang((-128.0,195.55),(-132.0,192.45),'signA','signB',2.265,2.845)
_A,_q=dict(A),Fr.quad
def hang4(a,b,k0,k1,z0,z1):
    A.update(A4);Fr.quad=lambda s,m,*x,**k:_q(s,'p4_lit' if m=='pz_atlit' else m,*x,**k)
    try:hang(a,b,k0,k1,z0,z1)
    finally:Fr.quad=_q;A.clear();A.update(_A)
sc=np.array([-124.15,188.3]);hang4(sc+nx*1.3,sc-nx*1.3,'st','st2',2.36,2.36+2.6*330/1960)          # 계단 앞 [계산: 2017 사진, 폭 2.45m]
sc=np.array([-126.5,166.6]);hang4(sc+np.array([1.5,.3]),sc-np.array([1.5,.3]),'st2','st',2.36,2.36+3.06*330/1960)
# ================= 바닥에 선 것
for k,x,y,f in(('pl_guide_totem',-133.4,171.2,(-.1,1)),('pl_bins_three',-127.2,175.35,(-.2,-1)),('pl_tactile_map',-127.5,188.1,(0,1)),('cone',-121.7,187.6,(0,1)),('cone',-121.2,186.9,(0,1))):
    PP.place(B,k,x,y,PP.facing(*f))
FL=unary_union([Polygon(t[:,:2]).buffer(.002) for m in('floor','p4_asph','cobble') if m in B.v for v_,f_ in((np.concatenate(B.v[m]),np.concatenate(B.f[m])),) for t in v_[f_] if abs(t[:,2]).max()<.05 and Polygon(t[:,:2]).area>1e-4])
M=B.done()
for s_,d_ in(('pz_adw','pz_ad'),('pz_adl','pz_adl')):
    if s_ in M and s_!=d_:g=M.pop(s_);h=M[d_];k=len(h['v']);M[d_]={q:np.concatenate([h[q],g[q]+(k if q=='f' else 0)]) for q in h}
nt={m:len(g['f']) for m,g in M.items()};print('삼각형',sum(nt.values()),'재질',len(M),'라이트맵 높이',B.sys[0],'등',len(LAMPS));print(sorted(nt.items(),key=lambda t:-t[1])[:12])
pickle.dump(dict(newc=NEWC,mesh=M,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),solids=[np.array(p.exterior.coords)[:-1] for p in polys(EW)]),open(os.environ.get('WORK','/tmp/w4')+'/scene.pkl','wb'))
