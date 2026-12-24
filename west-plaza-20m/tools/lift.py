"""높이 맞춤표(game/data/lift.bin, lift.json)를 만든다.
구역들은 "지하광장 바닥 = 0"에서 계단 단 수로 쌓은 높이(지은 높이)로 만들어져, JR과 지하광장이 실제보다 0.4~1.25m 낮다.
구역 파일은 고치지 않고, 게임이 불러올 때 모든 점을 이 표의 값만큼 올리고 내린다(game/world.gd의 lift, surface.gdshader의 vertex).
같은 자리와 같은 높이의 점은 어느 구역이든 똑같이 움직이므로 이음매가 벌어지지 않는다. 표를 지우면 옛 높이로 돌아간다.
표는 둘이다. 앞의 것은 모두가 쓰고, 뒤의 것은 JR 승강장과 열차가 쓴다(16번선 서쪽과 북쪽 끝 말고는 같다).
실제 높이의 근거: PLATEAU 신주쿠구 2025 지하 모형(지하광장, JR 통로, 지하철 통로)과 도쿄도 점군(JR 승강장). 게이오와 오다큐 지하는 자료가 없어 지하광장과 같은 만큼 올린 추정이다.
쓰는 법: python3 tools/lift.py game/data      구역을 더하거나 바꾼 뒤 다시 돌린다"""
import os,sys,json,numpy as np
from scipy import ndimage as ni
G=sys.argv[1].rstrip('/')+'/' if __name__=='__main__' else ''
X0,X1,Y0,Y1=-240,260,-350,380                          # 지도 좌표(m), 1m 칸. 밖은 가장자리 값을 그대로 쓴다
K=[-16.2,-11.,-7.,-5.3,-4.2,-2.1,0.,.8,2.,3.,3.6,4.9,5.1,5.9,6.8,9.,10.9,11.6,12.15,14.]      # 지은 높이의 마디. 마디 사이는 곧게 잇고, 양 끝 밖은 0
NX,NY=X1-X0+1,Y1-Y0+1
def d_plaza(x): return np.maximum(1.0+.0042*x,.18)     # 지하광장과 JR 통로(높이 0): 서쪽 +0.18, 광장 +0.4~0.7, JR 통로 +0.8~1.25
def d_metro(x):                                        # 지하철 동서 통로(높이 -2.1): 서쪽 +0.43, 동쪽 끝 -0.58, 산초메 쪽에서 0
    y=np.interp(np.arange(-400,400.),[-400,-75,95,175,400],[.43,.43,-.58,0,0]);return np.interp(x,np.arange(-400,400.),ni.gaussian_filter1d(y,8,mode='nearest'))
def whole(n):
    """구역 하나. tools/split.py가 나눈 구역은 작업 구역들을 하나로 이어 붙인다. 셋째는 [(작업 구역, 첫 표면, 첫 충돌 세모)]"""
    H=json.load(open(G+n+'.json'))
    if 'units' not in H:return H,np.memmap(G+n+'.bin','u1','r'),[(n,0,0)]
    buf=[];o=0;S_=[];C=[];W=[];c=0
    for u in H['units']:
        J=json.load(open(G+u+'.json'));b=np.memmap(G+u+'.bin','u1','r');W.append((u,len(S_),c))
        for s in J['surfaces']:
            s=dict(s)
            for k in('v','nm','uv','uv2','c','i'):r=b[s[k][0]:sum(s[k])];s[k]=[o,len(r)];o+=len(r);buf.append(r)
            S_.append(s)
        r=b[J['collision'][0]:sum(J['collision'])];C.append(r);c+=len(r)//36
    H['surfaces']=S_;H['collision']=[o,sum(map(len,C))];return H,np.concatenate(buf+C),W
def parts():
    for n in ['plaza','keio_b2','jr_north']+json.load(open(G+'zones.json')):
        if n.startswith('z_train'):continue
        J,b,_=whole(n);yield n,J,b
