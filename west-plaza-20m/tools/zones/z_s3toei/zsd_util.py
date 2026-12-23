# 도에이 신주쿠산초메 두 구역이 함께 쓰는 도구. zsc_util.py 위에 휜 좌표를 얹는다
# 좌표 T(u,v,h): u는 승강장 가운데 선을 따라 동쪽, v는 왼쪽(북). 가운데 선은 2017-03 사진 아홉 곳에서 잰 승강장 가운데를 지나는 원호(R 약 559m)로 맞춤(계산, 어긋남 평균 .5m)
exec(open(os.path.join(ZDIR,'../z_sanchome/zsc_util.py')).read())
ZD=_tx('zsd_tex',os.path.join(ZDIR,'../z_s3toei/tex.py')).ZD
_tu=np.arange(-60,280,.1);_ta=.557061805-.0017897495*(_tu-100);_tc=np.c_[np.cumsum(np.cos(_ta)),np.cumsum(np.sin(_ta))]*.1;_tc=_tc-_tc[600]+np.array([455.262749,81.1307373])
FR='T'                                                                                       # 'S'로 바꾸면 마루노우치선 구역의 곧은 좌표
def MP(u,v):
    u,v=np.asarray(u,float),np.asarray(v,float)
    if FR=='S':return O0+u[...,None]*SE_+v[...,None]*SN_
    a=np.interp(u,_tu,_ta);return np.stack([np.interp(u,_tu,_tc[:,0])-np.sin(a)*v,np.interp(u,_tu,_tc[:,1])+np.cos(a)*v],-1)
def ctr(u):return MP(u,0.),(A0 if FR=='S' else float(np.interp(u,_tu,_ta)))
def W3(u,v,h):return np.array([*MP(u,v),ZP+h])
def Winv(x,y):
    if FR=='S':d=np.array([x,y])-O0;return float(d@SE_),float(d@SN_)
    i=np.argmin((_tc[:,0]-x)**2+(_tc[:,1]-y)**2);d=np.array([x,y])-_tc[i];a=_ta[i];return float(_tu[i]+d@[np.cos(a),np.sin(a)]),float(d@[-np.sin(a),np.cos(a)])
def wmap(g):
    f=lambda r:MP(*np.array(r.coords).T);return unary_union([Polygon(f(p.exterior),[f(r) for r in p.interiors]) for p in polys(g.segmentize(2.))])
def rf(mat,poly,h,up,res,uvm,collide=False,cu=12.,cv=9.,off=(0.,0.)):
    N=np.array([0,0,1. if up else -1.])
    for p in polys(poly):
        x0,y0,x1,y1=p.bounds
        for i in range(int(np.floor(x0/cu)),int(np.floor(x1/cu))+1):
            for j in range(int(np.floor(y0/cv)),int(np.floor(y1/cv))+1):
                for c in polys(p.intersection(box(i*cu,j*cv,(i+1)*cu,(j+1)*cv))):
                    if c.area<.002:continue
                    c=c.segmentize(3.) if FR=='T' else c;a0,b0,a1,b1=c.buffer(.05).bounds;w,k=max(2,int((a1-a0)/res)+1),max(2,int((b1-b0)/res)+1);g,q=np.meshgrid(np.linspace(a0,a1,w),np.linspace(b0,b1,k))
                    ch=B.chart(np.dstack([MP(g,q),np.full(g.shape,ZP+h)])+N*.003,np.broadcast_to(N,g.shape+(3,)));v,f=tri(c);V=np.c_[MP(v[:,0],v[:,1]),np.full(len(v),ZP+h)];t=(v-off)/uvm
                    B.addfix(mat,V,np.broadcast_to(N,V.shape),t if up else t*[1,-1],f,B.cuv(ch,(v[:,0]-a0)/(a1-a0),(v[:,1]-b0)/(b1-b0)),collide)
def tline(L,area,st=.3):
    for a,b in zip(L,L[1:]):
        a,b=np.array(a,float),np.array(b,float);k=np.hypot(*(b-a));d=(b-a)/k
        for i in range(max(1,int(round(k/st)))):
            c=a+d*(.15+i*st)
            if not area.contains(Point(c)):continue
            A=ctr(c[0])[1];e=np.array([np.cos(A),np.sin(A)]);m=np.array([-e[1],e[0]]);wd=e*d[0]+m*d[1];wm=np.array([-wd[1],wd[0]]);p=wp(*c);B.box('ktac',(*p,ZP),wd*.148,wm*.148,.004,uvm=.6)
            for q in range(4):B.quad('ktac',(*(p+wm*(-.1125+.075*q)-wd*.135-wm*.012),ZP+.0085),(*(wd*.27),0),(*(wm*.024),0),uvm=.6)
def zt(F,x,z,w,h,k,lit=True,fr='msteel',th=.04,y=0.):
    if fr:F.box(fr,x-w/2-.03,x+w/2+.03,y-th,y,z-.03,z+h+.03,'xXyzZ')
    F.quad('zsd_atlit' if lit else 'zsd_at',(x-w/2,y-(th if fr else 0)-.004,z),(w,0,0),(0,0,h),uv=ZD[k],sub=(max(1,int(w/.6)),max(1,int(h/.6))))
