# 서쪽 출구 북쪽 길과 큰길의 바닥. zone.py에서 exec로 읽는다(zoy_ground.py 다음). ground()를 감싸서 이 자리 안에서는 새 재질을 쓰고, 찻길은 보도보다 낮게 놓는다
# 보도 턱의 높이 11cm는 거리 사진을 보고 어림한 값(추정). 충돌 바닥은 그대로 두어 걷는 높이는 바뀌지 않는다
N6G=unary_union([box(-92.,302.,3.83,482.),box(3.82,302.,14.3,350.),Polygon([(3.82,349.9),(5.3,349.9),(3.82,353.9)])]);N45=unary_union([box(-190.,302.,-92.,482.),N6G]).buffer(0);SOUTHY=Polygon([(-104.9,302.),(-60.,302.),(-60.,345.5),(-104.9,345.5)])
XP=[(-129.8,425.6),(-111.,446.6),(-119.8,346.6),(-136.8,346.6),(-108.6,340.4),(-119.4,335.2),(-131.,346.),(-109.6,346.),(-128.4,335.2),(-110.4,335.2),(-118.8,426.8),(-140.6,424.4),(-32.4,406.),(-13.2,406.4),(11.6,331.6),(5.6,313.6)]             # 턱을 낮춘 건널목 끝
def _dz(x,y):
    r=np.clip((-96.-x)/12.,0,1)*np.clip((y-306.)/12.,0,1)
    if x>-60:r=np.clip((x+39.)/9.,0,1)*np.clip((3.83-x)/10. if y>350 else (11.83-x)/8.,0,1)*np.clip((y-304.)/8.,0,1)*np.clip((478.-y)/8.,0,1)      # 굴다리 동쪽: 다리 밑과 이웃 구역 쪽으로 갈수록 턱을 없앰
    for a,b in XP[6:]:r=r*np.clip((np.hypot(x-a,y-b)-2.)/4.5,.22,1)
    return -.11*r
_dg=np.array([[float(_dz(x,y)) for y in YG] for x in XG])
def dzr(x,y):
    a=np.clip((np.asarray(x,float)-XG[0])/4.,0,len(XG)-1.001);b=np.clip((np.asarray(y,float)-YG[0])/4.,0,len(YG)-1.001);return Ground.bi(_dg,a,b)
