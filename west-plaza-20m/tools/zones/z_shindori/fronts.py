# ---------- 건물 앞면. Face(a,b)는 a에서 b로 갈 때 오른쪽이 길
OWN=[]                                                                       # 직접 만든 앞면의 자리(PLATEAU 벽을 뺄 곳)
def path_faces(P,own=True):
    P=[np.array(p,float) for p in P];r=[Face(a,b) for a,b in zip(P,P[1:]) if np.hypot(*(b-a))>.02]
    if own:OWN.append(LineString(P))
    return r
def arcfit(a,c,b,n=6):
    """a에서 b까지 c를 당김점으로 하는 부드러운 모서리"""
    a,b,c=[np.array(q,float) for q in(a,b,c)];return [tuple(a*(1-t)**2+c*2*t*(1-t)+b*t*t) for t in np.linspace(0,1,n+1)]
def panes(F,u0,u1,z0,z1,n,o,mix=(.55,.25,.12,.08),gm=('zdo_gl0','zdo_gl1'),gap=.05):
    """창유리 한 줄. mix: 어두운 유리, 밝은 유리, 블라인드, 불 켜진 방"""
    w=(u1-u0)/n
    for i in range(n):
        k=rg.choice(4,p=mix);a,b=u0+i*w+gap,u0+(i+1)*w-gap
        if b-a<.05:continue
        if k==3:F.q('zdo_in',a,b,z0+gap,z1-gap,o,uv=AO['w%d'%rg.integers(6)],sub=(1,1))
        else:F.q((gm[0],gm[1],'zdo_bl')[k],a,b,z0+gap,z1-gap,o,sub=(1,1))
        if k==2 and rg.random()<.5:F.q(gm[0],a,b,z0+gap,z0+(z1-z0)*rg.uniform(.3,.6),o+.012,sub=(1,1))
def gridf(F,u0,u1,z0,z1,nx,nz,pw,sh,d,wall,mix=(.55,.25,.12,.08),gm=('zdo_gl0','zdo_gl1'),res=.4,uvm=2.,wmul=1,mull='zdo_dkm',topz=None,sill=None):
    """층마다 띠벽, 칸마다 기둥이 있고 창이 d만큼 들어간 벽. topz까지 윗벽"""
    L=u1-u0;fh=(z1-z0)/nz;F.q('zdo_dkm',u0,u1,z0,z1,-d-.03,sub=(1,1))
    for j in range(nz):
        a=z0+j*fh;F.q(wall,u0,u1,a,a+sh,0,res=res,uvm=uvm);F.h(sill or wall,u0,u1,-d,0,a+sh);F.h(wall,u0,u1,-d,0,a,True)
        w=L/nx
        for i in range(nx):
            panes(F,u0+i*w+pw/2,u0+(i+1)*w-pw/2,a+sh,a+fh,wmul,-d,mix,gm)
            for k in range(1,wmul):x=u0+i*w+pw/2+(w-pw)*k/wmul;F.box(mull,x-.03,x+.03,-d,-d+.07,a+sh,a+fh,'flr')
    if pw>.02:
        for i in range(nx+1):x=u0+L*i/nx;a,b=max(u0,x-pw/2),min(u1,x+pw/2);F.q(wall,a,b,z0,z1,.004,res=res,uvm=uvm);[P4(wall,[F.p(v,o0,z0),F.p(v,o1,z0),F.p(v,o1,z1),F.p(v,o0,z1)],res,(uvm,uvm)) for v,o0,o1 in((a,-d,.004),(b,.004,-d))]
    if topz and topz>z1+.01:F.q(wall,u0,u1,z1,topz,0,res=res,uvm=uvm);F.h(wall,u0,u1,-d,0,z1,True);F.h(wall,u0,u1,-.5,0,topz)
def curtain(F,u0,u1,z0,z1,nx,nz,gm=('zdo_glb','zdo_glb2'),mull='zdo_grey',mix=(.62,.30,.04,.04),d=.05,sp=0.,spm='zdo_dkm',mw=.05,ge=0.):
    """유리 장막벽: 얇은 살"""
    w,h=(u1-u0)/nx,(z1-z0)/nz;F.q('zdo_dkm',u0,u1,z0,z1,-.03,sub=(1,1))
    for j in range(nz):
        a=z0+j*h;panes(F,u0,u1,a+sp,a+h,nx,0.,mix,gm,max(ge,mw/2+.02))
        if sp:F.q(spm,u0,u1,a,a+sp,.004)
        F.box(mull,u0,u1,0,d,a-mw/2,a+mw/2,'ftb')
    for i in range(nx+1):x=u0+i*w;F.box(mull,max(u0,x-mw/2),min(u1,x+mw/2),0,d+.01,z0,z1,'flr')
def fins(F,u0,u1,z0,z1,step,dep,w,mat,o=0.):
    n=max(1,int(round((u1-u0)/step)))
    for i in range(n+1):x=u0+(u1-u0)*i/n;F.box(mat,x-w/2,x+w/2,o,o+dep,z0,z1,'flrtb')
def cap(F,z,h=.5,mat='zdo_white',o=.1,dep=.6):F.box(mat,-.02,F.L+.02,-dep,o,z-h,z,'fkbt',.4,2.)