def raster(tris):                                      # 세모들이 덮는 칸
    from PIL import Image,ImageDraw
    im=Image.new('1',(NX,NY));d=ImageDraw.Draw(im)
    for t in tris:d.polygon([(x-X0,y-Y0) for x,y in t],fill=1,outline=1)
    return np.array(im)
NK=[-24.,-22.2,-16.2,-16.,-12.9,-11.,-7.,-5.3,-4.2,-4.05,-2.6,-2.1,0.]                                     # 니시구치역이 쓰는 마디(모자란 것은 K에 더한다)
def nishi(D,FL):
    """오에도선 신주쿠니시구치역(x -180~-85, y 300 북쪽의 땅속). 다른 구역이 없는 자리라 원래 표를 만든 뒤에 덧씌운다. 옛 마디의 값은 다른 곳에서 그대로다.
    근거(계산): PLATEAU 신주쿠구 2025 지하 모형의 바닥과 천장. 지하 1층 -7.11, -7.31, 북쪽 -7.47. 개찰층 남쪽 -15.8, y 366~377의 비탈 아래로 -16.85, 북쪽 에스컬레이터 발치 -15.94.
    추정: 승강장은 자료가 없어, 계단(31단)이 그대로 맞도록 개찰층과 같은 만큼 내린다"""
    global K,NY,Y1
    Kn=sorted(set(K)|set(NK));o=[np.interp(z,K,np.arange(len(K))) for z in Kn];E=np.stack([D[int(i)]*(1-i%1)+D[min(int(i)+1,len(K)-1)]*(i%1) for i in o]).astype(float);E[0]=0
    E=np.concatenate([E,np.repeat(E[:,-1:],140,1)],1);K,NY,Y1=Kn,NY+140,Y1+140;k={z:i for i,z in enumerate(K)}
    x=np.arange(X0,X1+1)[None,:].repeat(NY,0).astype(float);y=np.arange(Y0,Y1+1)[:,None].repeat(NX,1).astype(float);u=.9763*(x+110)+.2166*(y-340);t=-.2166*(x+110)+.9763*(y-340)
    m=(x>-182)&(x<-84)&(y>300);I=lambda v,a,b:np.interp(v,a,b);old=E.copy()
    F=I(y,[319,327,396,403],[-.11,-.31,-.31,-.47]);C=I(y,[319,327,396,403],[-.22,-.33,-.33,-.60]);C=C+(np.maximum(F,C)-C)*np.clip((x+124)/6,0,1)*(y>390)      # 지하 1층의 바닥과 천장. D3 앞은 계단 어귀가 꺾이지 않게 바닥만큼만
    G=np.where(u<-8.8,.2,I(t,[26,37],[.2,-.85]));G=np.where(t>33,-.85,G);H=np.where(t>33,-.95,np.where(u<-8.8,-.1,I(t,[26,37],[-.1,-.95])))      # 개찰층의 바닥과 천장
    d2=(y>345)&(y<368)&(x<-118.6)&(x>-146)                                                                # D2 계단참(-3.11)은 아래 계단과 함께 내린다
    for z,v in((-22.2,-.85),(-16.2,G),(-16.,G),(-12.9,H),(-11.,H+(F-H)*1.9/5.9),(-7.,F),(-5.3,F),(-4.2,C),(-4.05,C),(-2.6,np.where(d2,F,I(y,[340,346],[0,.05])))):E[k[z]]=np.where(m,v,E[k[z]])
    for z in(-2.1,0.):E[k[z]]=np.where(d2,F,E[k[z]])
    for i in range(len(K)-1):                          # 지하 1층 비탈의 꺾인 곳만 부드럽게
        if K[i]<-2.5 and K[i]>-22.3:E[i]=np.where(m,ni.gaussian_filter(E[i],1.4 if K[i]<-12. else .8,mode='nearest'),E[i])
    B=E.copy();W=np.zeros_like(E);FN=[]
    for f in FL:                                       # 지하 1층까지의 계단과 에스컬레이터는 나란한 것끼리 한 벌로 묶는다(층계참에서 나뉜 조각마다 따로 셈하면 꺾인다)
        p=f.reshape(-1,3)
        if not(p[:,0].min()>-182 and p[:,0].max()<-84 and p[:,1].min()>300):continue
        while p[:,2].max()<-2.:
            j=[i for i,q in enumerate(FN) if q[...,2].max()<-2. and q[...,2].min()<p[:,2].max()+.05 and q[...,2].max()>p[:,2].min()-.05 and all(p[:,c].min()<q[...,c].max()+1 and q[...,c].min()<p[:,c].max()+1 for c in(0,1))]
            if not j:break
            f=np.concatenate([f,FN.pop(j[0])]);p=f.reshape(-1,3)
        FN.append(f)
    for f in FN:                                       # 계단과 에스컬레이터는 두 끝이 움직인 만큼을 고르게 나눈다. 디딤판에서 2.3m 넘게 위에 있는 천장은 건드리지 않는다
        if os.environ.get('SHOW'):print('묶음',len(f),f.reshape(-1,3).min(0).round(1),f.reshape(-1,3).max(0).round(1))
        p=f.reshape(-1,3);lo,hi=p[:,2].min(),p[:,2].max();a,b=p[p[:,2]<lo+.05,:2].mean(0),p[p[:,2]>hi-.05,:2].mean(0);da,db=lift(B,*a,lo),lift(B,*b,hi)
        if max(abs(da),abs(db))<.02:continue
        s=np.full((NY,NX),-99.)
        for g in f:
            q=np.where(raster([g[:,:2]]));n=np.cross(g[1]-g[0],g[2]-g[0]);s[q]=np.maximum(s[q],np.clip(g[0,2]-(n[0]*(q[1]+X0-g[0,0])+n[1]*(q[0]+Y0-g[0,1]))/n[2],g[:,2].min(),g[:,2].max()))
        e,(jy,jx)=ni.distance_transform_edt(s<-90,return_indices=True);w=np.clip(1-(e-1.2)/1.,0,1);s=s[jy,jx]
        for i,z in enumerate(K):
            if lo+.02<z<hi-.02:
                g=(w>W[i])&(max(z,-4.05 if z==-4.2 else z)<s+2.3);E[i][g]=(B[i]*(1-w)+(da+(db-da)*(z-lo)/(hi-lo))*w)[g];W[i][g]=w[g]
    return E
