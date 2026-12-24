# 골목 바닥의 촘촘한 빛 그림과, 골목 쪽 둑 벽·골함석 울타리. zone.py에서 exec로 읽는다
DG=(-124.17,-104.17,-68.17,331.83,431.83);DR=.055                             # 골목 둘레만 5.5cm 간격(나머지 땅은 25cm). 칸은 땅 높이 격자(4m)에 맞춤
def dense_chart(x0,x1):
    y0,y1=DG[3:];w,h=int((y1-y0)/DR)+1,int((x1-x0)/DR)+1;Y,X=np.meshgrid(np.linspace(y0,y1,w),np.linspace(x0,x1,h));e=.3;gx=(Fz(X+e,Y)-Fz(X-e,Y))/2/e;gy=(Fz(X,Y+e)-Fz(X,Y-e))/2/e;n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return B.chart(np.stack([X,Y,Fz(X,Y)+.012],-1),n)
DCH=[(a,b,dense_chart(a,b)) for a,b in((DG[0],DG[1]),(DG[1],DG[2]))]
FINE=((-134,-98,324,354),(-146,-90,416,460))                                  # 땅이 비틀린 칸에서 흰 줄이 아스팔트에 묻히지 않게
def ground(mat,poly,uvm,dz=0.,col=False,rot=0.):
    """땅 높이를 따라가는 바닥. 골목 둘레는 촘촘한 빛 그림을 씀"""
    c,s=np.cos(rot),np.sin(rot);x0,y0,x1,y1=GB
    for p in polys(poly.intersection(box(*GB))):
        a,b,e,d=p.bounds
        for i in range(int(np.floor((a+.17)/4)),int(np.ceil((e+.17)/4))):
            for j in range(int(np.floor((b+.17)/4)),int(np.ceil((d+.17)/4))):
                X0,Y0=i*4-.17,j*4-.17;D_=next((q for q in DCH if q[0]-.01<X0 and X0+4<q[1]+.01 and DG[3]-.01<Y0 and Y0+4<DG[4]+.01),None)
                m=4 if mat in('zg_asph','zg_line') and any(u0<=X0<u1 and v0<=Y0<v1 for u0,u1,v0,v1 in FINE) else 1      # 건널목 둘레의 찻길은 1m로 더 나눔
                for q in (q for k in range(m*m) for q in polys(p.intersection(box(X0+k%m*4/m,Y0+k//m*4/m,X0+(k%m+1)*4/m,Y0+(k//m+1)*4/m)))):
                    v,f=tri(orient(q));V=np.c_[v,Fz(v[:,0],v[:,1])+dz];LM=B.cuv(D_[2],(v[:,1]-DG[3])/(DG[4]-DG[3]),(v[:,0]-D_[0])/(D_[1]-D_[0])) if D_ else B.cuv(GCH,(v[:,0]-x0)/(x1-x0),(v[:,1]-y0)/(y1-y0));B.addfix(mat,V,np.tile([0,0,1.],(len(V),1)),np.c_[(v[:,0]*c+v[:,1]*s)/uvm,-(v[:,1]*c-v[:,0]*s)/uvm],f,LM,col)
def bankgap(a,b):
    """보행 굴 입구가 있는 구간(벽을 따라 u0, u1)"""
    l=np.hypot(*(b-a));x=LineString([a,b]).intersection(LineString([(-90,TY(-90)),(20,TY(20))]))
    if x.is_empty or abs(x.x+64.2)>6:return None
    u=np.hypot(x.x-a[0],x.y-a[1]);return max(0,u-1.25),min(l,u+1.25)
def bankwall(P,top,zdoor):
    """골목 쪽 콘크리트 둑 벽. 그림의 위 끝이 벽 위 끝에 오게 놓아 물때가 위에서 흐름. 버팀 기둥과 갓돌"""
    P=[np.array(q,float) for q in P[::-1]];S_=0.
    for a,b in zip(P,P[1:]):
        F=Face(a,b);w=bankgap(a,b);cu=[(0,F.L,None)] if not w else [(0,w[0],None),(w[0],w[1],zdoor),(w[1],F.L,None)]
        for u0,u1,zd in cu:
            for p,q in seg((u0,0),(u1,0),4.) if u1-u0>.02 else ():
                A_,B_=F.p(p[0],0,0)[:2],F.p(q[0],0,0)[:2];z=[zd or float(Fz(*A_))-.4,zd or float(Fz(*B_))-.4];s=S_;P4('zoy_emb',[(*A_,z[0]),(*B_,z[1]),(*B_,top),(*A_,top)],.06,uv=[((s+p[0])/8,(top-z[0])/5.6),((s+q[0])/8,(top-z[1])/5.6),((s+q[0])/8,.002),((s+p[0])/8,.002)])
        S_+=F.L;L=loc(F,0,0,0);cube(L,'con',0,F.L,-.05,.07,top-.10,top+.02,.012)
        for u in np.arange(1.2,F.L-.3,3.2):
            if w and w[0]-.4<u<w[1]+.4:continue
            z=float(Fz(*F.p(u,.1,0)[:2]));wq('zg_conc',F,u-.13,u+.13,z-.2,top-.10,.10);[ws('zg_conc',F,u+s*.13,0,.10,z-.2,top-.10,s) for s in(-1,1)]
            if z<top-1.6:pipe(bend([F.p(u+.34,.005,top-1.0),F.p(u+.34,.06,top-1.0),F.p(u+.34,.06,z+.12),F.p(u+.34,.13,z+.05)]),.030,8,'gry');[cube(loc(F,u+.34,0,zz),'gry',-.045,.045,0,.095,-.012,.012,.002) for zz in(top-1.3,(z+top-1.)/2)]
def bankfence(P,top):
    """둑 위의 골함석 울타리: 실제로 골이 진 판, 가로대, 기둥"""
    for a,b in zip(P,P[1:]):
        F=Face(np.array(b,float),np.array(a,float));n=max(2,int(F.L/.076*5));u=np.linspace(0,F.L,n+1);ph=u/.076*2*np.pi;o=.085+.011*np.sin(ph);dn=.011*2*np.pi/.076*np.cos(ph);N=np.stack([F.n[0]-F.d[0]*dn,F.n[1]-F.d[1]*dn,0*u],-1);N/=np.linalg.norm(N,axis=1,keepdims=True)
        V=[];U=[];Z=(top-.02,top+1.15)
        for z in Z:V.append(np.c_[F.a[0]+F.d[0]*u+F.n[0]*o,F.a[1]+F.d[1]*u+F.n[1]*o,np.full_like(u,z)]);U.append(np.c_[(u+shift(F))/1.6,np.full_like(u,-z/1.6)])
        w=n+1;T=[f for k in range(n) for f in([k,k+1,k+w+1],[k,k+w+1,k+w])];h,wc=21,max(2,int(F.L/.07)+1);X,Y=np.meshgrid(np.linspace(.004,F.L-.004,wc),np.linspace(top+.03,top+1.13,h));ch=B.chart(np.stack([F.a[0]+F.d[0]*X+F.n[0]*.12,F.a[1]+F.d[1]*X+F.n[1]*.12,Y],-1),np.broadcast_to(np.r_[F.n,0],(h,wc,3)));LM=np.concatenate([B.cuv(ch,u/F.L,np.full_like(u,q)) for q in(0,1)]);B.addfix('zoy_tin',np.concatenate(V),np.tile(N,(2,1)),np.concatenate(U),T,LM);G=Face(F.b,F.a);G.q('zoy_tin',0,G.L,top,top+1.15,-.07,uvm=1.6)
        L=loc(F,0,0,0);cube(L,'gry',0,F.L,.05,.125,top+1.14,top+1.18,.006)
        for z in(top+.22,top+.90):
            for v in np.arange(.1,F.L,.76):rev(Loc(F.p(v,.098,z),(*F.d,0),(0,0,1.),(*F.n,0)),[(.010,0),(.007,.005),(.001,.006)],'rust',5)