Fr=lambda x,y:Fz(x,y)+dzr(x,y)                                               # 찻길 면의 높이
RM=dict(zg_asph=('zna_rda',6.,1),zkb_busl=('zna_rdr',6.,1),zkb_slab=('zna_slb',4.8,1),zg_line=('zna_lin',2.,1),zg_yline=('zna_liy',2.,1),zkb_pave=('zna_pav',2.4,0),zg_kerb=('zna_krb',3.6,0),zog_mix=('zna_plz',4.8,0),n6brk=('zn6_brk',2.4,0))
_gd=ground
def ground(mat,poly,uvm,dz=0.,col=False,rot=0.):
    if mat not in RM or col:return _gd(mat,poly,uvm,dz,col,rot)
    R=N45 if mat!='zog_mix' else N45.union(SOUTHY);A=poly.intersection(R);_gd(mat,poly.difference(R),uvm,dz,col,rot);n,um,low=RM[mat];x0,y0,x1,y1=GB;c,s=cos(rot),sin(rot);line=mat in('zg_line','zg_yline')
    for p in polys(A):
        a,b,e,d=p.bounds;m=2 if low else 1
        for i in range(int(np.floor((a+.17)/4)),int(np.ceil((e+.17)/4))):
            for j in range(int(np.floor((b+.17)/4)),int(np.ceil((d+.17)/4))):
                X0,Y0=i*4-.17,j*4-.17;C=box(X0,Y0,X0+4,Y0+4)
                if not p.intersects(C):continue
                D_=next((q for q in DCH if q[0]-.01<X0 and X0+4<q[1]+.01 and DG[3]-.01<Y0 and Y0+4<DG[4]+.01),None)
                for q in (q for k in range(m*m) for q in polys(p.intersection(box(X0+k%m*4/m,Y0+k//m*4/m,X0+(k%m+1)*4/m,Y0+(k//m+1)*4/m)))):
                    v,f=tri(orient(q));V=np.c_[v,(Fr if low else Fz)(v[:,0],v[:,1])+dz];LM=B.cuv(D_[2],(v[:,1]-DG[3])/(DG[4]-DG[3]),(v[:,0]-D_[0])/(D_[1]-D_[0])) if D_ else B.cuv(GCH,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0));B.addfix(n,V,np.tile([0,0,1.],(len(V),1)),np.c_[(v[:,0]*c+v[:,1]*s)/um,-(v[:,1]*c-v[:,0]*s)/um],f,LM,False)
def kerbface(P,S):
    """보도 턱의 옆면. S는 보도 쪽 넓이. 1m짜리 돌이 이어진 줄눈"""
    L=LineString(P);n=max(1,int(L.length/1.));Q=[np.array(L.interpolate(i/n,True).coords[0]) for i in range(n+1)]
    for a,b in zip(Q,Q[1:]):
        m=(a+b)/2;d=(b-a)/np.hypot(*(b-a));k=np.array([d[1],-d[0]])
        if S.contains(Point(m+k*.12)):a,b=b,a;k=-k
        if not N45.contains(Point(m)) or max(-dzr(*a),-dzr(*b))<.01:continue
        P4('zna_krb',[(*a,float(Fr(*a))-.02),(*b,float(Fr(*b))-.02),(*b,float(Fz(*b))),(*a,float(Fz(*a)))],.15,uv=[(0,.05),(.28,.05),(.28,0),(0,0)])
        G=Face(a,b);P4(AT,[G.p(.0,.003,float(Fr(*a))),G.p(.012,.003,float(Fr(*a))),G.p(.012,.003,float(Fz(*a))),G.p(.0,.003,float(Fz(*a)))],None,uv=[uc('tar')]*4)

def lane6(P,off,w,s0=0.):
    """버스 차로: 선을 따라 결이 이어지는 붉은 포장. 그린 자리(넓이)를 돌려줌. off는 선에서 차도 쪽으로 떨어진 거리(왼쪽이 +)"""
    L=LineString(P);sg=1 if off>=0 else -1;n=max(2,int(L.length/2.));Q=[np.array(L.interpolate(i/n,True).coords[0]) for i in range(n+1)];N=[]
    for i in range(n+1):d=Q[min(i+1,n)]-Q[max(i-1,0)];d/=np.hypot(*d);N.append(np.array([-d[1],d[0]])*sg)
    A=[];x0,y0,x1,y1=GB;s=s0
    for i in range(n):
        a,b=Q[i]+N[i]*abs(off),Q[i+1]+N[i+1]*abs(off);c,e=Q[i+1]+N[i+1]*(abs(off)+w),Q[i]+N[i]*(abs(off)+w);p=Polygon([a,b,c,e]).buffer(0).intersection(road6)
        l=np.hypot(*(b-a));m=((a+b)-(c+e))/2;dn=-(N[i]+N[i+1])/2;dd=(b-a)/l
        if p.area>1e-3:
            A.append(p);X0,Y0,X1,Y1=p.bounds
            for ii in range(int(np.floor((X0+.17)/4)),int(np.ceil((X1+.17)/4))):
                for jj in range(int(np.floor((Y0+.17)/4)),int(np.ceil((Y1+.17)/4))):
                    for q in polys(p.intersection(box(ii*4-.17,jj*4-.17,ii*4+3.83,jj*4+3.83))):v,f=tri(orient(q));V=np.c_[v,Fr(v[:,0],v[:,1])];r=v-a;B.addfix('zn6_red',V,np.tile([0,0,1.],(len(V),1)),np.c_[-(r@dn)/4.,(s+r@dd)/4.],f,B.cuv(GCH,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0)),False)
        s+=l
    return unary_union(A).buffer(.001) if A else Polygon()