def flights():                                         # 계단과 에스컬레이터 한 벌씩: (세모들, 아래 높이, 위 높이). 층계참으로 나뉜 것은 하나로 잇는다
    from scipy.spatial import cKDTree
    from scipy.sparse.csgraph import connected_components
    A=[]
    for n,J,b in parts():
        if n in('z_kabukist','z_ogado','z_terrace','z_shindori','z_oedo_n') or n.startswith('z_busterm'):continue
        c=J['collision'];v=np.frombuffer(b[c[0]:sum(c)].tobytes(),'<f4').reshape(-1,3,3).astype(float);v=np.stack([v[...,0]-120,200-v[...,2],v[...,1]],-1)
        q=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);a=np.linalg.norm(q,axis=1)+1e-12;u=abs(q[:,2])/a;s=v[(u>.68)&(u<.985)&(a>.02)]
        if n=='z_eastground':s=s[s[...,1].min(1)<267.5]
        if not len(s):continue
        t=cKDTree(s.mean(1));k,l=connected_components(t.sparse_distance_matrix(t,2.5));A+=[[s[l==j]] for j in range(k) if np.ptp(s[l==j][...,2])>.4]
    A=[a[0] for a in A];go=True
    while go:
        go=False
        for i in range(len(A)):
            for j in range(len(A)):
                if i!=j and abs(A[i][...,2].max()-A[j][...,2].min())<.05 and min(abs(A[i][...,2].max()-h) for h in(-2.1,0,5.1))>.1:
                    p,q=A[i].reshape(-1,3),A[j].reshape(-1,3);p=p[p[:,2]>p[:,2].max()-.1];q=q[q[:,2]<q[:,2].min()+.1]
                    if np.min(np.hypot(*(p[:,None,:2]-q[None,:,:2]).transpose(2,0,1)))<3.2:A[i]=np.r_[A[i],A[j]];del A[j];go=True;break
            if go:break
    return A