def shop(F,u0,u1,h,kind='s',i=0,g=None,D=2.4,frame='zdo_dkm',floor='zg_hall',side_='zg_cream'):
    """1층 가게 한 칸(u0~u1), 높이 h까지. s 트인 가게, w 진열창, g 유리문, d 셔터, l 어두운 로비, p 벽과 포스터"""
    m=(u0+u1)/2;g=gz(F,m) if g is None else g;w=u1-u0;z1=g+h;zf=g+(.45 if kind=='w' else .015);F.q(frame,u0,u1,g-.5,zf,-.0,sub=(1,1)) if kind=='w' else None
    if kind=='d':F.q('zg_shut',u0+.06,u1-.06,g-.1,z1-.25,-.10,res=.2,uvm=1.9);F.box(frame,u0,u1,-.14,.0,z1-.25,z1,'fb');[F.box(frame,a,b,-.14,.0,g-.2,z1,'flr') for a,b in((u0,u0+.08),(u1-.08,u1))];return
    if kind=='p':F.q('zdo_wpan',u0,u1,g-.4,z1,0.,res=.25,uvm=2.4);[F.pan('p%d'%((i+j)%12),u0+w*(j+.5)/max(1,int(w/2.2)),1.2,1.68,g+.8,lit=True) for j in range(max(1,int(w/2.2)))];return
    wall_=side_ if kind!='l' else 'zdo_blk'
    F.h(floor,u0,u1,-D,0,zf,res=.2,uvm=2.4);F.h('zg_cream' if kind!='l' else 'zdo_grey',u0,u1,-D,0,z1,True,res=.25);F.q(wall_,u0,u1,zf,z1,-D-.01,res=.3)
    for s,v in((1,u0),(-1,u1)):Q=[F.p(v,0,zf),F.p(v,-D,zf),F.p(v,-D,z1),F.p(v,0,z1)];P4(wall_,Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],.25)
    hb=min(2.7,h-.5);n=max(1,int(round(w/2.6)));b=w/n
    for j in range(n):
        c=u0+b*(j+.5)
        if kind!='l':q=GU['g_'+KGK[(i*5+j//2)%len(KGK)]];F.q('zsn_atlit',c-b/2+.06,c+b/2-.06,zf,zf+hb,-D+.02,uv=q,sub=(2,2))
        for o in((-.7,-1.7) if D>2 else (-.6,)):F.box('zg_glow',c-.45,c+.45,o-.06,o+.06,z1-.04,z1-.005,'bflrk');LAMPS.append((*F.p(c,o,0)[:2],z1-.12,8))
        if kind in 'swg' and w>1.8:
            t=rg.integers(3);x=c+rg.uniform(-.3,.3);o=-1.25
            if t<2:q=GU['rk%d'%rg.integers(4)];F.box('zsn_white',x-.6,x+.6,o-.24,o+.24,zf,zf+.12,'flrt');F.q('zsn_at',x-.6,x+.6,zf+.12,zf+1.38,o+.24,uv=q,sub=(1,1));[F.box('steel',x+s*.62-.015,x+s*.62+.015,o-.2,o+.2,zf,zf+1.42,'flrt') for s in(-1,1)]
            else:F.box('zsn_wood',x-.6,x+.6,o-.35,o+.35,zf,zf+.8,'flrt',.2);q=GU['table'];P4('zsn_at',[F.p(x-.6,o+.35,zf+.805),F.p(x+.6,o+.35,zf+.805),F.p(x+.6,o-.35,zf+.805),F.p(x-.6,o-.35,zf+.805)],None,uv=q)
    if kind in 'wgl':
        F.q('kglasst',u0+.04,u1-.04,zf+.02,z1-.04,-.06);nn=max(2,int(round(w/1.6)))
        for v in np.linspace(u0+.03,u1-.03,nn+1):F.box(frame,v-.03,v+.03,-.10,-.01,zf,z1,'flr')
        F.box(frame,u0,u1,-.10,-.01,z1-.08,z1,'fb');F.box(frame,u0,u1,-.10,-.01,zf,zf+.08,'ft')
        if kind!='w':F.box(frame,u0,u1,-.10,-.01,g+2.35,g+2.43,'fbt');[F.box('steel',m+s*.12-.015,m+s*.12+.015,-.01,.05,g+.85,g+1.45,'flrtb') for s in(-1,1)]
    else:[F.box(frame,a,b_,-.12,.0,g-.2,z1,'flr') for a,b_ in((u0,u0+.07),(u1-.07,u1))]
KGK=['wearA','wearB','wearC','shoes','bags','drug','eye','gift','cafe','bakery','books','sweets']
def fascia(F,u0,u1,z0,z1,key,mat='zdo_white',lit=True,wmax=9.,o=.12,k=1.):
    F.box(mat,u0,u1,-.05,o,z0,z1,'fbtlr',.3,2.4)
    if key:r=(AO[key][2]-AO[key][0])*2816*0+(AO[key][2]-AO[key][0])/(AO[key][3]-AO[key][1])*(4096/2816);h=min((z1-z0)*.72*k,wmax/r,(u1-u0-.3)/r);F.pan(key,(u0+u1)/2,h*r,h,(z0+z1)/2-h/2,o=o+.02,lit=lit,frame=None)
RT=lambda k:(AO[k][2]-AO[k][0])/(AO[k][3]-AO[k][1])*(4096/2816)
def pic(F,key,u,z,h,o=.1,lit=False,frame='zg_steel',w=None):F.pan(key,u,w or h*RT(key),h,z,o=o,lit=lit,frame=frame)
def blade(F,u,z0,h,key,o0=.15,w=None,lit=True):
    """벽에서 튀어나온 세로 간판(양면)"""
    w=w or h*RT(key);
    for s in(1,-1):a,b=F.p(u+s*.1,o0,0)[:2],F.p(u+s*.1,o0+w,0)[:2];G=Face(a,b) if s>0 else Face(b,a);G=G if (G.n@F.d)*s>0 else Face(G.b,G.a);G.pan(key,G.L/2,G.L-.06,h-.06,z0+.03,o=.0,lit=lit,frame=None)
    F.box('zdo_grey',u-.1,u+.1,o0,o0+w,z0,z0+h,'ftb');[F.box('zdo_dkm',u-.03,u+.03,0,o0,z,z+.06,'lrtb') for z in(z0+h*.15,z0+h*.85)]
def shops(F,u0,u1,h,spec,frame='zdo_dkm',pil=None,pw=.35,**k):
    """spec: (종류, 폭 비율) 목록. pil은 칸 사이 기둥 재질"""
    t=sum(s[1] for s in spec);u=u0
    for i,(kd,w) in enumerate(spec):
        a,b=u,u+(u1-u0)*w/t;u=b;ga=gz(F,(a+b)/2)
        if kd=='x':continue
        if pil:F.box(pil,a,a+pw,-.1,.06,ga-.5,ga+h,'flr',.25,2.);F.box(pil,b-pw,b,-.1,.06,ga-.5,ga+h,'flr',.25,2.);a+=pw;b-=pw
        shop(F,a,b,h,kd,int(abs(F.a[0]))+i,ga,frame=frame,**k)
top=lambda F:max(gz(F,.1),gz(F,F.L-.1))
# ===== 북쪽 =====
# N1 모서리가 둥근 흰 세로 살 유리 건물
P=[(-165.2,12.9),(-147.4,13.95)]+arcfit((-147.4,13.95),(-140.6,15.),(-138.4,24.),7)[1:]+[(-138.3,46.)];FS_=path_faces(P)
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);n=max(1,int(round(F.L/1.35)));z0=g+5.4;shops(F,0,F.L,4.6,[('g' if i in(0,) else 'w',1)]*max(1,int(F.L/5)));F.box('zdo_dkm',0,F.L,-.1,.05,g+4.6,g+5.4,'fb');F.box('zdo_orange',0,F.L,0,.10,g+4.72,g+4.92,'ftb')
    curtain(F,0,F.L,z0,55.,n,12,('zdo_glg','zdo_gl1'),'zdo_lgrey',(.50,.32,.12,.06),.04,.7,'zdo_lgrey',ge=.12);fins(F,0,F.L,z0,56.4,1.35,.42,.12,'zdo_white');F.box('zdo_white',0,F.L,-.6,.1,55.,57.7,'ftbk',.5,2.)
F=FS_[0];pic(F,'b6',14.5,16.,4.6,o=.6,lit=True);blade(F,.6,18.,17.,'v3',.2,2.);pic(FS_[4],'b6',FS_[4].L/2,14.6,2.4,o=.62,lit=True)
# N2 검은 판과 노란 띠의 신발 가게(세 층), 뒤쪽은 유리 탑
FS_=path_faces([(-115.1,25.5),(-115,19.8),(-107.2,13.1),(-105.6,12.62),(-100.65,12.6)])
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);T_=19.6 if i<3 else 19.6
    shops(F,0,F.L,3.2,[('s',1)]*max(1,int(round(F.L/4.4))),pil='zdo_blk',pw=.2);[P4('zdo_awn',[F.p(0,1.7,g+2.95),F.p(F.L,1.7,g+2.95),F.p(F.L,0,g+4.1),F.p(0,0,g+4.1)],None,sub=(4,1)),P4('zdo_awn',[F.p(F.L,1.68,g+2.93),F.p(0,1.68,g+2.93),F.p(0,0,g+4.05),F.p(F.L,0,g+4.05)],None,sub=(4,1)),F.box('zdo_awn',0,F.L,1.66,1.7,g+2.62,g+2.95,'fk')]
    F.q('zdo_blk',0,F.L,g+3.2,8.6,0,res=.3,uvm=4.);F.box('zdo_yel',0,F.L,-.0,.16,8.6,8.86,'ftb');F.q('zdo_blk',0,F.L,8.86,14.6,0,res=.3,uvm=4.);F.box('zdo_yel',0,F.L,0,.16,14.6,14.86,'ftb');F.q('zdo_blk',0,F.L,14.86,T_,0,res=.3,uvm=4.);F.box('zdo_yel',0,F.L,0,.16,T_-.2,T_,'ftb');F.h('zdo_grey',0,F.L,-2.,0,T_)
    if F.L>4:
        r=max(1,int(F.L/4.6))
        for j in range(r):u=F.L*(j+.5)/r;pic(F,('p7','p4','p10','p0')[(i+j)%4],u,9.8,3.7,.14)
F=FS_[1];fascia(F,1.2,9.,7.15,8.35,'s4','zdo_blk',o=.1);fascia(F,1.2,9.,15.8,18.4,'s4','zdo_blk',o=.1,wmax=7.6);blade(F,.35,9.4,4.6,'v8');blade(F,F.L-.35,9.4,4.6,'v8');fascia(FS_[3],.4,4.6,7.3,8.3,'s4','zdo_blk',o=.1)
F=Face((-105.6,12.8),(-100.65,12.8));gridf(F,0,F.L,19.6,34.,3,4,.3,.9,.18,'zdo_grey',topz=34.4)
F=Face((-115,24.),(-106.3,24.));curtain(F,0,F.L,19.6,43,6,7);G=Face((-115.,40.9),(-115,24.));curtain(G,0,G.L,19.6,43,10,7)
# N3 좁은 파란 유리 건물과 흰 간판 상자
F,=path_faces([(-100.55,12.5),(-95.45,12.45)]);g=top(F);shops(F,0,F.L,3.3,[('g',1)]);F.box('zdo_white',.1,F.L-.1,-.1,.7,g+3.6,g+7.4,'flrtb',.2,3.);pic(F,'s13',F.L/2,g+5.,.72*1.0,o=.72,lit=False,frame=None);F.q('zdo_dkm',0,F.L,g+3.3,g+7.6,0);curtain(F,0,F.L,g+7.6,36.6,4,9,sp=1.1,spm='zdo_gl0');F.box('zdo_dkm',0,F.L,-.5,.05,36.6,37.6,'fbt')
for j in range(8):F.box('zdo_dkm',2.5,3.9,0,.5,14+j*2.45,15.9+j*2.45,'flrtb');F.pan(('s8','s3','s6','s0','s22','s17','s21','s23')[j],3.2,1.36,.6,14.6+j*2.45,o=.51,lit=True,frame=None)
G,=path_faces([(-95.45,12.45),(-95.5,25)]);G.q('zdo_wpan',0,G.L,3.8,37.6,0,res=.5,uvm=2.4)
# N4 모서리가 둥근 흰 띠 건물
P=[(-95.2,25.),(-89.5,25.1),(-89.2,12.)]+arcfit((-89.2+4.4,12.05),(-79.2,12.),(-78.75,18.),7)+[(-78.7,45.)];FS_=path_faces(P)
for i,F in enumerate(FS_):
    g=gz(F,F.L/2)
    if i==0:shop(F,0,F.L,4.,'l',0);F.q('zdo_wpan',0,F.L,g+4.,37.,0,res=.4,uvm=2.4);continue
    if i==1:F.q('zdo_wpan',0,F.L,g-.4,37.,0,res=.3,uvm=2.4);continue
    shops(F,0,F.L,3.6,[('g',1)]*max(1,int(F.L/4.5)));F.box('zdo_wpan',0,F.L,-.1,.12,g+3.6,g+4.9,'fbt',.3,2.4);z0=g+4.9;nz=8;fh=(35.4-z0)/nz
    for j in range(nz):a=z0+j*fh;panes(F,0,F.L,a,a+fh*.5,max(1,int(F.L/1.6)),-.25,(.45,.30,.17,.08));F.q('zdo_dkm',0,F.L,a,a+fh*.5,-.28);F.box('zdo_white',0,F.L,-.25,.06,a+fh*.5,a+fh,'fbt',.3,2.)
    F.box('zdo_white',0,F.L,-.5,.06,35.4,37.,'ftk',.4,2.)
F=FS_[2];fascia(F,.4,F.L-.1,g+3.75,g+4.75,'s10','zdo_white',lit=False,o=.14);blade(FS_[-1],2.,14.,10.,'v4');pic(FS_[-1],'b0',9.,22.,6.,.2)
# N5 짙은 유리와 검은 살, 큰 화면
FS_=path_faces([(-69.6,45.),(-69.4,18.3),(-66.1,15.),(-62.7,14.9),(-62.9,17.4),(-60.9,17.4)])
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);H_=42.6
    if i<3:shops(F,0,F.L,4.2,[('g' if i else 'w',1)]*max(1,int(F.L/5)))
    if i>2:F.q('zdo_blk',0,F.L,g-.4,H_,0,res=.4,uvm=4.);continue
    curtain(F,0,F.L,g+4.2,H_-1.2,max(2,int(F.L/1.6)),10,('zdo_gl0','zdo_glb'),'zdo_dkm',(.62,.24,.04,.10),.05,.6,'zdo_dkm',ge=.13);F.box('zdo_dkm',0,F.L,-.5,.4,H_-1.2,H_,'fbtk')
    fins(F,0,F.L,g+4.2,H_,1.6,.38 if i!=1 else .12,.14,'zdo_dkm')
