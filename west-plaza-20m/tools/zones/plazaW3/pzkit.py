"""서쪽 지하광장을 짓는 스크립트(w3.py, w4.py)가 함께 쓰는 것: 평면·벽, 초록 광고 기둥, 흰 기둥, 매단 안내판, 광고판, 옛 모형 읽기.
좌표 x 동, y 북, z 위(m), 지은 높이"""
import numpy as np,os,sys,json
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE+'/../..']
import mapbox_earcut as earcut
from shapely.geometry import Polygon,Point,LineString,box
from mesh import Builder
from kit import Fr
import importlib.util as _iu
_sp=_iu.spec_from_file_location('placed',HERE+'/../../../props/props.py');PP=_iu.module_from_spec(_sp);_sp.loader.exec_module(PP)
A=json.load(open(HERE+'/atlas.json'));H=2.90;CAM=(-119.0,199.56);bl=lambda y:-113.9+(y-190)*.1816
B=Builder();LAMPS=[];R=np.random.default_rng(33);RES=.05
x2=lambda a,b:a[0]*b[1]-a[1]*b[0]
def polys(g):return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1e-4]
def tri(p):
    rg=[np.array(p.exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in p.interiors];v=np.concatenate(rg);return v,earcut.triangulate_float64(v,np.cumsum([len(r) for r in rg]).astype('u4')).reshape(-1,3).astype(int)
FUV=lambda v:np.c_[(v[:,1]-CAM[1]-.39)/(5*.665),(v[:,0]-CAM[0]-.05)/(6*.52)]             # 이웃 구역과 이어지는 바닥 줄눈
def flat(mat,g,z,up=True,uv=None,uvm=1.,res=RES,collide=False,cell=14.):
    """수평면. 칸마다 라이트맵 한 장(칸 가장자리는 같은 자리를 재서 이음매가 없다)"""
    uv=uv or (lambda v:v/uvm)
    if g.is_empty:return
    X0,Y0,X1,Y1=g.bounds
    for i in range(int(X0//cell),int(X1//cell)+1):
        for j in range(int(Y0//cell),int(Y1//cell)+1):
            for p in polys(g.intersection(box(i*cell,j*cell,(i+1)*cell,(j+1)*cell))):
                v,f=tri(p);x0,y0,x1,y1=p.bounds;V=np.c_[v,np.full(len(v),z)];n=np.tile([0,0,1. if up else -1.],(len(v),1));LM=None
                if res and min(x1-x0,y1-y0)>.12:
                    c=B.plane_chart((x0,y0,z),(x1-x0,0,0),(0,y1-y0,0),res) if up else B.plane_chart((x0,y1,z),(x1-x0,0,0),(0,y0-y1,0),res);a,b=(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0);LM=B.cuv(c,a,b if up else 1-b)
                B.addfix(mat,V,n,uv(v),f,LM,collide)
def wall(mat,p,q,z0,z1,res=RES,uvm=1.,collide=True,uv=None):
    """p에서 q로 갈 때 오른쪽을 보는 벽"""
    p,q=np.array(p,float),np.array(q,float);L=np.hypot(*(q-p))
    if L<.01:return
    n=max(1,int(np.ceil(L/14)))
    for i in range(n):B.quad(mat,(*(p+(q-p)*i/n),z0),(*((q-p)/n),0),(0,0,z1-z0),res,uvm,uv,collide)
def unit(d,n):
    j=json.load(open(f'{d}/{n}.json'));b=open(f'{d}/{n}.bin','rb').read();o={}
    g=lambda s,k,t='<f4',w=3:np.frombuffer(b,t,s[k][1]//np.dtype(t).itemsize,s[k][0]).reshape(-1,w)
    for s in j['surfaces']:
        v,nn=g(s,'v'),g(s,'nm');o[s['name']]=dict(v=np.c_[v[:,0]-120,200-v[:,2],v[:,1]].astype(float),n=np.c_[nn[:,0],-nn[:,2],nn[:,1]].astype(float),uv=g(s,'uv',w=2).astype(float),lm=g(s,'uv2',w=2).astype(float),f=g(s,'i','<i4')[:,::-1].astype(int))
    c=np.frombuffer(b,'<f4',j['collision'][1]//4,j['collision'][0]).reshape(-1,3,3).astype(float);return j,o,np.stack([c[...,0]-120,200-c[...,2],c[...,1]],-1)
def arcbox(mat,x,y,r,a0,a1,z0,z1,d,seg,res=None,uv=None,side=True):
    """기둥 표면에 붙은 휜 판: 앞면과 네 옆면"""
    B.lathe(mat,x,y,[(r+d,z0),(r+d,z1)],seg,a0=a0,a1=a1,res=res,uv=uv)
    if side:
        for A_,Z in(((r,z0),(r+d,z0)),((r+d,z1),(r,z1))):B.lathe(mat,x,y,[A_,Z],seg,a0=a0,a1=a1)
        for a,s in((a0,-1),(a1,1)):
            c,q=np.cos(a),np.sin(a);V=[[x+(r)*c,y+(r)*q,z0],[x+(r+d)*c,y+(r+d)*q,z0],[x+(r+d)*c,y+(r+d)*q,z1],[x+r*c,y+r*q,z1]];B.addfix(mat,V,np.tile([-q*s,c*s,0],(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
ADK=['ad0','ad1','ad3','ad5','ad2','ad4']
def adcol(x,y,r,q0,i,first=False):
    """초록 광고 기둥. 높이 나눔 [확인: 사인계획 치수도], 네 장 판과 세로 홈, 가로 홈 세 줄, 문 모양 틀은 [계산: 사진]"""
    S=22;e=.013/r;D=.016
    B.lathe('dark',x,y,[(r-.05,0),(r-.05,.10)],48);B.lathe('steel',x,y,[(r-.045,.0),(r-.045,.085)],48,res=.06);B.lathe('dark',x,y,[(r-.05,.10),(r,.10)],48)
    B.lathe('pz_gd',x,y,[(r-D,.10),(r-D,H)],64)                                                  # 홈 바닥
    for k in range(4):
        a0,a1=q0+k*np.pi/2+e,q0+(k+1)*np.pi/2-e;am=(a0+a1)/2
        def P(m,z0,z1,rr=r,res=.03,uv=None):B.lathe(m,x,y,[(rr,z0),(rr,z1)],S,a0=a0,a1=a1,res=res,uv=uv)
        def lip(za,zb,ra,rb,m='green'):B.lathe(m,x,y,[(ra,za),(rb,zb)],S,a0=a0,a1=a1)
        lip(.10,.104,r-.004,r);P('green',.104,.497);lip(.497,.505,r,r-.010);P('panel',.505,1.015,r-.010,None,None);lip(1.015,1.023,r-.010,r)
        for z in(1.055,2.335,2.415,2.495):lip(z,z,r,r-.012,'pz_gd');lip(z+.012,z+.012,r-.012,r,'pz_gd')     # 가로 홈
        zz=[1.023,1.055,1.067,2.335,2.347,2.415,2.427,2.495,2.507,2.592]
        for z0,z1 in((zz[0],zz[1]),(zz[4],zz[5]),(zz[6],zz[7]),(zz[8],zz[9])):P('green',z0,z1)
        h=.62;ha=.545;z0,z1=1.115,2.285;g=.004/r                                                 # 문 틀(4mm 틈)과 광고 창
        for b0,b1 in((a0,am-h),(am-h+g,am-ha),(am+ha,am+h-g),(am+h,a1)):B.lathe('green',x,y,[(r,zz[2]),(r,zz[3])],max(3,int(S*(b1-b0)/(a1-a0))),a0=b0,a1=b1,res=.03)
        for za,zb in((zz[2],z0),(z0+.004,1.185),(2.215,z1-.004),(z1,zz[3])):B.lathe('green',x,y,[(r,za),(r,zb)],16,a0=am-ha,a1=am+ha,res=.03)
        arcbox('steel',x,y,r-.002,am-ha,am+ha,1.185,1.194,.008,14);arcbox('steel',x,y,r-.002,am-ha,am+ha,2.206,2.215,.008,14)
        for s in(-1,1):arcbox('steel',x,y,r-.002,am+s*ha-(.010/r if s>0 else 0),am+s*ha+(.010/r if s<0 else 0),1.185,2.215,.008,1)
        B.lathe('pz_ad',x,y,[(r+.001,1.194),(r+.001,2.206)],16,a0=am-ha+.010/r,a1=am+ha-.010/r,uv=A[ADK[0 if first and k==0 else (i*3+k)%6]])
        t=am+ha+.045;c,q=np.cos(t),np.sin(t)                                                     # 열쇠 구멍
        for zk in(1.52,1.88):F=Fr(B,(x+r*c,y+r*q),(c,q),zk);f=np.linspace(0,2*np.pi,13);V=[F.p((.011*np.cos(w),-.002,.011*np.sin(w))) for w in f[:-1]]+[F.p((0,-.003,0))];B.addfix('steel',V,np.tile([c,q,0],(13,1)),np.zeros((13,2)),[[j,(j+1)%12,12] for j in range(12)]);F.box('dark',-.0015,.0015,-.0035,-.003,-.006,.006,'y')
        lip(2.592,2.600,r,r-.010);u=A['head'];P('pz_hdg' if first else 'panel',2.600,2.790,r-.010,None,(u[0]+(u[2]-u[0])*(k+.02)/4,u[1],u[0]+(u[2]-u[0])*(k+.98)/4,u[3]) if first else None);lip(2.790,2.798,r-.010,r);P('green',2.798,2.868);lip(2.868,2.868,r,r-D,'pz_gd')
        for a,s in((a0,1),(a1,-1)):                                                              # 세로 홈의 옆면
            c,q=np.cos(a),np.sin(a);V=[[x+(r-D)*c,y+(r-D)*q,.10],[x+r*c,y+r*q,.10],[x+r*c,y+r*q,2.868],[x+(r-D)*c,y+(r-D)*q,2.868]];B.addfix('pz_gd',V,np.tile([q*s,-c*s,0],(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
def whitecol(x,y,r,q0=.45):
    """흰 기둥: 반들거리는 큰 판 네 장 x 세 단, 6mm 틈 [계산: 사진, 도면]"""
    S=20;g=.006;B.lathe('granite',x,y,[(r+.006,0),(r+.006,.095),(r-.01,.10)],64,res=.05);B.lathe('pz_gd',x,y,[(r-.012,.1),(r-.012,H)],48)
    zs=[.10,1.29,2.49,H]
    for z0,z1 in zip(zs,zs[1:]):
        for k in range(4):
            a0,a1=q0+k*np.pi/2+g/r/2,q0+(k+1)*np.pi/2-g/r/2;za,zb=z0+g/2,z1-(g/2 if z1<H else .02)
            B.lathe('gloss',x,y,[(r,za+.003),(r,zb-.003)],S,a0=a0+.003/r,a1=a1-.003/r,res=RES)
            for p,q in(((r-.012,za),(r-.003,za)),((r-.003,za),(r,za+.003)),((r,zb-.003),(r-.003,zb)),((r-.003,zb),(r-.012,zb))):B.lathe('gloss',x,y,[p,q],S,a0=a0,a1=a1)
            for a,s in((a0,-1),(a1,1)):
                c,w=np.cos(a),np.sin(a);b=a-s*.003/r;c2,w2=np.cos(b),np.sin(b);V=[[x+(r-.012)*c,y+(r-.012)*w],[x+(r-.003)*c,y+(r-.003)*w],[x+r*c2,y+r*w2]]
                for p,q,n in((V[0],V[1],(-w*s,c*s,0)),(V[1],V[2],((c-w*s)*.707,(w+c*s)*.707,0))):B.addfix('gloss',[[*p,za],[*q,za],[*q,zb],[*p,zb]],np.tile(n,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
def oncol(x,y,r,az,mat,key,w,z0,h,frame=True):
    """둥근 기둥에 붙인 휜 안내판. az: 바라보는 방위(동쪽 0, 반시계, 라디안)"""
    a=w/r/2
    if frame:arcbox('steel',x,y,r,az-a-.012/r,az+a+.012/r,z0-.012,z0+h+.012,.012,10)
    B.lathe(mat,x,y,[(r+.0145,z0),(r+.0145,z0+h)],12,a0=az-a,a1=az+a,uv=A[key])
def frame2(F,x0,x1,z0,z1,t=.05,d=.05,mat='steel',y=0.):
    for a in((x0-t,x0,z0,z1+t),(x1,x1+t,z0,z1+t),(x0,x1,z1,z1+t)):F.box(mat,a[0],a[1],y-d,y,a[2],a[3],'xXyzZ')
def base(p,q,h=.10):
    p,q=np.array(p,float),np.array(q,float);u=(q-p)/np.hypot(*(q-p));n=np.array([u[1],-u[0]])*.012;B.quad('granite',(*(p+n),0),(*(q-p),0),(0,0,h),.06,1.);B.quad('granite',(*(p+n),h),(*(q-p),0),(*(-n),0))
def poster(F,x,w,z,h,key,lit=False,mat=None):
    t=.035;F.box('steel',x-w/2-t,x+w/2+t,-.05,0,z-t,z+h+t,'xXyzZ');F.quad(mat or ('pz_atlit' if lit else 'pz_at'),(x-w/2,-.052,z),(w,0,0),(0,0,h),uv=A[key],sub=(4,4))
def hang(a,b,k0,k1,z0,z1):
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));u=(b-a)/L;F=Fr(B,(a+b)/2,(u[1],-u[0]));t=.075;F.box('pz_frame',-L/2-.02,L/2+.02,-t,t,z0-.02,z0,'xXyYzZ',res=None);F.box('pz_frame',-L/2-.02,L/2+.02,-t,t,z1,z1+.02,'xXyYzZ')
    for s in(-1,1):F.box('pz_frame',s*(L/2+.01)-.01,s*(L/2+.01)+.01,-t,t,z0,z1,'xXyY')
    F.quad('pz_atlit',(-L/2,-t+.004,z0),(L,0,0),(0,0,z1-z0),uv=A[k0],sub=(int(L/.45),2));F.quad('pz_atlit',(L/2,t-.004,z0),(-L,0,0),(0,0,z1-z0),uv=A[k1],sub=(int(L/.45),2))
    for x in np.linspace(-L/2+.5,L/2-.5,4):F.box('steel',x-.02,x+.02,-.03,.03,z1+.02,H,'xXyY');F.box('steel',x-.06,x+.06,-.06,.06,H-.006,H,'xXyYz')
# ================= 벽 꾸미기: 지은 벽에서 빈 자리를 찾아 포스터, 배선, 콘센트, 작은 표지를 건다 [추정]
def walls(mats=('pz_wall','walltile'),lmin=1.7):
    """바닥에서 천장까지 이어진 벽의 (가운데 아래, 앞 방향, 길이)"""
    S={}
    for m in mats:
        if m not in B.v:continue
        v,n,f=np.concatenate(B.v[m]),np.concatenate(B.n[m]),np.concatenate(B.f[m])
        for t,b in zip(v[f],n[f[:,0]]):
            if abs(b[2])>.1:continue
            u=np.array([-b[1],b[0],0]);k=(round(b[0],2),round(b[1],2),round(float(t[0]@b),1));s=t@u;S.setdefault(k,[]).append((s.min(),s.max(),t[:,2].min(),t[:,2].max(),u,b,t[0]@b))
    O=[]
    for k,e in S.items():
        e.sort(key=lambda q:q[0]);g=[[*e[0][:2],e[0][2],e[0][3]]]
        for q in e[1:]:
            if q[0]<g[-1][1]+.05:g[-1][1]=max(g[-1][1],q[1]);g[-1][2]=min(g[-1][2],q[2]);g[-1][3]=max(g[-1][3],q[3])
            else:g.append([*q[:4]])
        u,b,d=e[0][4:]
        for s0,s1,z0,z1 in g:
            if s1-s0>lmin and z0<.05 and z1>2.35:O.append(((b*d+u*(s0+s1)/2)[:2],b[:2],s1-s0,z1))
    return O
B1=[f'b1_{i}' for i in range(8)]
def dress(ok,seed=5,share=.62):
    """ok(x,y): 사람이 설 수 있는 자리인지. 벽마다 이미 걸린 것(앞 45cm, 높이 0.2~2.5m)을 피해 놓는다. 놓은 수를 돌려준다"""
    G=np.random.default_rng(seed);W_=walls();V=np.concatenate([np.concatenate(B.v[m])[np.concatenate(B.f[m])] for m in B.v]);lo,hi=V.min(1),V.max(1);h=(hi[:,2]>.22)&(lo[:,2]<2.5);V,lo,hi=V[h],lo[h],hi[h];n_=dict(포스터=0,배선=0,콘센트=0);last=-1
    for c,n,L,z1 in W_:
        F=Fr(B,c,n);q=np.abs(lo[:,:2]+hi[:,:2]-2*c).max(1)/2<L/2+6+(hi-lo)[:,:2].max(1);P=V[q]-F.o;x=P@F.ex;y=P@F.ey;k=(y.min(1)<-.004)&(y.max(1)>-.45)&(x.min(1)<L/2)&(x.max(1)>-L/2);X=np.arange(-L/2,L/2,.05);use=np.zeros(len(X),bool)
        for a,b in zip(x[k].min(1),x[k].max(1)):use|=(X>a-.10)&(X<b+.05)
        for i,a in enumerate(X):
            if not ok(*F.p((a+.025,-.55,0))[:2]):use[i]=True
        e=np.flatnonzero(np.diff(np.r_[True,use,True].astype(int)));runs=[(X[a],X[min(b,len(X)-1)]) for a,b in zip(e[::2],e[1::2]) if (b-a)*.05>.5]
        for a,b in runs:
            D=b-a;x0=a+.30
            if D>1.5 and G.random()<share+.2:                                                     # 포스터 틀: 두세 장씩 나란히
                w,hh=.728,1.031;m=min(int((D-.5)/(w+.13)),int(G.integers(2,5)))
                if m>0:
                    x0=a+.25+G.random()*max(0,D-.5-m*(w+.13));p=int(G.integers(8))
                    for i in range(m):
                        p=(p+int(G.integers(1,4)))%8;X_=x0+i*(w+.13)+w/2+.06;F.box('pz_frame',X_-w/2-.028,X_+w/2+.028,-.022,0,.93-.028,.93+hh+.028,'xXyzZ');F.quad('pz_at',(X_-w/2,-.0235,.93),(w,0,0),(0,0,hh),uv=A[B1[p]],sub=(4,5));n_['포스터']+=1
                    x0+=m*(w+.13)+.1
            if b-x0>.5 and G.random()<.55 and z1<3.2:                                             # 천장에서 내려온 노출 배관과 상자
                X_=x0+.15+G.random()*(b-x0-.4);z=(1.25,1.55,.45)[G.integers(3)];F.tube('steel',[(X_,-.020,H),(X_,-.020,z+.2)],.0125,8);F.box('steel',X_-.055,X_+.055,-.055,0,z,z+.20,'xXyzZ');F.box('dark',X_-.035,X_+.035,-.058,-.055,z+.05,z+.15,'xXyzZ')
                for zz in(H-.35,(H+z)/2):F.box('steel',X_-.030,X_+.030,-.026,0,zz,zz+.02,'xXyzZ')
                n_['배선']+=1;x0=X_+.12
            if b-x0>.3 and G.random()<.5:X_=b-.18;F.box('steel',X_-.035,X_+.035,-.006,0,.26,.38,'xXyzZ');F.box('dark',X_-.017,X_+.017,-.0075,-.006,.29,.35,'y');n_['콘센트']+=1
    return n_