def build():
    """표 둘: 모두가 쓰는 것과 JR 승강장·열차(JR)가 쓰는 것"""
    global K,NY,Y1
    # 마루노우치선 위층 통로는 바로 옆 동쪽 지상 계단을 따라 천장이 꺾이지 않게 둘째 표를 쓴다
    o=K,NY,Y1;D,FL=build0();W,FW=build0(True);E,_=build0(skip=True);y=np.arange(Y0,Y1+1)>200;i=np.array(K)<=3.;W[np.ix_(i,y)]=E[np.ix_(i,y)];D=nishi(D,FL);K,NY,Y1=o;return D,nishi(W,FW)
JR=['z_marunouchi_up','z_jrp15','z_jrp7s','z_jrp5','z_jrp3','z_jrp1','z_train04','z_train12','z_train14','z_train16']
def build0(west=False,skip=False):
    """west: JR 승강장과 열차의 표. 16번선 서쪽은 오다큐 지상 승강장(그대로)과 벽 하나 사이라, 표 하나로는 변하는 폭이 열차와 선로에 걸려 옆으로 기운다.
    북쪽 끝(y 240~302)도 선로가 땅을 따라 1.25m 내려가지 않고 둑 위의 선로(z_ogado)와 이어지게 한다"""
    x=np.arange(X0,X1+1)[None,:].repeat(NY,0).astype(float);y=np.arange(Y0,Y1+1)[:,None].repeat(NX,1).astype(float)
    J_,N_,C_,OD,BL,BN=[],[],[],[],[],[]
    for n,J,b in parts():
        c=J['collision'];v=np.frombuffer(b[c[0]:sum(c)].tobytes(),'<f4').reshape(-1,3,3).astype(float)
        q=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);a=np.linalg.norm(q,axis=1)+1e-12;u=abs(q[:,1])/a;xy=np.stack([v[...,0]-120,200-v[...,2]],-1);lo,hi=v[...,1].min(1),v[...,1].max(1)
        flat=(u>.985)&(a>.02)
        if n.startswith('z_jrp'):J_+=list(xy[flat&(lo>4.8)&(hi<5.4)])
        if n.startswith('z_jrp'):                      # 선로 자갈
            for s in J['surfaces']:
                g=lambda k,t,m:np.frombuffer(b[s[k][0]:sum(s[k])].tobytes(),t).reshape(-1,m)
                p=g('v','<f4',3)[g('i','<i4',3)].astype(float);p=p[(p[...,1].min(1)>3.6)&(p[...,1].max(1)<4.4)&(np.ptp(p[...,1],axis=1)<.05)];p=np.stack([p[...,0]-120,200-p[...,2]],-1);p=p[np.ptp(p,axis=1).max(1)>1];q=p[...,1].max(1)<246;BL+=list(p[q]);BN+=list(p[~q])
        if n in('z_odakyu_1f','z_westground','z_eastground','z_ogado'):N_+=list(xy[(u>.68)&(a>.02)&(lo>3.9)&(hi<9.5)])
        if n=='z_odakyu_1f':OD+=list(xy[flat&(lo>4.6)&(hi<5.4)])
        if n in('z_jrsouth','z_southgate','z_terrace','z_busterm3'):C_+=list(xy[flat&(lo>10.9)])
    FL=flights();C_+=[t[:,:2] for f in FL if f[...,2].max()>11 for t in f];J_,N_,C_,OD,BL,BN=map(raster,(J_,N_,C_,OD,BL,BN));N_|=(y>256);N_=ni.binary_closing(np.pad(N_,9),iterations=8)[9:-9,9:-9];N_&=~ni.binary_dilation(J_,iterations=2)|(y>256);PF=J_.copy();J_&=~N_
    if west:BL=BL|BN;N_&=~((y>=240)|(J_.any(1)[:,None]&(x<X0+J_.argmax(1)[:,None]+4)))
    J_|=BL&~ni.binary_dilation(N_,iterations=5)
    e=ni.distance_transform_edt;s1=lambda t:np.clip(t,0,1)
    w=s1((e(~N_)-1)/(np.minimum(e(~J_),e(~N_))+np.maximum(e(~N_)-1,.01)));w=np.where(J_,1,w);w[N_]=0;w=np.where(e(~J_)<4,s1((e(~N_)-1)/3),s1((e(~N_)-3)/4)*w);w[ni.binary_dilation(PF,iterations=1)]=1                   # JR 선로와 승강장 1, 바깥 땅 0
    far=s1((e(~J_)-25)/25);w*=1-far
    cc=s1(1-(e(~C_)-3)/4);cc=np.where(y<-40,1,cc)      # 위에 남쪽 콩코스와 다리가 있는 곳
    od=s1(1-(e(~OD)-1)/3)
    d0,dm=d_plaza(x),d_metro(x);D=np.zeros((len(K),NY,NX));k={z:i for i,z in enumerate(K)}
    m=np.maximum(s1((x-76)/14)*s1((y-90)/20),np.where(x<28,s1((y-np.where(x<-45,235,240))/6),np.where(x<39,s1((.1216*(x-35.9)-.9926*(y-257.6))/-5.5),s1((y-np.where(x<42,261.5,263.5))/np.where(x<42,2,3)))));m[y<90]=0      # 지하철 통로가 있는 곳: 천장까지 바닥과 함께 움직인다
    e0=d0*(1-s1((x-80)/20))                                                                             # 동쪽 땅속은 0으로
    nn=s1((y-155)/55)                                                                                 # -2.1 층: 남쪽은 게이오와 오다큐(광장과 함께), 북쪽은 지하철
    D[k[-7.]]=e0*(1-nn)*.7;D[k[-5.3]]=e0*(1-nn);D[k[-4.2]]=e0*(1-nn);D[k[-2.1]]=e0*(1-nn)+dm*nn
    up=1-m
    for z in(0.,.8,2.,3.,3.6,4.9,5.1,5.9,6.8,9.,10.9,11.6,12.15,14.):
        S=e0*(1-s1((z-3.6)/1.3)) if z>3.6 else e0*(1-od if z==3.6 else 1);                 # 땅은 그대로
        P=e0+(1.25-e0)*min(z/5.1,1) if z<=9 else 1.25*(1-cc)*(z<12)
        M=dm*(z<2) if z>0 else dm
        v=P*w+S*(1-w);t=m if z<(3 if west else 4) else 0      # JR의 표는 선로 자갈(3.8)이 지하철 통로의 값에 끌려가지 않게 한다
        if z==0:t=np.where((x>=28)&(x<39),s1((.9926*(y-257.6)-.1216*(x-35.9)-3.)/2.),m)      # 계단 위 끝의 바닥은 평평하게
        D[k[z]]=v*(1-t)+M*t
    for z in(-2.1,0.,.8):                              # 북쪽 끝: 내리막 거리에 닿기 전에 0으로
        D[k[z]]*=1-s1((y-(np.where(x<60,318,350) if z<0 else 316))/22)
    for i in range(len(K)):D[i]=ni.gaussian_filter(D[i],1.2,mode='nearest')
    trk=BL&(y<240)                                     # 계단 옆의 선로와 열차는 계단을 따라 움직이지 않는다
    D[0]=0;D[-1]=0;B=D.copy();W=np.zeros_like(D)
    for f in FL:
        if skip and f[...,2].min()>-.1 and 215<f[...,1].min()<262 and 36<f[...,0].min()<46:continue
        # 계단은 아래 끝과 위 끝이 움직인 만큼을 고르게 나눈다(그대로 두면 천장 높이의 마디에서 꺾인다)
        p=f.reshape(-1,3);lo,hi=p[:,2].min(),p[:,2].max();a,b=p[p[:,2]<lo+.05,:2].mean(0),p[p[:,2]>hi-.05,:2].mean(0);lo=5.1 if 4.7<lo<5.1 else lo;hi=11.6 if 11.6<hi<11.9 or(hi>12.2 and a[1]>0) else hi;da,db=lift(B,*a,lo),lift(B,*b,hi);hi=max(h for h in K if h<=hi+.02) if 5.1<hi<9 and db<.05 else hi;lo=max(lo,K[0])      # 에스컬레이터 발판 밑의 우묵한 곳은 바닥 높이로 본다
        w=s1(1-(e(~raster(list(f[...,:2])))-1.2)/1.);w=np.maximum(w*s1(e(~trk)/1.6),s1(1.5-e(~raster(list(f[...,:2]))))) if lo>4.9 else w
        if np.hypot(a[0]-65.5,a[1]-139)<4:w=w*s1((139.4-y)/1.)      # 계단 앞 홀의 천장은 그대로
        if abs(a[0]-45)<2.5 and abs(a[1]-222)<1.5:w=w*s1(y-221)      # 동쪽 지상 계단 앞, JR 북쪽 통로의 천장은 그대로
        if abs(a[0]-42)<4 and abs(a[1]-259)<3:w=w*s1(x+.12*(y-258)-38.4-.9*s1((y-261)/1.5))*s1((y-.12*(x-39)-258.6)/1.)      # 동쪽 지상 계단: 바로 옆 마루노우치 쪽 계단의 천장은 건드리지 않는다
        for i,z in enumerate(K):
            if lo+.02<z<hi-.02:
                v=np.interp(z,[lo,3.84,hi],[da,.2,db]) if np.hypot(a[0]-65.5,a[1]-139)<4 else da+(db-da)*(z-lo)/(hi-lo)      # 동쪽 개찰구 바깥 계단은 천장이 낮아 참을 덜 올린다
                g=w>W[i];D[i][g]=(B[i]*(1-w)+v*w)[g];W[i]=np.maximum(W[i],w)
    return D,FL