F=FS_[1];pic(F,'b1',F.L/2,15.8,4.,o=.5,lit=True);fascia(F,.5,F.L-.5,g+4.3,g+5.5,'s19','zdo_dkm',o=.45);fascia(FS_[2],.2,3.2,8.6,9.6,'s19','zdo_dkm',o=.45)
# N6 벽돌 기둥과 청동빛 둥근 난간의 책방
F,=path_faces([(-60.7,13.3),(-43.95,13.1)]);g=top(F);L_=F.L;pw=2.5;H_=37.6
E7=EX_[4];xe=E7.uc+E7.w2-.15-F.a[0];for_=[(0,pw),(E7.uc+E7.w3+.02-F.a[0],L_)]
for a,b in for_:F.box('zdo_brick',a,b,-3.6,.45,g-.5,H_,'flr',.3,2.4);F.h('zdo_brick',a,b,-3.6,.45,H_)
a,b=pw,for_[1][0];W_=b-a;nz=7;z0=g+6.6;fh=(H_-1.6-z0)/nz;q=np.linspace(0,1,13);bul=lambda t:.35+1.25*sin(np.pi*t)**.75
for j in range(nz):
    z=z0+j*fh;C_=[F.p(a+W_*t,bul(t),0)[:2] for t in q]
    for c0,c1 in zip(C_,C_[1:]):K_=Face(c0,c1);K_.q('zdo_bronze',0,K_.L,z+.25,z+1.62,.10,0.,res=.25);K_.q('zdo_bronze',0,K_.L,z,z+.25,-.28,.10,res=.25);K_.h('zdo_bronze',0,K_.L,-.16,0,z+1.62);P4('zdo_bronze',[K_.p(K_.L,-.16,z+.3),K_.p(0,-.16,z+.3),K_.p(0,-.16,z+1.62),K_.p(K_.L,-.16,z+1.62)],None);tube('steel',[K_.p(0,-.05,z+1.86),K_.p(K_.L,-.05,z+1.86)],.025,6);tube('steel',[K_.p(0,-.08,z+1.6),K_.p(0,-.05,z+1.86)],.018,5)
    slab=Polygon([tuple(c) for c in C_]+[tuple(F.p(b,-2.4,0)[:2]),tuple(F.p(a,-2.4,0)[:2])]);sheet('zdo_ltan',slab,z,2.,True,.3);sheet('zdo_ltan',slab,z+.3,2.,False,None);panes(F,a,b,z+.3,z+fh,9,-2.3,(.45,.25,.10,.20));F.q('zdo_dkm',a,b,z,z+fh,-2.36);[F.box('zdo_dkm',u-.05,u+.05,-2.32,-2.2,z+.3,z+fh,'flr') for u in np.linspace(a,b,10)]
z=z0+nz*fh;F.box('zdo_bronze',a,b,-3.,.5,z,H_,'fbt',.3);F.box('zdo_brick',xe,b,-.2,.0,g+2.9,z0,'fb',.2,2.4);F.box('zdo_brick',xe,xe+.15,-.2,0.,g-.3,g+2.9,'fr',.2,2.4);F.h('zdo_bronze',xe,b,-.2,.35,z0,True,res=.25);b=xe;W_=b-a
D_=5.2;EN_=(F.a[0]+a,F.a[0]+b)                                                 # 두 층 높이로 트인 1층
F.h('zg_hall',a,b,-D_,0,g+.012,res=.2,uvm=2.4);F.h('zdo_bronze',a,b,-D_,.35,z0,True,res=.25);F.q('zdo_brick',a,b,g,z0,-D_,res=.25,uvm=2.4)
for s,v in((1,a),(-1,b)):Q=[F.p(v,0,g),F.p(v,-D_,g),F.p(v,-D_,z0),F.p(v,0,z0)];P4('zdo_brick',Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],.25,(2.4,2.4))
for i in range(3):u=a+W_*(i+.5)/3;q_=GU['g_books'];F.q('zsn_atlit',u-1.35,u+1.35,g+.02,g+2.6,-D_+.03,uv=q_,sub=(2,2));F.box('zsn_wood',u-.9,u+.9,-3.3,-2.4,g,g+.85,'flrtk',.2);P4('zdo_at',[F.p(u-.88,-2.42,g+.856),F.p(u+.88,-2.42,g+.856),F.p(u+.88,-3.28,g+.856),F.p(u-.88,-3.28,g+.856)],None,uv=AO['g3'])
for u in np.linspace(a+1.2,b-1.2,4):[(LAMPS.append((*F.p(u,o,0)[:2],z0-.2,3)),F.box('zg_glow',u-.6,u+.6,o-.08,o+.08,z0-.06,z0-.01,'bflrk')) for o in(-1.4,-3.8)]
u=(a+b)/2;F.box('zdo_lgrey',u-.42,u+.42,-1.5,-.66,g-.2,z0,'flrk',.2);[P4('zdo_lgrey',[F.p(u+x0*2.6,-1.08+y0*1.6,g+2.7),F.p(u+x1*2.6,-1.08+y1*1.6,g+2.7),F.p(u+x1*.42,-1.08+y1*.42,g+4.2),F.p(u+x0*.42,-1.08+y0*.42,g+4.2)],.25) for (x0,y0),(x1,y1) in(((-1,1),(1,1)),((1,1),(1,-1)),((1,-1),(-1,-1)),((-1,-1),(-1,1)))];F.box('zdo_white',u-2.6,u+2.6,-2.68,.52,g+2.5,g+2.7,'flrkb',.25)
F.box('zdo_white',a+.3,a+6.9,.36,.5,g+5.1,g+6.3,'flrtbk');pic(F,'book',a+3.6,g+5.18,1.02,o=.5,lit=True,frame=None);blade(F,L_-.5,g+4.6,7.4,'v2',.5,1.5);pic(F,'p6',1.2,g+.9,1.7,o=.48);pic(F,'p2',L_-1.3,g+.9,1.7,o=.48);blade(F,L_-.5,g+2.9,1.4,'metro',.5,1.4)
F0N6=F
# N7 짙은 유리와 금빛 세로 살. 아래쪽 단이 비스듬히 꺾임
F,=path_faces([(-43.95,13.3),(-26.,13.1)]);g=top(F);L_=F.L
bot=[(0,13.),(2.4,14.6),(5.2,13.2),(8.,15.),(11.4,14.),(14.8,15.8),(L_,14.6)];T_=52.6
for (u0,za),(u1,zb) in zip(bot,bot[1:]):
    i=bot.index((u0,za));o0,o1=(.15,1.15) if i%2==0 else (1.15,.15);A,C=F.p(u0,o0,0)[:2],F.p(u1,o1,0)[:2];K_=Face(A,C);n=2
    for k in range(n):
        t0,t1=k/n,(k+1)/n;x0,x1=K_.L*t0,K_.L*t1;y0,y1=za+(zb-za)*t0,za+(zb-za)*t1;P4('zdo_dkm',[K_.p(x0,-.02,y0),K_.p(x1,-.02,y1),K_.p(x1,-.02,T_),K_.p(x0,-.02,T_)],None)
        for j in range(8):z=17.+j*4.4;K_.q(('zdo_glb','zdo_glb2','zdo_gl0','zdo_glb')[rg.integers(4)],x0+.14,x1-.14,z+.1,min(z+4.3,T_),.0,sub=(1,1));K_.box('zdo_dkm',x0,x1,0,.05,z-.05,z+.05,'ftb')
        K_.q('zdo_glb',x0+.14,x1-.14,max(y0,y1)+.1,17.,.0,sub=(1,1));K_.box('zdo_gold',x0-.07,x0+.07,0,.45,y0,T_,'flrb')
    P4('zdo_dkm',[F.p(u0,-.05,za),F.p(u1,-.05,zb),K_.p(K_.L,0,zb),K_.p(0,0,za)][::-1],None);K_.box('zdo_dkm',0,K_.L,-1.,.05,T_,56.,'ftk')
