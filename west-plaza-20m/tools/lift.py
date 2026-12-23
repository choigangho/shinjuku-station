"""높이 맞춤표(game/data/lift.bin, lift.json)를 만든다.
구역들은 "지하광장 바닥 = 0"에서 계단 단 수로 쌓은 높이(지은 높이)로 만들어져, JR과 지하광장이 실제보다 0.4~1.25m 낮다.
구역 파일은 고치지 않고, 게임이 불러올 때 모든 점을 이 표의 값만큼 올리고 내린다(game/world.gd의 lift, surface.gdshader의 vertex).
같은 자리와 같은 높이의 점은 어느 구역이든 똑같이 움직이므로 이음매가 벌어지지 않는다. 표를 지우면 옛 높이로 돌아간다.
실제 높이의 근거: PLATEAU 신주쿠구 2025 지하 모형(지하광장, JR 통로, 지하철 통로)과 도쿄도 점군(JR 승강장). 게이오와 오다큐 지하는 자료가 없어 지하광장과 같은 만큼 올린 추정이다.
쓰는 법: python3 tools/lift.py game/data      구역을 더하거나 바꾼 뒤 다시 돌린다"""
import sys,json,numpy as np
from scipy import ndimage as ni
G=sys.argv[1].rstrip('/')+'/' if __name__=='__main__' else ''
X0,X1,Y0,Y1=-240,260,-350,380                          # 지도 좌표(m), 1m 칸. 밖은 가장자리 값을 그대로 쓴다
K=[-16.2,-11.,-7.,-5.3,-4.2,-2.1,0.,.8,2.,3.,3.6,4.9,5.1,5.9,6.8,9.,10.9,11.6,12.15,14.]      # 지은 높이의 마디. 마디 사이는 곧게 잇고, 양 끝 밖은 0
NX,NY=X1-X0+1,Y1-Y0+1
def d_plaza(x): return np.maximum(1.0+.0042*x,.18)     # 지하광장과 JR 통로(높이 0): 서쪽 +0.18, 광장 +0.4~0.7, JR 통로 +0.8~1.25
def d_metro(x):                                        # 지하철 동서 통로(높이 -2.1): 서쪽 +0.43, 동쪽 끝 -0.58, 산초메 쪽에서 0
    y=np.interp(np.arange(-400,400.),[-400,-75,95,175,400],[.43,.43,-.58,0,0]);return np.interp(x,np.arange(-400,400.),ni.gaussian_filter1d(y,8,mode='nearest'))
def parts():
    for n in ['plaza','keio_b2','jr_north']+json.load(open(G+'zones.json')):
        if n.startswith('z_train'):continue
        J=json.load(open(G+n+'.json'));b=np.memmap(G+n+'.bin','u1','r');yield n,J,b
def raster(tris):                                      # 세모들이 덮는 칸
    from PIL import Image,ImageDraw
    im=Image.new('1',(NX,NY));d=ImageDraw.Draw(im)
    for t in tris:d.polygon([(x-X0,y-Y0) for x,y in t],fill=1,outline=1)
    return np.array(im)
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
    x=np.arange(X0,X1+1)[None,:].repeat(NY,0).astype(float);y=np.arange(Y0,Y1+1)[:,None].repeat(NX,1).astype(float)
    J_,N_,C_,OD,BL=[],[],[],[],[]
    for n,J,b in parts():
        c=J['collision'];v=np.frombuffer(b[c[0]:sum(c)].tobytes(),'<f4').reshape(-1,3,3).astype(float)
        q=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);a=np.linalg.norm(q,axis=1)+1e-12;u=abs(q[:,1])/a;xy=np.stack([v[...,0]-120,200-v[...,2]],-1);lo,hi=v[...,1].min(1),v[...,1].max(1)
        flat=(u>.985)&(a>.02)
        if n.startswith('z_jrp'):J_+=list(xy[flat&(lo>4.8)&(hi<5.4)])
        if n.startswith('z_jrp'):                      # 선로 자갈
            for s in J['surfaces']:
                g=lambda k,t,m:np.frombuffer(b[s[k][0]:sum(s[k])].tobytes(),t).reshape(-1,m)
                p=g('v','<f4',3)[g('i','<i4',3)].astype(float);p=p[(p[...,1].min(1)>3.6)&(p[...,1].max(1)<4.4)&(np.ptp(p[...,1],axis=1)<.05)];p=np.stack([p[...,0]-120,200-p[...,2]],-1);BL+=list(p[(np.ptp(p,axis=1).max(1)>1)&(p[...,1].max(1)<246)])
        if n in('z_odakyu_1f','z_westground','z_eastground','z_ogado'):N_+=list(xy[(u>.68)&(a>.02)&(lo>3.9)&(hi<9.5)])
        if n=='z_odakyu_1f':OD+=list(xy[flat&(lo>4.6)&(hi<5.4)])
        if n in('z_jrsouth','z_southgate','z_terrace','z_busterm3'):C_+=list(xy[flat&(lo>10.9)])
    FL=flights();C_+=[t[:,:2] for f in FL if f[...,2].max()>11 for t in f];J_,N_,C_,OD,BL=map(raster,(J_,N_,C_,OD,BL));N_|=(y>256);N_=ni.binary_closing(np.pad(N_,9),iterations=8)[9:-9,9:-9];N_&=~ni.binary_dilation(J_,iterations=2)|(y>256);PF=J_.copy();J_&=~N_;J_|=BL&~ni.binary_dilation(N_,iterations=5)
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
        v=P*w+S*(1-w);t=m if z<4 else 0
        if z==0:t=np.where((x>=28)&(x<39),s1((.9926*(y-257.6)-.1216*(x-35.9)-3.)/2.),m)      # 계단 위 끝의 바닥은 평평하게
        D[k[z]]=v*(1-t)+M*t
    for z in(-2.1,0.,.8):                              # 북쪽 끝: 내리막 거리에 닿기 전에 0으로
        D[k[z]]*=1-s1((y-(np.where(x<60,318,350) if z<0 else 316))/22)
    for i in range(len(K)):D[i]=ni.gaussian_filter(D[i],1.2,mode='nearest')
    D[0]=0;D[-1]=0;B=D.copy();W=np.zeros_like(D)
    for f in FL:                                       # 계단은 아래 끝과 위 끝이 움직인 만큼을 고르게 나눈다(그대로 두면 천장 높이의 마디에서 꺾인다)
        p=f.reshape(-1,3);lo,hi=p[:,2].min(),p[:,2].max();a,b=p[p[:,2]<lo+.05,:2].mean(0),p[p[:,2]>hi-.05,:2].mean(0);lo=5.1 if 4.7<lo<5.1 else lo;hi=11.6 if 11.6<hi<11.9 or(hi>12.2 and a[1]>0) else hi;da,db=lift(B,*a,lo),lift(B,*b,hi);hi=max(h for h in K if h<=hi+.02) if 5.1<hi<9 and db<.05 else hi;lo=max(lo,K[0])      # 에스컬레이터 발판 밑의 우묵한 곳은 바닥 높이로 본다
        w=s1(1-(e(~raster(list(f[...,:2])))-1.2)/1.)
        if np.hypot(a[0]-65.5,a[1]-139)<4:w=w*s1((139.4-y)/1.)      # 계단 앞 홀의 천장은 그대로
        if abs(a[0]-42)<4 and abs(a[1]-259)<3:w=w*s1(x+.12*(y-258)-38.4)*s1((y-.12*(x-39)-258.6)/1.)      # 동쪽 지상 계단: 바로 옆 마루노우치 쪽 계단의 천장은 건드리지 않는다
        for i,z in enumerate(K):
            if lo+.02<z<hi-.02:
                v=np.interp(z,[lo,3.84,hi],[da,.2,db]) if np.hypot(a[0]-65.5,a[1]-139)<4 else da+(db-da)*(z-lo)/(hi-lo)      # 동쪽 개찰구 바깥 계단은 천장이 낮아 참을 덜 올린다
                g=w>W[i];D[i][g]=(B[i]*(1-w)+v*w)[g];W[i]=np.maximum(W[i],w)
    return D