def lift(D,x,y,z):                                     # 지은 자리 -> 올릴 높이. game/world.gd의 lift와 같은 셈
    x=np.clip(np.asarray(x,float)-X0,0,NX-1-1e-6);y=np.clip(np.asarray(y,float)-Y0,0,NY-1-1e-6);z=np.asarray(z,float);i=x.astype(int);j=y.astype(int);a=x-i;b=y-j
    kk=np.clip(np.searchsorted(K,z,side='right')-1,0,len(K)-2);t=np.clip((z-np.array(K)[kk])/np.diff(K)[kk],0,1)
    f=lambda k:(D[k,j,i]*(1-a)+D[k,j,i+1]*a)*(1-b)+(D[k,j+1,i]*(1-a)+D[k,j+1,i+1]*a)*b
    return f(kk)*(1-t)+f(kk+1)*t
def cutpoints(n,A):
    from split import CUT
    from scipy.spatial import cKDTree
    if n not in CUT or not CUT[n][2]:return None
    v=np.unique(np.round(np.concatenate([t.reshape(-1,3) for k,t in A if k!='collision']).astype(float),4),axis=0);v=np.stack([v[:,0]-120,200-v[:,2],v[:,1]],-1)
    return cKDTree(v[np.any([abs(a*v[:,0]+b*v[:,1]-c)<3e-3 for a,b,c,*_ in CUT[n][2]],axis=0)])