F.q('zdo_rib',0,L_,g+4.8,16.,0.,res=.3,uvm=4.);F.box('zdo_lime',0,3.9,-.1,.5,g-.4,g+4.6,'flrtb',.2,2.6)
for j,k in enumerate(('s14','s18','s16','s11')):F.pan(k,2.1,2.3,.33,g+1.4+j*.55,o=.52,frame=None)
xb6=(EX[3][1]+EX[3][3]/2+.3-F.a[0],EX[3][1]+EX[3][3]*1.5+.3-F.a[0]);shop(F,4.0,6.4,4.4,'l',1);shop(F,6.4,xb6[0]-.25,4.4,'g',5);[F.box('zdo_gold',u-.12,u+.12,-.1,.5,g-.4,16.,'flr') for u in(xb6[0]-.13,)];F.box('zdo_dkm',3.9,xb6[0]-.2,-.1,.12,g+4.4,g+4.8,'fb')
F.box('zdo_dkm',xb6[1],L_,-.1,.06,g-.4,g+4.8,'fl');F.box('zdo_dkm',xb6[0]-.02,xb6[1],-.1,.06,g+2.9,g+4.8,'fb');pic(F,'b4',2.1,g+5.6,2.6,o=.2,lit=True);blade(F,L_-.35,g+5.6,5.,'v1',.3,1.05)
# N8 구릿빛 판과 벽돌 격자
F,=path_faces([(-26.,12.85),(-19.35,12.7)]);g=top(F);F.box('zdo_dkm',0,.9,-.1,.05,g-.4,23.6,'fr');F.q('zdo_parq',.9,F.L,g+3.3,12.8,0,res=.25,uvm=3.);shop(F,.9,F.L,3.3,'d');F.q('zdo_brick',.9,F.L,12.8,23.6,0,res=.3,uvm=2.4);F.box('zdo_dkm',.9,F.L,-.0,.1,12.7,12.95,'ftb');fascia(F,1.6,6.,g+4.7,g+5.6,'s13','zdo_parq',lit=False,o=.03);pic(F,'s13',3.8,g+1.6,.36,o=.0,frame=None);cap(F,23.6,.3,'zdo_dkm');blade(F,F.L-.2,13.2,8.,'v14',.2,1.4)
F.q('zdo_dkm',0,F.L,23.6,28.7,-4.);pic(F,'b7',3.6,23.9,4.6,o=-3.6)
# N9 흰 창틀 건물과 주황 차양
F,=path_faces([(-19.05,12.4),(-9.5,12.3)]);g=top(F);shops(F,0,F.L,3.2,[('s',1.2),('g',.8)],pil='zdo_wpan',pw=.2);F.box('zdo_orange',0,F.L,-.05,.9,g+3.2,g+4.1,'flrtb');fascia(F,2.,7.6,g+3.25,g+4.05,'s7','zdo_orange',o=.92);F.box('zdo_dkm',0,F.L,-.1,.05,g+4.1,g+7.6,'fb');panes(F,.3,F.L-.3,g+4.7,g+7.2,6,.07,(.3,.2,.0,.5))
gridf(F,0,F.L,g+7.6,40.6,3,9,1.0,1.5,.3,'zdo_wpan',(.5,.2,.2,.1),wmul=2,uvm=2.4,topz=41.9);pic(F,'b2',2.4,24.,4.2,.25);blade(F,F.L-.25,14.,16.,'v5',.2,1.3);pic(F,'s22',5.5,g+7.75,.6,o=.12,lit=True,frame=None)
# N10 파란 띠 간판의 양복점
F,=path_faces([(-9.5,13.1),(-.9,13.)]);g=top(F);shops(F,.9,F.L-1.,5.6,[('g',1),('s',1)],frame='zdo_blue',D=2.6);[F.box('zdo_blue',a,b,-.1,.1,g-.4,g+7.8,'flr') for a,b in((0,.9),(F.L-1.,F.L))];fascia(F,.9,F.L-1.,g+5.6,g+7.8,'s11','zdo_blue',o=.12,k=.8);gridf(F,0,F.L,g+7.8,37.4,4,9,.55,1.3,.2,'zdo_btile',(.45,.2,.25,.1),wmul=2,topz=39.1);pic(F,'s9',3.,16.6,1.,o=.12,lit=True);pic(F,'s12',5.8,20.,.8,o=.12,lit=True);blade(F,.3,14,13.,'v0',.2,1.2)
# N11 노란 틀의 약국
F,=path_faces([(-.75,12.5),(6.6,12.4)]);g=top(F);shops(F,.35,F.L-.35,3.3,[('s',1)],frame='zdo_yel',D=2.6);[F.box('zdo_yel',a,b,-.1,.22,g-.4,31.4,'flr') for a,b in((0,.35),(F.L-.35,F.L))];fascia(F,.35,F.L-.35,g+3.3,g+4.7,'s1','zdo_yel',o=.3);F.q('zdo_wpan',.35,F.L-.35,g+4.7,31.4,0,res=.35,uvm=2.4);pic(F,'drug',F.L/2,19.6,3.2,o=.15,lit=True);pic(F,'s1',F.L/2,17.6,.8,o=.1,frame=None);[F.box('zdo_yel',.35,F.L-.35,0,.12,z,z+.22,'ftb') for z in(16.4,24.8,31.2)]
panes(F,1.,F.L-1.,g+5.6,g+8.,4,.02,(.3,.3,.1,.3));panes(F,1.,F.L-1.,25.6,30.6,4,.02,(.6,.3,.1,.0));pic(F,'p8',1.9,g+8.6,2.,o=.08);pic(F,'p5',4.6,g+8.6,2.,o=.08);cap(F,31.4,.2,'zdo_yel')
# N12 좁은 유리 건물
F,G=path_faces([(6.65,12.3),(10.1,12.3),(10.1,35.)]);g=top(F);shop(F,.1,F.L-.1,3.2,'l');fascia(F,0,F.L,g+3.2,g+4.2,'s0','zdo_dkm');curtain(F,0,F.L,g+4.2,34.2,2,9,('zdo_glg','zdo_gl1'),'zdo_white',(.45,.3,.15,.1),.12,.7,'zdo_redp',.14);cap(F,35.3,1.1,'zdo_white');G.q('zdo_btile',0,G.L,g-.4,35.3,0,res=.5,uvm=3.);blade(F,F.L-.2,12.,12.,'v7',.2,1.)
# N13 회색 유리 건물과, 자주 띠의 흰 생활용품점
F,G,K_,E1_,E2_=path_faces([(14.6,30.),(15.2,12.4),(27.4,12.6),(27.4,12.1),(43.4,12.4),(43.3,15.7)]);F.q('zdo_btile',0,F.L,4.8,33.,0,res=.5,uvm=3.);F=G;g=top(F)
shops(F,0,F.L,3.5,[('g',1),('s',1.2),('g',1)],pil='zdo_grey',pw=.3);fascia(F,.2,5.6,g+3.5,g+4.5,'s10','zdo_grey');fascia(F,6.2,F.L-.2,g+3.5,g+4.5,'s16','zdo_dkm');gridf(F,0,F.L,g+4.5,33.,4,8,.4,.9,.35,'zdo_grey',(.42,.34,.08,.16),('zdo_glg','zdo_gl1'),wmul=2,topz=34.2);blade(F,.4,13,10.,'v9',.2,1.2);pic(F,'b5',9.6,20.,5.,o=.3,lit=True)
F=E1_;g=top(F);shops(F,0,F.L,4.2,[('g',1),('w',1),('g',1)],pil='zdo_wpan',pw=.35);fascia(F,0,F.L,g+4.2,g+5.8,'s12','zdo_maroon',o=.5,k=.75);curtain(F,.2,F.L-.2,g+5.8,g+10.6,8,1,('zdo_gl1','zdo_glg'),'zdo_lgrey',(.15,.15,.0,.7),.08);F.q('zdo_wpan',0,F.L,g+10.6,37.7,0,res=.4,uvm=3.);[F.box('zdo_wpan',u-1.,u+1.,0,.55,g+11.2,36.6,'flrtb',.35,3.) for u in np.arange(2.,F.L,4.)];cap(F,37.7,.5,'zdo_white');blade(F,.5,13.,12.,'v14',.6,1.7)
F=E2_;P=[(43.4,12.4),(43.4,15.7),(44.9,15.9),(44.9,45.)]
OWN.append(LineString(P))
for F in [Face(P[0],P[1]),Face(P[1],P[2]),Face(P[2],P[3])]:
    g=gz(F,F.L/2);shops(F,0,F.L,4.2,[('w',1)]*max(1,int(F.L/5)),pil='zdo_wpan',pw=.25);fascia(F,0,F.L,g+4.2,g+5.8,'s12' if F.L>10 else None,'zdo_maroon',o=.12);curtain(F,0,F.L,g+5.8,g+10.6,max(1,int(F.L/2)),1,('zdo_gl1','zdo_glg'),'zdo_lgrey',(.2,.2,.0,.6),.08);F.q('zdo_wpan',0,F.L,g+10.6,37.7,0,res=.4,uvm=3.);cap(F,37.7,.5,'zdo_white')