def lift(D,x,y,z):                                     # 지은 자리 -> 올릴 높이. game/world.gd의 lift와 같은 셈
    x=np.clip(np.asarray(x,float)-X0,0,NX-1-1e-6);y=np.clip(np.asarray(y,float)-Y0,0,NY-1-1e-6);z=np.asarray(z,float);i=x.astype(int);j=y.astype(int);a=x-i;b=y-j
    kk=np.clip(np.searchsorted(K,z,side='right')-1,0,len(K)-2);t=np.clip((z-np.array(K)[kk])/np.diff(K)[kk],0,1)
    f=lambda k:(D[k,j,i]*(1-a)+D[k,j,i+1]*a)*(1-b)+(D[k,j+1,i]*(1-a)+D[k,j+1,i+1]*a)*b
    return f(kk)*(1-t)+f(kk+1)*t
def splits(D):                                         # 큰 세모가 표의 굽은 곳에 걸치면 옆의 잘게 나뉜 면과 어긋난다. 어긋남이 3cm를 넘는 세모와, 한 변을 몇으로 나눌지
    out={};names=[(n,J,b) for n,J,b in parts()]
    for n in json.load(open(G+'zones.json')):
        if n.startswith('z_train'):names.append((n,json.load(open(G+n+'.json')),np.memmap(G+n+'.bin','u1','r')))
    for n,J,b in names:
        o={};c=J['collision'];A=[('collision',np.frombuffer(b[c[0]:sum(c)].tobytes(),'<f4').reshape(-1,3,3))]
        for i,s in enumerate(J['surfaces']):A.append((str(i),np.frombuffer(b[s['v'][0]:sum(s['v'])].tobytes(),'<f4').reshape(-1,3)[np.frombuffer(b[s['i'][0]:sum(s['i'])].tobytes(),'<i4').reshape(-1,3)]))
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
                ix=ix[err(t[ix],1)>lim]
                for m in M:
                    if not len(ix):break
                    ok=err(t[ix],m)<lim if m<M[-1] else np.ones(len(ix),bool);r+=[[int(i),m] for i in ix[ok]];ix=ix[~ok]
            if r:o[k]=sorted(r)
        if o:out[n]=o
    return out
if __name__=='__main__':
    D=build().astype('<f2');open(G+'lift.bin','wb').write(D.tobytes());D=D.astype(float);sp=splits(D);json.dump(dict(x0=X0,y0=Y0,nx=NX,ny=NY,knots=K,split=sp),open(G+'lift.json','w'))
    print(D.shape,len(D.tobytes()),D.min(),D.max(),'마디 사이 가장 큰 눌림',float((np.diff(D.astype(float),axis=0)/np.diff(K)[:,None,None]).min()))
    print('나눌 세모',sum(len(r) for o in sp.values() for r in o.values()),'늘어나는 세모',sum(m*m-1 for o in sp.values() for k,r in o.items() if k!='collision' for _,m in r))