def zth(u,v,f,w,k1,k2,z,top,h=None,dark='zsd_dark'):
    F=wfrm(u,v,f);t=ZD[k1];h=h or w*(t[3]-t[1])*1024/((t[2]-t[0])*4096);F.box(dark,-w/2-.02,w/2+.02,-.06,.06,z-.02,z+h+.02,'xXyYzZ');F.quad('zsd_atlit',(-w/2,-.064,z),(w,0,0),(0,0,h),uv=t,sub=(4,1));F.quad('zsd_atlit',(w/2,.064,z),(-w,0,0),(0,0,h),uv=ZD[k2],sub=(4,1))
    for x in(-w*.36,w*.36):F.box('blackm',x-.015,x+.015,-.015,.015,z+h+.02,top,'xXyY')
def bwall(p,q,h,mat='zsd_brick',uvm=1.,base='blackm',bh=.18,h0=0.,col=True):
    wedge(p,q,h0,h,mat,uvm=uvm,col=col)
    if bh:wedge(p,q,h0,h0+bh,base,res=None,col=False,out=.012)
def pcol(u,v,r,h,mat='zsd_terr',base='blackm',sq=False,key=True):
    """기둥. sq: 네모(r은 반쪽 폭)"""
    p=wp(u,v)
    if sq:
        A=ctr(u)[1];e=np.array([np.cos(A),np.sin(A)])*r;n=np.array([-e[1],e[0]]);B.box(mat,(*p,ZP+.16),e,n,h-.16,res=.12,uvm=1.);B.box(base,(*p,ZP),e*1.02,n*1.02,.16,res=None);B.box('steel',(*p,ZP),e,n,2.2,collide=True) if 0 else None
        c=[p-e-n,p+e-n,p+e+n,p-e+n];[B.col.append(np.array([[[*a,ZP],[*b,ZP],[*b,ZP+h]],[[*a,ZP],[*b,ZP+h],[*a,ZP+h]]])) for a,b in zip(c,c[1:]+c[:1])];SOLIDZ.append(np.array(c))
    else:
        B.lathe(mat,*p,[(r,ZP+.16),(r,ZP+h)],32,res=.10,uvm=1.);B.lathe(base,*p,[(r+.008,ZP),(r+.008,ZP+.16)],32);t=np.linspace(0,2*np.pi,17);c=np.c_[p[0]+r*np.cos(t),p[1]+r*np.sin(t)]
        [B.col.append(np.array([[[*a,ZP],[*b,ZP],[*b,ZP+h]],[[*a,ZP],[*b,ZP+h],[*a,ZP+h]]])) for a,b in zip(c,c[1:])]
        if key:KCOLS.append((*p,r,ZP))
    CL.append((u,v,r*(1.42 if sq else 1.)))
CL=[]
def tubesT(u0,u1,v,st=5.2,L=4.4):
    """등: u를 따라 놓은 두 줄 형광등"""
    for u in np.arange(u0,u1-L+.1,st):mlight(wp(u,v),wp(u+L,v))
def fill(us,vs,area,om=3,h1=1.5):
    """보정: 관은 아래로만 비추므로 천장(9)과 벽(1)으로 가는 빛을 더한다"""
    for i,u in enumerate(us):
        for j,v in enumerate(vs):
            if area.contains(Point(u,v)):
                p=W3(u,v,0);LAMPS.append((p[0],p[1],ZP+.5,9))
                if om and (i+j)%om==0:LAMPS.append((p[0],p[1],ZP+h1,1))
def fence(p,q,h=1.05,mat='steel'):
    """스테인리스 살 난간"""
    F,L=frame_(p,q);wcol(tuple(p),tuple(q),0,1.3)
    for z,t in((.08,.05),(h-.05,.05)):F.box(mat,-L/2,L/2,-.025,.025,z,z+t,'yYzZ',res=None)
    for x in np.linspace(-L/2+.03,L/2-.03,max(2,int(L/1.3)+1)):F.box(mat,x-.03,x+.03,-.03,.03,0,h,'xXyYZ')
    for x in np.arange(-L/2+.14,L/2-.05,.13):F.box(mat,x-.009,x+.009,-.009,.009,.12,h-.05,'xXyY')
# 두 층을 잇는 자리: 계단 18단씩 셋(단 .165 x .30)과 사이 계단참 둘(1.5m). 단 수는 추정
ZT,ZTU=-15.63,-6.72;SR,ST=.165,.30;NF,NL=18,1.5;RUN=3*NF*ST+2*NL;DROP=3*NF*SR
def syz(y):
    """앞으로 y만큼 간 자리의 계단 높이(위 끝 0)"""
    f=NF*ST;k=min(2,int(y//(f+NL)));r=min(f,y-k*(f+NL));return -(k*NF+r/ST)*SR
SPT=[(0,0),(NF*ST,-NF*SR),(NF*ST+NL,-NF*SR),(2*NF*ST+NL,-2*NF*SR),(2*NF*ST+2*NL,-2*NF*SR),(RUN,-DROP)]
# 계단 칸 둘: (위 끝 u, 내려가는 쪽, 칸의 v 범위, 계단의 v 범위, 에스컬레이터 가운데 v 둘, 위층 구멍의 끝 u)
PITE=(97.5,1,(-2.9,2.5),(-2.75,-.95),(1.65,.05),109.5);PITW=(76.5,-1,(-2.9,2.5),(.55,2.35),(-2.05,-.45),65.3)