# N14 옛 백화점: 세로 돌기둥과 청동 창
ex5=(EX[2][1]+EX[2][3]/2+.3,EX[2][1]+EX[2][3]*1.5+.3)
P=[(52.9,48.),(52.9,17.4),(54.6,15.6),(57.55,12.72),(61.9,12.75),(145.1,13.5)]+arcfit((145.1,13.5),(152.2,16.),(154.,25.6),7)[1:]+[(154.,48.)];FS_=path_faces(P)
def deco(F,u0,u1,g,H,shopk='w',main=True,lamps=True):
    """돌기둥 사이 한 칸"""
    w=u1-u0;zb=g+4.7;zc=g+7.9;mp=.62 if w>2.5 else .3
    for a,b in((u0,u0+mp),(u1-mp,u1)):F.box('zdo_stone',a,b,-.55,.42,g-.5,H+.9,'flr',.35,2.6);F.h('zdo_stoneb',a,b,-.55,.42,H+.9);F.box('zdo_stoneb',a+mp*.28,b-mp*.28,.42,.62,zc,H+1.6,'flrt');F.box('zdo_stone',a-.05,b+.05,.3,.62,g-.5,g+.9,'flrt',.3,2.6)
    a,b=u0+mp,u1-mp
    if shopk!='x':shop(F,a,b,4.2,shopk,int(u0*3+F.a[0]),g,frame='zdo_bronze',D=1.6)
    F.box('zdo_bronze',a,b,-.45,.05,g+4.2,zb,'fb');F.box('zdo_dkm',a,b,-.5,-.2,zb,zc-.5,'f');n=3 if w>2.5 else 1
    for i in range(n):x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;F.box('zdo_bronze',x0+.12,x1-.12,-.2,-.12,zb+.25,zc-.75,'flrtb');[F.box('zdo_dkm',x0+(x1-x0)*t-.03,x0+(x1-x0)*t+.03,-.12,-.09,zb+.3,zc-.8,'flr') for t in(.3,.5,.7)]
    F.box('zdo_stone',a,b,-.55,.12,zc-.5,zc+.35,'fbt',.3,2.6);nz=7;fh=(H-1.6-zc-.35)/nz;n=3 if w>2.5 else 1;F.q('zdo_dkm',a,b,zc,H,-.42)
    for i in range(n):
        x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n
        if i:F.box('zdo_stone',x0-.16,x0+.16,-.42,.18,zc,H+.4,'flrt',.5,2.6)
        for j in range(nz):z=zc+.35+j*fh;panes(F,x0+.2,x1-.2,z+.85,z+fh,1,-.40,(.62,.2,.14,.04));F.q('zdo_bronze',x0+.16,x1-.16,z,z+.85,-.36)
    F.box('zdo_stone',a,b,-.42,.0,H-1.6,H+.3,'fbt',.4,2.6)
    if lamps:q=F.p(u0+mp/2,.8,g+5.);B.lathe('zdo_bronze',*q[:2],[(.02,q[2]-.25),(.17,q[2]+.0),(.2,q[2]+.5),(.03,q[2]+.75)],8);B.lathe('zg_glow',*q[:2],[(.18,q[2]+.08),(.205,q[2]+.42)],8)
for i,F in enumerate(FS_):
    if F.L>8 and i==5-1:                                                       # 길을 마주 보는 긴 앞면
        n=18;w=F.L/n
        for k in range(n):deco(F,k*w,(k+1)*w,gz(F,(k+.5)*w),36.1-.0,'g' if k in(4,9,14) else 'w')
        for k in(4,9,14):u=(k+.5)*w;F.box('zdo_bronze',u-2.2,u+2.2,0,1.5,gz(F,u)+3.5,gz(F,u)+3.9,'flrtb',.3)
        for k in range(0,n,3):blade(F,(k+.13)*w,10.2,3.,'flag%d'%(k%3),.75,1.25,False)
    elif i==3:                                                                 # 지하철 출구가 있는 칸
        g=gz(F,2.);F.box('zdo_stone',0,ex5[0]-F.a[0],-.4,.2,g-.5,36.5,'flr',.3,2.6);F.box('zdo_stone',ex5[1]-F.a[0],F.L,-.4,.2,g-.5,36.5,'flr',.3,2.6);a,b=ex5[0]-F.a[0],ex5[1]-F.a[0];F.box('zdo_stone',a,b,-.4,.12,g+2.9,g+7.9,'fb',.3,2.6);F.q('zdo_dkm',a,b,g+7.9,36.,-.35);[F.box('zdo_stone',a+(b-a)*t-.16,a+(b-a)*t+.16,-.35,.18,g+7.9,36.5,'flr',.5,2.6) for t in(.33,.66)]
        for j in range(7):[panes(F,a+(b-a)*t+.2,a+(b-a)*(t+.33)-.2,g+9.1+j*3.45,g+11.6+j*3.45,1,-.30,(.62,.2,.14,.04)) for t in(0,.33,.66)]
        F.box('zdo_stone',a,b,-.35,.02,34.4,36.5,'fbt',.4,2.6);pic(F,'metro',(a+b)/2,g+4.,1.5,o=.16,lit=True)
    else:
        n=max(1,int(round(F.L/4.7))) if F.L>6 else 1;w=F.L/n
        for k in range(n):deco(F,k*w,(k+1)*w,gz(F,(k+.5)*w),36.1,'p' if i==2 else 'w',lamps=F.L>6)
pic(FS_[0],'mv',6.,14.,11.,o=.9,lit=True)
# N15 흰 띠와 가는 창의 건물(사거리 동북쪽)
P=[(179.4,46.),(179.55,22.2)]+arcfit((180.6,21.1),(184.6,17.6),(188.3,14.),2)+[(189.6,12.95),(216.1,12.7)];FS_=path_faces(P)
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);shops(F,0,F.L,5.2,[('w' if j%3 else 'g',1) for j in range(max(1,int(F.L/4.8)))],pil='zdo_lime',pw=.25);F.box('zdo_lime',0,F.L,-.1,.3,g+5.2,g+6.2,'fbt',.3,3.);curtain(F,0,F.L,g+6.2,g+9.4,max(1,int(F.L/2.4)),1,('zdo_gl1','zdo_glg'),'zdo_lgrey',(.2,.2,0,.6),.06);z0=g+9.4;nz=8;fh=(37.-z0)/nz
    for j in range(nz):a=z0+j*fh;F.box('zdo_wpan',0,F.L,-.3,.08,a,a+fh*.66,'fbt',.35,3.6);panes(F,0,F.L,a+fh*.66,a+fh,max(1,int(F.L/2.2)),-.28,(.6,.25,.1,.05));F.q('zdo_dkm',0,F.L,a+fh*.66,a+fh,-.3)
    F.box('zdo_wpan',0,F.L,-.5,.08,37.,38.6,'fbtk',.4,3.6)