def touch(tree,t):                                      # 세모의 변이나 꼭짓점에 자른 점이 닿는가
    if not len(t):return np.zeros(0,bool)
    c=t.mean(1);r=np.linalg.norm(t-c[:,None],axis=2).max(1)+.01;o=np.zeros(len(t),bool)
    for i,q in enumerate(tree.query_ball_point(c,r)):
        p=tree.data[q]
        for a,b in((0,1),(1,2),(2,0)):
            if not len(p) or o[i]:break
            e=t[i,b]-t[i,a];s=np.clip((p-t[i,a])@e/max(e@e,1e-12),0,1);o[i]=(np.linalg.norm(t[i,a]+s[:,None]*e-p,axis=1)<.005).any()
    return o
def splits(D0,DW,only=()):                                         # 큰 세모가 표의 굽은 곳에 걸치면 옆의 잘게 나뉜 면과 어긋난다. 어긋남이 3cm를 넘는 세모와, 한 변을 몇으로 나눌지
    out={};names=[n for n in ['plaza','keio_b2','jr_north']+json.load(open(G+'zones.json'))]                    # DW: JR의 표
    for n in [n for n in names if not only or n in only]:
        J,b,W=whole(n);D=DW if n in JR else D0;o={};E=[];c=J['collision'];A=[('collision',np.frombuffer(b[c[0]:sum(c)].tobytes(),'<f4').reshape(-1,3,3))]
        for i,s in enumerate(J['surfaces']):A.append((str(i),np.frombuffer(b[s['v'][0]:sum(s['v'])].tobytes(),'<f4').reshape(-1,3)[np.frombuffer(b[s['i'][0]:sum(s['i'])].tobytes(),'<i4').reshape(-1,3)]))
        CV=cutpoints(n,A)                              # split.py가 자른 선 위의 점들. 여기 걸친 세모는 이웃과 변이 달라져서 몇 mm만 어긋나도 실금이 보인다
        for k,t in A:
            t=np.stack([t[...,0].astype(float)-120,200.-t[...,2],t[...,1].astype(float)],-1);r=[];ix=np.where((np.ptp(t,axis=1).max(1)>.8)&(t[...,2].min(1)<K[-1])&(t[...,2].max(1)>K[0]))[0]
            def err(t,m):                              # m으로 나눈 뒤 남는 어긋남
                e=np.zeros(len(t));g=[(i/m,j/m) for i in range(m) for j in range(m-i)]
                for i,j in g:
                    q=[np.array([1-u-v,u,v]) for u,v in((i,j),(i+1/m,j),(i,j+1/m))];P=[np.einsum('i,nij->nj',w,t) for w in q];l=[lift(D,*p.T) for p in P]
                    for w in((.5,.5,0),(0,.5,.5),(.5,0,.5),(.25,.75,0),(.75,.25,0),(0,.25,.75),(0,.75,.25),(.25,0,.75),(.75,0,.25)):e=np.maximum(e,abs(lift(D,*sum(a*p for a,p in zip(w,P)).T)-sum(a*x for a,x in zip(w,l))))
                return e
            if not len(ix):continue
            q=np.cross(t[ix,1]-t[ix,0],t[ix,2]-t[ix,0]);up=abs(q[:,2])<.25*np.linalg.norm(q,axis=1)       # 곧추선 면은 제 면 안에서만 움직여 거의 안 보인다: 12cm 넘을 때만, 충돌면은 그대로. 충돌면은 턱이 1cm만 남아도 계단 끝에서 발이 걸려 더 잘게 나눈다
            for ix,lim,M in((ix[~up],.03 if k!='collision' else .008,(2,4,8,16,24)),)+(((ix[up],.04,(2,4,8)),) if k!='collision' else ()):
                if not len(ix):continue
                sz=np.zeros(len(t))+lim
                if n.startswith('z_nishi') and k!='collision':sz=np.where(np.ptp(t,axis=1)[:,:2].max(1)>2,.003,.012)      # 넓은 천장과 바닥은 이웃과 몇 mm만 어긋나도 실금이 보인다
                if CV is not None and k!='collision':sz[ix[touch(CV,t[ix])]]=.002
                ix=ix[err(t[ix],1)>sz[ix]]
                for m in M:
                    if not len(ix):break
                    ok=err(t[ix],m)<sz[ix] if m<M[-1] else np.ones(len(ix),bool);r+=[[int(i),m] for i in ix[ok]];ix=ix[~ok]
            if k!='collision':E.append((k,t,dict(r)))
            elif r:o[k]=sorted(r)
        o.update(match(D,E,.003 if n.startswith('z_nishi') else .008 if CV is None else .003))
        for k,r in o.items():                          # 작업 구역마다의 번호로
            for u,s0,c0 in W[::-1]:
                if k!='collision' and int(k)>=s0:out.setdefault(u,{})[str(int(k)-s0)]=r;break
                if k=='collision':
                    q=[[t-c0,m] for t,m in r if t>=c0];r=[e for e in r if e[0]<c0]
                    if q:out.setdefault(u,{})[k]=q
    return out
