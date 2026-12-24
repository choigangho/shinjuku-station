# 서쪽 출구 북쪽 길과 큰길의 바닥. zone.py에서 exec로 읽는다(zoy_ground.py 다음). ground()를 감싸서 이 자리 안에서는 새 재질을 쓰고, 찻길은 보도보다 낮게 놓는다
# 보도 턱의 높이 11cm는 거리 사진을 보고 어림한 값(추정). 충돌 바닥은 그대로 두어 걷는 높이는 바뀌지 않는다
N45=box(-190.,302.,-92.,482.);SOUTHY=Polygon([(-104.9,302.),(-60.,302.),(-60.,345.5),(-104.9,345.5)])
XP=[(-129.8,425.6),(-111.,446.6),(-119.8,346.6),(-136.8,346.6),(-108.6,340.4),(-119.4,335.2),(-131.,346.),(-109.6,346.),(-128.4,335.2),(-110.4,335.2),(-118.8,426.8),(-140.6,424.4)]             # 턱을 낮춘 건널목 끝
def _dz(x,y):
    r=np.clip((-96.-x)/12.,0,1)*np.clip((y-306.)/12.,0,1)
    for a,b in XP[6:]:r=r*np.clip((np.hypot(x-a,y-b)-2.)/4.5,.22,1)
    return -.11*r
_dg=np.array([[float(_dz(x,y)) for y in YG] for x in XG])
def dzr(x,y):
    a=np.clip((np.asarray(x,float)-XG[0])/4.,0,len(XG)-1.001);b=np.clip((np.asarray(y,float)-YG[0])/4.,0,len(YG)-1.001);return Ground.bi(_dg,a,b)
Fr=lambda x,y:Fz(x,y)+dzr(x,y)                                               # 찻길 면의 높이
RM=dict(zg_asph=('zna_rda',6.,1),zkb_busl=('zna_rdr',6.,1),zkb_slab=('zna_slb',4.8,1),zg_line=('zna_lin',2.,1),zg_yline=('zna_liy',2.,1),zkb_pave=('zna_pav',2.4,0),zg_kerb=('zna_krb',3.6,0),zog_mix=('zna_plz',4.8,0))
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