F=FS_[2];pic(F,'b4',F.L/2,20.,6.4,o=.4,lit=True,w=min(6.4,F.L+2.6));fascia(FS_[-1],8,20,g+5.25,g+6.15,'s18','zdo_lime',o=.32);blade(FS_[-1],25.8,13.,11.,'v12')
# ===== 남쪽 =====
# S1 자주색 창틀 건물: 앞쪽 낮은 단, 계단 지붕, 뒤쪽 탑
FS_=path_faces([(-105.5,-17.8),(-105.8,-14.),(-112.,-14.4),(-112.2,-11.3),(-126.3,-12.2),(-126.3,-10.65),(-131.1,-10.8),(-130.9,-15.5)]);H1=13.8
for i,F in enumerate(FS_):
    g=gz(F,F.L/2)
    if i==1:F.q('zdo_lime',0,F.L,g-.4,H1,0,res=.3,uvm=3.);continue
    if i<1:shops(F,0,F.L,4.2,[('g',1)]);F.q('zdo_lime',0,F.L,g+4.2,g+8.6,0,res=.3,uvm=3.);gridf(F,0,F.L,g+8.6,38.2,max(1,int(F.L/2.2)),9,.42,1.05,.35,'zdo_purple',(.5,.35,.1,.05),('zdo_glb','zdo_glb2'),topz=39.2);continue
    if i in(2,4):F.q('zdo_lime',0,F.L,g-.4,H1 if i==2 else 9.9,0,res=.25,uvm=3.);continue
    if i==3:shops(F,0,F.L,3.5,[('g',1),('w',1),('g',1)]);F.box('zdo_redp',0,F.L,-.05,.3,g+3.5,g+3.8,'fb');fascia(F,0,F.L,g+3.8,g+5.4,'s14','zdo_white',o=.32);F.q('zdo_grey',0,F.L,g+5.4,H1,.1,res=.3);[F.box('zdo_lgrey',F.L*k/6-.02,F.L*k/6+.02,.1,.12,g+5.4,H1,'f') for k in range(7)];cap(F,H1,.35,'zdo_dkm',.3)
    if i in(5,6):F.box('zdo_lime',0,F.L,-.3,.1,g+2.9,9.9,'fbt',.25,3.);[F.box('zdo_lime',a,b,-.3,.1,g-.4,g+2.9,'flr',.25,3.) for a,b in((0,.4),(F.L-.4,F.L))];F.q('zg_shut',.4,F.L-.4,g-.2,g+2.9,-.4,res=.2,uvm=1.9);pic(F,'s8',F.L/2,g+3.6,.6,o=.12,frame=None,w=min(3.8,F.L-.4)) if i==5 else None
P=[(-105.8,-14.3),(-124.4,-15.)]+arcfit((-124.4,-15.),(-130.6,-15.2),(-131.2,-21.),5)[1:]+[(-131.2,-42.)]
for F in path_faces(P,False):gridf(F,0,F.L,H1,38.2,max(1,int(F.L/2.2)),7,.42,1.05,.35,'zdo_purple',(.5,.35,.1,.05),('zdo_glb','zdo_glb2'),topz=39.2)
OWN.append(LineString([(-105.8,-14.3),(-130.8,-15.5)]));sheet('zdo_grey',Polygon([(-105.8,-14),(-112.2,-11.3),(-126.3,-12.2),(-126.3,-16.)]),H1-.02);sheet('zdo_grey',Polygon([(-126.3,-10.6),(-131.1,-10.8),(-130.9,-16.),(-126.3,-16)]),9.88);Face((-126.3,-12.2),(-126.3,-16.)).q('zdo_lime',0,3.8,9.88,H1,0,res=.3,uvm=3.)
# S2 셋으로 나뉜 건물: 갈색 노래방, 유리 화장품점, 검은 격자와 금빛 장신구점
FS_=path_faces([(-60.8,-42.),(-67.5,-12.1),(-75.9,-11.75),(-88.6,-11.2),(-99.,-10.75),*arcfit((-99.,-10.75),(-102.2,-10.7),(-102.2,-14.5),3)[1:],(-102.3,-24)])
F=FS_[0];g=gz(F,F.L/2);shops(F,F.L-22,F.L,3.4,[('d',1),('g',1),('s',1),('g',1)],pil='zdo_btile');F.q('zdo_btile',0,F.L-22,g-.4,g+3.4,0,res=.3,uvm=3.);gridf(F,0,F.L,g+3.4,37.6,7,10,2.,1.2,.12,'zdo_btile',(.4,.2,.3,.1),wmul=2,topz=39.2)
for k in range(4):fascia(F,F.L-22+k*5.5+.4,F.L-22+k*5.5+5.1,g+3.45,g+4.35,('s6','s17','s22','s2')[k],'zdo_dkm')
F=FS_[1];g=top(F);shops(F,0,F.L,3.3,[('s',1),('g',1)],pil='zdo_btile',pw=.25);fascia(F,0,F.L,g+3.3,g+4.4,'s3','zdo_redp');gridf(F,0,F.L,g+4.4,37.6,3,9,1.1,1.2,.15,'zdo_btile',(.35,.25,.3,.1),wmul=2,topz=39.2)
for u in(1.7,6.2):
    for j in range(8):z=g+5.4+j*3.6;F.box('zdo_btile',u-1.1,u+1.1,0,.7,z-.35,z+.5,'flrtb',.3,3.);K_=Face(F.p(u-1.05,.62,0)[:2],F.p(u+1.05,.62,0)[:2]);panes(K_,0,K_.L,z+.5,z+2.2,2,0,(.3,.3,.3,.1));F.box('zdo_btile',u-1.1,u+1.1,0,.7,z+2.2,z+2.5,'flrtb',.3,3.);[F.box('zdo_dkm',u+s*1.06-.03,u+s*1.06+.03,0,.66,z+.5,z+2.2,'flr') for s in(-1,1)]
blade(F,.25,12.,14.,'v1',.75,1.2);blade(F,F.L-.2,16.,9.,'v13',.75,1.1)
F=FS_[2];g=top(F);shops(F,0,F.L,3.3,[('s',1),('s',1),('s',1)],D=2.8);fascia(F,0,F.L,g+3.3,g+5.,'s1','zdo_redp',o=.5);curtain(F,0,F.L,g+5.,37.2,8,8,('zdo_glg','zdo_gl1'),'zdo_lgrey',(.38,.30,.12,.20),.10,.8,'zdo_lgrey',.09);cap(F,39.2,2.,'zdo_white');pic(F,'s14',5.5,g+9.,1.1,o=.2,lit=True,frame=None);[pic(F,'p%d'%k,1.3+j*2.1,g+6.4,1.7,o=.16,lit=True) for j,k in enumerate((3,7,1,8,5))];[blade(F,F.L-.25,12.+j*5.2,4.8,'v%d'%k,.3,1.0) for j,k in enumerate((10,11,15))]
for i,F in enumerate(FS_[3:]):
    g=gz(F,F.L/2);big_=F.L>8;shops(F,0,F.L,4.6,[('g',1),('w',1),('w',1)] if big_ else [('w',1)],frame='zdo_gold');F.box('zdo_dkm',0,F.L,-.1,.16,g+4.6,g+5.5,'fbt');n=max(1,int(round(F.L/2.6)))
    if big_:fascia(F,3.4,8.2,g+4.65,g+5.45,'s18','zdo_dkm',o=.18)
    F.q('zdo_dkm',0,F.L,g+5.5,17.,-.04);[(F.box('zdo_gold',F.L*k/n+.12,F.L*(k+1)/n-.12,0,.06,g+5.75+j*2.2,g+7.65+j*2.2,'f'),F.q('zdo_gl0',F.L*k/n+.2,F.L*(k+1)/n-.2,g+5.83+j*2.2,g+7.57+j*2.2,.07,sub=(1,1))) for k in range(n) for j in range(3)];F.box('zdo_grey',0,F.L,-.1,.5,g+12.4,g+13.,'fbt',.3)
    gridf(F,0,F.L,g+13.,41.4,n,7,.9 if big_ else .3,1.2,.35 if big_ else .12,'zdo_lime',(.5,.25,.2,.05),topz=42.9)
F=FS_[3];pic(F,'b1',5.8,g+5.7,6.2,o=.2,lit=True);blade(F,F.L-.4,9.6,6.,'v11',.3,1.2)
# S3 둥근 모서리: 구멍 뚫린 흰 판과 유리
P=[(-45.6,-10.5),(-49.4,-10.55)]+arcfit((-49.4,-10.55),(-53.4,-10.8),(-53.4,-15.4),6)[1:]+[(-52.8,-19.)];FS_=path_faces(P)
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);shops(F,0,F.L,3.6,[('g',1)] if F.L>1.5 else [('w',1)]);F.box('zdo_dkm',0,F.L,-.1,.1,g+3.6,g+4.2,'fb');F.q('zdo_perf',0,F.L,g+4.2,g+13.4,.12,res=.3,uvm=2.8);F.h('zdo_white',0,F.L,-.1,.12,g+4.2,True);F.h('zdo_white',0,F.L,-.1,.12,g+13.4);nz=5;z0=g+13.4;fh=(35.2-z0)/nz
    for j in range(nz):a=z0+j*fh;F.box('zdo_lgrey',0,F.L,-.1,.10,a,a+.9,'fbt',.3);panes(F,0,F.L,a+.9,a+fh,max(1,int(F.L/1.3)),-.05,(.45,.35,.1,.1),('zdo_glg','zdo_gl1'));F.q('zdo_dkm',0,F.L,a+.9,a+fh,-.07);F.box('zdo_lgrey',0,F.L,-.05,.06,a+.9+(fh-.9)*.5-.05,a+.9+(fh-.9)*.5+.05,'ftb')
    cap(F,36.3,1.1,'zdo_lgrey')