def match(D,E,th):                                       # 맞닿은 두 세모를 서로 다르게 나누면 변을 따라 틈이 생긴다. 틈이 th를 넘으면 큰 쪽 수로 맞춘다
    L=[(k,i) for k,t,r in E for i in range(len(t))]
    if not L:return {}
    T=np.concatenate([t for _,t,_ in E]);m=np.array([r.get(i,1) for _,t,r in E for i in range(len(t))]);u=np.where(np.ptp(T,axis=1).max(1)>.3)[0]
    a,b=T[u][:,[0,1,2]].reshape(-1,3),T[u][:,[1,2,0]].reshape(-1,3);q=np.sort(np.stack([np.rint(p*500).astype(np.int64)@[1,1<<20,1<<40] for p in(a,b)],1),1);_,g=np.unique(q,axis=0,return_inverse=True);g=g.ravel();tr=np.repeat(u,3)
    s=np.linspace(0,1,49);la,lb=lift(D,*a.T),lift(D,*b.T);mid=[lift(D,*(a+(b-a)*k).T) for k in s];S=np.stack(mid,1)
    gap={}
    for k in(1,2,4,8,16,24):n=np.stack([lift(D,*(a+(b-a)*j/k).T) for j in range(k+1)],1);f=np.minimum((s*k).astype(int),k-1);w=s*k-f;gap[k]=abs(S-n[:,f]*(1-w)-n[:,f+1]*w).max(1)
    M=np.array([1,2,4,8,16,24]);ok=np.stack([gap[k]<=th for k in M]+[np.ones(len(a),bool)]);need=np.append(M,99)[ok.argmax(0)]      # 이만큼만 나눠도 변이 표와 맞는다
    for _ in range(60):
        big=np.ones(g.max()+1,int);np.maximum.at(big,g,m[tr]);e=np.choose(np.searchsorted([1,2,4,8,16,24],m[tr]),[gap[k] for k in(1,2,4,8,16,24)]);up=(big[g]>m[tr])&(e>th)
        if not up.any():break
        np.maximum.at(m,tr[up],np.minimum(big[g],need)[up])
    o={}
    for j in np.where(m>1)[0]:o.setdefault(L[j][0],[]).append([int(L[j][1]),int(m[j])])
    return o