F=FS_[0];fascia(FS_[3],.0,FS_[3].L,10.2,11.9,'s9','zdo_grn',o=.3,k=1.);pic(F,'s9',2.,12.6,.55,o=.3,frame=None)
# S4 짙은 파란 세로 살
F,=path_faces([(-39.25,-10.55),(-45.55,-10.6)]);g=top(F);shops(F,0,F.L,3.6,[('d',1),('g',1)]);fascia(F,0,F.L,g+3.6,g+5.4,'s5','zdo_dkm',o=.4,lit=True);curtain(F,0,F.L,g+5.4,36.6,5,9,('zdo_gl0','zdo_glb'),'zdo_dkm',(.7,.2,.05,.05),.05,.5,'zdo_dkm');fins(F,0,F.L,g+5.4,16.5,.32,.35,.08,'zdo_blk');fins(F,0,F.L,17.,36.6,1.26,.3,.1,'zdo_blue');cap(F,37.8,1.2,'zdo_dkm');blade(F,F.L-.2,14.,12.,'v0',.45,1.5)
# S5 낮은 가게 넷과 큰 흰 가전점
F,=path_faces([(-31.7,-10.8),(-39.25,-10.7)]);g=top(F);shops(F,.2,F.L-.2,3.,[('s',1),('s',1)],frame='zdo_blue',D=2.6);fascia(F,0,F.L,g+3.,g+4.4,'s1','zdo_blue',o=.4);F.q('zdo_lgrey',0,F.L,g+4.4,17.2,0,res=.3);P4('zdo_blue',[F.p(4.4,.05,g+4.4),F.p(6.6,.05,g+4.4),F.p(4.6,.05,17.2),F.p(2.8,.05,17.2)],None);P4('zdo_yel',[F.p(6.6,.06,g+4.4),F.p(7.,.06,g+4.4),F.p(5.,.06,17.2),F.p(4.6,.06,17.2)],None);pic(F,'drug',1.7,12.,2.8,o=.15,lit=True);cap(F,17.2,.3,'zdo_lgrey');blade(F,.3,8.6,6.,'v9',.3,1.1)
F,=path_faces([(-25.8,-10.65),(-31.7,-10.8)]);g=top(F);C_=[F.p(F.L*t,.06+.55*sin(np.pi*t),0)[:2] for t in np.linspace(0,1,7)];shop(F,0,F.L,3.4,'d');pic(F,'s20',F.L/2,g+2.3,.5,o=.1,frame=None)
for c0,c1 in zip(C_,C_[1:]):K_=Face(c0,c1);K_.box('zdo_blue',0,K_.L,-.7,0,g+3.4,g+5.2,'fb',.25);K_.q('zdo_gl0',0,K_.L,g+5.2,g+7.8,-.1);[K_.box('zdo_lgrey',x-.03,x+.03,-.1,0,g+5.2,g+7.8,'flr') for x in np.linspace(.1,K_.L-.1,4)];K_.box('zdo_blue',0,K_.L,-.7,0,g+7.8,19.6,'fbt',.25);[K_.box('zdo_dkm',0,K_.L,0,.02,z,z+.03,'f') for z in(14.6,16.8)]
fascia(F,.7,5.2,16.2,18.,'s15','zdo_redp',o=.75) 
F,=path_faces([(-14.75,-10.55),(-25.8,-10.65)]);g=top(F);shops(F,0,F.L,3.4,[('d',.9),('w',1.1),('s',1.1)],pil='zdo_lgrey',pw=.2)
F.box('zdo_lime',0,3.2,-.05,.1,g+3.4,19.6,'fr',.3,3.);pic(F,'s8',1.6,g+3.7,.4,o=.12,frame=None);[panes(F,.5,2.7,g+5.6+j*3.,g+7.4+j*3.,2,.12,(.5,.2,.3,0)) for j in range(3)];pic(F,'p11',1.6,15.4,3.,o=.15)
curtain(F,3.2,7.2,g+3.4,g+7.,3,1,('zdo_gl0','zdo_gl1'),'zdo_lgrey');F.q('zdo_wpan',3.2,7.2,g+7.,19.6,.0,res=.3,uvm=3.);pic(F,'p8',5.2,14.4,3.,o=.05,frame=None);fascia(F,7.2,F.L,g+3.4,g+6.6,'s1','zdo_blue',o=.5,k=.5);F.q('zdo_grey',7.2,F.L,g+6.6,19.6,0,res=.3);panes(F,7.8,F.L-.5,g+7.6,g+10.,3,.03,(.5,.2,.2,.1));panes(F,7.8,F.L-.5,g+11.,g+13.4,3,.03,(.5,.2,.2,.1));cap(F,19.6,.3,'zdo_lgrey');blade(F,7.4,10.,7.,'v4',.3,1.2)
F,G=path_faces([(33.2,-10.6),(-14.75,-10.55),(-14.75,-24.)]);H_=37.8;G.q('zdo_wpan',0,G.L,16.9,H_,0,res=.5,uvm=3.);n=12;w=F.L/n
for k in range(n):
    g=gz(F,(k+.5)*w);sk='wgwpgwwgwpgw'[k];F.box('zdo_wpan',k*w,k*w+.6,-.3,.0,g-.4,g+4.3,'flr',.3,3.);F.box('zdo_wpan',(k+1)*w-.6,(k+1)*w,-.3,.0,g-.4,g+4.3,'flr',.3,3.);shop(F,k*w+.6,(k+1)*w-.6,3.5,sk,k,g);F.q('zdo_wpan',k*w+.6,(k+1)*w-.6,g+3.5,g+4.3,0,res=.3,uvm=3.);F.q('zdo_wpan',k*w,(k+1)*w,g+4.3,H_,0,res=.4,uvm=6.)
for u in np.arange(w,F.L-1,w):F.box('zdo_grey',u-.02,u+.02,0,.015,10.,H_,'f')
cap(F,H_,.4,'zdo_white');[fascia(F,u-2.6,u+2.6,g+4.5,g+5.5,k,'zdo_redp',o=.15) for u,k in((8.,'s20'),(24.,'s20'),(40.,'s20'))];pic(F,'s20',9.,21.,2.2,o=.3,lit=True,frame=None);[(F.box('zdo_redp',u-2.6,u+2.6,0,.4,22.,27.2,'flrtb',.4),pic(F,'b7',u,22.4,4.4,o=.42,lit=True,frame=None)) for u in(33.,39.4)];pic(F,'b3',27.,21.,5.,o=.3,lit=True)
G,=path_faces([(33.2,-50.),(33.2,-10.6)]);gs_=[gz(G,G.L*(j+.5)/8) for j in range(8)]
for j in range(8):a,b=G.L*j/8,G.L*(j+1)/8;shop(G,a+.4,b-.4,3.5,'wpgwpwgw'[j],j+3,gs_[j]);[G.box('zdo_wpan',x0,x1,-.3,0,gs_[j]-.4,gs_[j]+3.5,'flr',.3,3.) for x0,x1 in((a,a+.4),(b-.4,b))];G.q('zdo_wpan',a,b,gs_[j]+3.5,H_,0,res=.5,uvm=6.)
pic(G,'s20',G.L-8,20.,1.8,o=.3,lit=True,frame=None)
# S6 돌벽과 둥근 유리 창의 보석점
P=[(63.,-10.8),(57.3,-10.8),(45.2,-10.8)]+arcfit((45.2,-10.8),(42.,-10.8),(42.,-14.),4)[1:]+[(41.6,-44.)];FS_=path_faces(P)
F=FS_[0];g=top(F);shop(F,.4,F.L-.4,4.,'l');[F.box('zdo_dkm',a,b,-.1,.2,g-.4,20.,'flr') for a,b in((0,.4),(F.L-.4,F.L))];F.box('zdo_dkm',.4,F.L-.4,-.1,.1,g+4.,20.,'fb');[F.box('zdo_gold',.7+j*.62,.7+j*.62+.4,.1,.16,g+4.8+k*1.6,g+6.1+k*1.6,'flrtb') for j in range(8) for k in range(5)];gridf(F,0,F.L,20.,37.2,2,5,.7,1.2,.25,'zdo_lime',topz=38.)
for F in FS_[1:]:
    g=gz(F,F.L/2);n=max(1,int(round(F.L/3.)));w=F.L/n
    for k in range(n):
        a,b=k*w,(k+1)*w;p_=min(.5,w*.2);[F.box('zdo_lime',x0,x1,-.3,.15,g-.4,37.,'flr',.35,3.) for x0,x1 in((a,a+p_),(b-p_,b))];shop(F,a+p_,b-p_,4.4,'w' if k%2 else 'g',k,g,frame='zdo_lgrey',D=1.8);F.box('zdo_lime',a+p_,b-p_,-.3,.1,g+4.4,g+5.8,'fbt',.3,3.)
        z0=g+5.8;fh=(36.4-z0)/8
        for j in range(8):z=z0+j*fh;panes(F,a+p_,b-p_,z,z+fh-1.05,1 if w<2 else 2,-.25,(.4,.4,.15,.05),('zdo_glb','zdo_gl1'));F.box('zdo_lime' if j!=7 else 'zdo_lime',a+p_,b-p_,-.28,.05,z+fh-1.05,z+fh,'fbt',.35,3.);F.q('zdo_dkm',a+p_,b-p_,z,z+fh,-.28)
    cap(F,38.,1.6,'zdo_lime',.18)