if __name__=='__main__':
    if 'split' in sys.argv[2:]:                        # 표(lift.bin)는 그대로 두고, 나눌 세모만 다시 찾는다(split.py로 자르거나 작은 것만 고쳤을 때)
        i=json.load(open(G+'lift.json'));K=i['knots'];X0,Y0,NX,NY=(i[k] for k in('x0','y0','nx','ny'));Y1=Y0+NY-1;D,DW=np.fromfile(G+'lift.bin','<f2').reshape(2,len(K),NY,NX)
    else:D,DW=(d.astype('<f2') for d in build());open(G+'lift.bin','wb').write(D.tobytes()+DW.tobytes())
    jr=JR+[u for n in JR for u in json.load(open(G+n+'.json')).get('units',[])];only=sys.argv[3:] if 'split' in sys.argv[2:3] else [];D=D.astype(float);sp=splits(D,DW.astype(float),only)      # split 뒤에 묶음 이름을 적으면 그 묶음만 다시 찾고 나머지는 옛것을 쓴다
    if only:sp={**{k:v for k,v in i['split'].items() if k.rsplit('_',1)[0] not in only and k not in only},**sp}
    json.dump(dict(jr=jr,x0=X0,y0=Y0,nx=NX,ny=NY,knots=K,split=sp),open(G+'lift.json','w'))
    print(D.shape,len(D.tobytes()),D.min(),D.max(),'마디 사이 가장 큰 눌림',float((np.diff(D.astype(float),axis=0)/np.diff(K)[:,None,None]).min()))
    print('나눌 세모',sum(len(r) for o in sp.values() for r in o.values()),'늘어나는 세모',sum(m*m-1 for o in sp.values() for k,r in o.items() if k!='collision' for _,m in r))