fascia(FS_[1],3.,9.,g+4.55,g+5.65,'s18','zdo_lime',lit=False,o=.17);G=FS_[1];q=G.p(G.L-.6,.9,g+3.8);B.lathe('zdo_grn',*q[:2],[(.42,q[2]-.1),(.42,q[2]+.75)],20);[Face(G.p(G.L-.6-s*.3,.9+s*.0,0)[:2],G.p(G.L-.6+s*.3,.9,0)[:2]) for s in(1,)]
K_=Face(G.p(G.L-1.,1.34,0)[:2],G.p(G.L-.2,1.34,0)[:2]);K_.pan('clock',.4,.7,.7,g+3.75,o=.0,frame=None)
# 골목 끝 막힌 틈
[Face(a,b).box('zdo_btile',0,Face(a,b).L,-.2,0,3.,8.,'ft',.3,3.) for a,b in(((66.,-14.5),(63.,-14.5)),((137.2,-15.),(135.9,-15.)))]
# S7 작은 네모 창이 흩어진 흰 백화점
F,=path_faces([(135.95,-12.7),(66.,-12.8)]);H_=43.
xa=[(135.95-(EX[0][1]+EX[0][3]/2+.3+EX[0][3]),135.95-(EX[0][1]+EX[0][3]/2+.3)),(135.95-(EX[1][1]+EX[1][3]/2+.3+EX[1][3]),135.95-(EX[1][1]+EX[1][3]/2+.3))]
E_=sorted([0,F.L]+[v for q in xa for v in q]);seg_=[(E_[0],E_[1]),(E_[2],E_[3]),(E_[4],E_[5])]
for s0,s1 in seg_:
    n=max(1,int(round((s1-s0)/5.4)));w=(s1-s0)/n
    for k in range(n):g=gz(F,s0+(k+.5)*w);F.box('zdo_grey',s0+k*w,s0+k*w+.4,-.2,.1,g-.4,g+5.4,'flr',.3);F.box('zdo_grey',s0+(k+1)*w-.4,s0+(k+1)*w,-.2,.1,g-.4,g+5.4,'flr',.3);shop(F,s0+k*w+.4,s0+(k+1)*w-.4,4.6,'wgwwgpw'[(k+int(s0))%7],k+int(s0),g);F.box('zdo_grey',s0+k*w+.4,s0+(k+1)*w-.4,-.1,.06,g+4.6,g+5.4,'fb',.3)
for a,b in xa:g=gz(F,(a+b)/2);F.box('zdo_grey',a-.0,b,-.2,.1,g+2.9,g+5.4,'fb',.3);[F.box('zdo_dkm',a-.6,b+.6,.02,.5,g+5.5+j*.42,g+5.75+j*.42,'fbt') for j in range(11)];F.box('zdo_white',a-.2,b+.2,.1,.9,g+3.,g+4.2,'flrtb',.3);blade(F,b+.35,g+3.2,1.7,'metro',.9,1.7)
g0=4.95
for k in range(14):
    a,b=F.L*k/14,F.L*(k+1)/14;F.q('zdo_wpan',a,b,g0+5.1,H_,0,res=.4,uvm=4.);F.box('zdo_dkm',a,b,-.02,.05,g0+5.0,g0+5.2,'fb')
    for j in range(9):
        z=g0+7.4+j*3.55
        for t in range(2):
            u=a+(t+.5)*(b-a)/2+(.0 if j%2 else .0)
            if u<F.L-.5:F.box('zdo_lgrey',u-.30,u+.30,0,.05,z-.30,z+.30,'flrtb');F.q('zdo_gl0',u-.23,u+.23,z-.23,z+.23,.055,sub=(1,1))
cap(F,H_,.5,'zdo_white');pic(F,'mv',30.,17.,14.,o=.5,lit=True);F.box('zdo_blk',2.,4.6,0,.9,12.,40.,'flrtb',.4);pic(F,'v2',3.3,14.,9.,o=.92,lit=True,frame=None);pic(F,'b0',52.,g0+6.,4.4,o=.3,lit=True)
for a,b in((22.,28.),(44.,50.)):curtain(F,a,b,g0+5.4,g0+9.4,3,1,('zdo_glg','zdo_gl1'),'zdo_lgrey',(.1,.2,0,.7),.1)
# S8 흰 띠가 둥글게 도는 은행 건물
P=[(154.9,-46.),(154.8,-24.)]+arcfit((154.8,-24.),(153.8,-20.8),(150.4,-17.9),3)[1:]+arcfit((149.,-16.7),(145.6,-12.6),(142.,-12.42),4)+[(137.25,-12.4)];FS_=path_faces(P)
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);shops(F,0,F.L,4.2,[('g' if j%2==0 else 'w',1) for j in range(max(1,int(F.L/4)))],frame='zdo_lgrey');F.box('zdo_btile',0,F.L,-.1,.35,g+4.2,g+5.8,'fbt',.3,3.);curtain(F,0,F.L,g+5.8,g+9.,max(1,int(F.L/1.8)),1,('zdo_glg','zdo_gl1'),'zdo_lgrey',(.15,.25,0,.6),.06);z0=g+9.;nz=7;fh=(34.4-z0)/nz
    for j in range(nz):a=z0+j*fh;F.box('zdo_white',0,F.L,-.35,.25,a,a+fh*.48,'fbt',.3,2.);panes(F,0,F.L,a+fh*.48,a+fh,max(1,int(F.L/1.4)),-.3,(.6,.25,.12,.03));F.q('zdo_dkm',0,F.L,a+fh*.48,a+fh,-.33)
    F.box('zdo_white',0,F.L,-.6,.25,34.4,35.7,'fbtk',.4,2.)
F=FS_[-1];blade(F,F.L-.3,11.,17.,'v13',.35,1.6);fascia(FS_[5],0.,FS_[5].L,9.2,10.,None,'zdo_redp',o=.36)
# S9 흰 세로 살 상자와 나무 띠, 둥근 시계(사거리 동남쪽)
FS_=path_faces([(204.7,-11.1),(188.8,-10.9),(177.6,-21.6),(177.5,-44.3)])
for i,F in enumerate(FS_):
    g=gz(F,F.L/2);shops(F,0,F.L,4.,[('w' if j%2 else 'g',1) for j in range(max(1,int(F.L/4.6)))]);curtain(F,0,F.L,g+4.,g+6.4,max(1,int(F.L/2)),1,('zdo_glg','zdo_gl1'),'zdo_lgrey',(.2,.3,0,.5),.06);F.q('zdo_wood',0,F.L,g+6.4,g+13.,.05,res=.3,uvm=4.);F.h('zdo_wood',0,F.L,-.05,.05,g+6.4,True);F.box('zdo_dkm',0,F.L,-.1,.0,g+13.,g+13.4,'f');F.q('zdo_gl0',0,F.L,g+13.4,36.2,-.2,sub=(max(1,int(F.L/3)),1))
    for j in range(6):z=g+13.4+j*3.15;F.box('zdo_grey',0,F.L,-.2,-.05,z-.1,z+.1,'ftb');fins(F,(.3 if j%2 else 0),F.L-(0 if j%2 else .3),z,min(z+3.15,36.6),.62,.18,.16,'zdo_white',-.1)
    cap(F,37.,.5,'zdo_white',.15)
F=FS_[1];pic(F,'clock',F.L/2,g+7.6,4.,o=.12,frame=None);pic(FS_[0],'b3',8.,g+7.2,5.,o=.2,lit=True);pic(FS_[2],'p5',4.,g+7.2,5.,o=.2,lit=True)
# ---------- 파출소
z=float(Fz(185,12));c_=np.array(orient(KB).exterior.coords)
for a,b in zip(c_,c_[1:]):F=Face(a,b);F.q('zdo_lgrey',0,F.L,z-.3,z+5.4,0,res=.2);F.box('zdo_grey',-.1,F.L+.1,-.3,.15,z+3.1,z+3.4,'fbt');F.q('zdo_gl1',.4,F.L-.4,z+.9 if F.n[1]>0 else z+.05,z+2.5,.02);pic(F,'koban',F.L/2,z+3.6,.5,o=.05,lit=True)
sheet('zdo_grey',KB,z+5.4)
# ---------- PLATEAU 벽: 직접 만든 앞면을 뺀 나머지
exec(compile("\n".join(l for l in open(ZDIR+'/walls.py')),'walls','exec'))
