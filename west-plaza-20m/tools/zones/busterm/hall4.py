# ==================== 대합실 안
BD=box(45.05,-123.,47.7,-87.45).union(box(44.4,-115.4,47.7,-96.55))
def hfn(s,n,a,b):
    L=np.hypot(*(b-a))
    if s<32.7 and n<-91.9:return None
    if abs(n+74.2)<.35 and 36<s<40.2 and L>3:return None
    if abs(n+74.2)<.35 or abs(n+140.8)<.3 and s<45:
        return None
    if abs(s-54.8)<.3 and -128.5<n<-126.4 and L<2.2:return None
    if STORE.buffer(.12).contains(Point(s,n)):return ('zb_cream',(2.4,2.4),0,HC4)
    if 44<s<48 and -123<n<-87.4:return None
    return ('zb_wood',(2.4,2.4),0,HC4)
rngw(HALL,hfn,.15)
for a,b,n,h in((35.6,36.06,-74.3,-1),(40.06,41.3,-74.3,-1),(36.,38.,-140.8,1),(40.2,43.8,-140.8,1)):wall('zb_wood',(a,n),(b,n),0,HC4,(0,h),.15,2.4)
for a,b,n in((36.06,40.06,-74.3),(38.,40.2,-140.8)):
    for h in(1,-1):wall('zb_white',(a,n+(.1 if h>0 else -.1)*1),(b,n+(.1 if h>0 else -.1)*1),2.35,HE if n>-100 and h>0 else HC4,(0,h),.2,3.,False)
    for x in(a+.03,(a+b)/2-1.0 if b-a>3 else b-.03,(a+b)/2+1.0 if b-a>3 else b-.03,b-.03):bx('zb_hub',x-.03,x+.03,n-.05,n+.05,0,2.35,'NSEW')
    q4('zb_hub',[(a,n-.1,2.35),(b,n-.1,2.35),(b,n+.1,2.35),(a,n+.1,2.35)],(0,0,-1))
F=FR(54.72,-127.45,'W',0);F.box('zb_dk',-1.,1.,-.04,0,0,2.4,'xXyZ',res=.2);F.quad('zu_glassd',(-.94,-.045,.05),(1.88,0,0),(0,0,2.25),uv=(0,0,.5,.6));solid((54.75,-126.4),(54.75,-128.5),0,2.5)
# 발권 창구: 밝은 띠, 시각표, 번호
F=FR(44.42,-105.97,'W',0);w=9.35
F.box('zb_cream',-w,w,-.0,.5,0,1.02,'xXy',res=.15,uvm=2.4);F.box('zb_white',-w,w,-.12,.6,1.02,1.08,'xXyzZ');F.quad('zb_wood',(-w,3.0,0),(2*w,0,0),(0,0,HC4),uvm=2.4,res=.2);F.box('zb_brown',-w,w,-.02,.3,2.35,HC4,'xXyz',res=.3)
F.quad('zb_atlit',(-w+.1,2.96,1.55),(2*w-.2,0,0),(0,0,.42),uv=AB['strip'],sub=(12,1));ab(F,'count',6.4,2.62,3.6,.6,-.03,True)
for i in range(4):ab(F,('dep','dep2')[i%2],-7.6+i*3.05,2.33,2.95,.92 if 0 else .93,-.05,True,(3,1))
flat('zb_ddk',box(44.45,-115.35,47.45,-96.6),.01,True,.3,3.6) if 0 else None
for i,x in enumerate(np.arange(-8.2,8.5,2.05)):
    F.box('zb_brown',x-1.05,x-1.0,-.35,.4,.0,2.1,'xXyYZ') if i in(0,4,8) else None;F.box('zb_dk',x-.28,x+.28,.62,.66,1.3,1.62,'xXyYzZ');F.quad('ledblue',(x-.25,.612,1.33),(.5,0,0),(0,0,.26));F.box('zb_dk',x-.25,x+.25,1.5,1.95,.45,.5,'xXyYzZ');F.box('zb_dk',x-.25,x+.25,1.95,2.0,.5,1.0,'xXyYZ')
    ab(F,'plate',x+.72,1.08,.22,.22,-.06)
for i in range(4):q4('zb_grid',[(44.5,-96.6-4.7*i,HC4-.01),(47.4,-96.6-4.7*i,HC4-.01),(47.4,-101.3-4.7*i,HC4-.01),(44.5,-101.3-4.7*i,HC4-.01)],(0,0,-1),.3,None,2.4);LAMPS.append((*C(46.2,-99.-4.7*i),HC4-.1,8))
q4('zb_stone',[(44.45,-96.6,.005),(47.4,-96.6,.005),(47.4,-115.4,.005),(44.45,-115.4,.005)],(0,0,1),.3,None,3.6);solid((44.3,-96.6),(44.3,-115.4),0,2.4);sol(BD)
for v,h in((-96.6,-1),(-115.4,1)):wall('zb_wood',(44.4,v),(47.6,v),0,HC4,(0,h),.2,2.4,False)
# 자동발매기 벽(위 갈색 판, 화면, 기계)
def tickwall(u,v0,v1,n,z1=HC4):
    L=v0-v1;F=FR(u,(v0+v1)/2,'W',0);w=L/2;F.box('zb_cream',-w,w,0,.1,0,2.05,'y',res=.15,uvm=2.4);F.box('zb_brown',-w,w,-.06,.1,2.05,z1,'xXyz',res=.3);F.box('steel',-w,w,-.34,0,.78,.83,'xXyzZ');F.box('zb_cream',-w,w,-.28,0,0,.78,'xXy',res=.2,uvm=2.4)
    ab(F,'tick',-w+1.9 if L>6 else 0,2.45,3.4 if L>6 else min(3.,L-.4),asp('tick',3.4 if L>6 else min(3.,L-.4)),-.07,True)
    if L>7:ab(F,'dep',w-2.6,2.15,2.2,1.08,-.09,True,(2,1));ab(F,'dep2',w-.0-1.2+.0,2.15,2.2,1.08,-.09,True,(2,1)) if 0 else None
    for i in range(n):x=-w+(i+.5)*L/n;F.quad('zb_atlit',(x-.36,-.16,.84),(.72,0,0),(0,.10,.96),uv=AB['mach' if i<2 else 'mach2'],sub=(2,2));F.box('zb_cream',x-.42,x+.42,-.13,0,.83,1.85,'xXZ');ab(F,'ev',x,1.9,.01,.01) if 0 else None
    solid((u-.36,v0),(u-.36,v1),0,2.2)
tickwall(45.05,-88.,-96.5,6);tickwall(45.05,-115.5,-122.9,5);sol(box(44.6,-96.5,45.1,-88.));sol(box(44.6,-122.9,45.1,-115.5));wall('zb_wood',(45.05,-123.),(47.6,-123.),0,HC4,(0,-1),.15,2.4);wall('zb_wood',(45.05,-87.5),(47.6,-87.5),0,HC4,(0,1),.15,2.4)
# 바닥 안내선: 노란 유도 블록과 네 색 줄(사진)
def gl(pts,off=0.):
    tacb(pts,m='zu_tac')
    for i,k in enumerate('DCAB'):
        for a,b in zip(pts,pts[1:]):
            a_,b_=np.array(a,float),np.array(b,float);d=(b_-a_)/np.hypot(*(b_-a_));o=np.array([d[1],-d[0]])*(.24+.13*i+off);strip('zb_'+k,tuple(a_+o-d*.0),tuple(b_+o+d*.0),.12,cst(0),3.,dz=.006,res=.6)
gl([(42.6,-138.),(42.6,-88.)]);gl([(38.,-74.8),(38.,-86.),(42.6,-88.)][:2]);gl([(42.6,-105.9),(32.8,-105.9)]);gl([(42.6,-95.5),(32.8,-95.5)]);gl([(42.6,-124.6),(32.8,-124.6)]);tacb([(38.,-86.),(42.6,-88.)],m='zu_tac');tacb([(39.1,-140.5),(39.1,-138.),(42.6,-138.)],m='zu_tac')
for u,v,k,d in((41.4,-100.,'fC8','N'),(41.4,-112.,'fA2','S'),(41.4,-118.,'fD11','N')):fl(k,u,v,d,.7)
# 나무 모양 기둥이 있는 의자
def treeseat(v0,v1,u=36.6,seed=1):
    rg=np.random.default_rng(seed);L=v0-v1;w=.55;bx('zt_cumaru',u-w,u+w,v1,v0,.40,.46,'NSEWT',.15,1.);bx('zb_wood',u-w+.12,u+w-.12,v1+.12,v0-.12,0,.40,'NSEW',.2,2.4);bx('zt_ivy',u-.16,u+.16,v1+.4,v0-.4,.46,.60,'NSEWT',.2,1.8);cover(box(u-.2,v1+.4,u+.2,v0-.4),lambda a,b:0*a+.60,'zt_ivy',60.,.10,.12,seed)
    for i in range(int(L/.8)):
        v=v0-.6-i*.8;x,y=C(u,v);m=('zb_wood','zt_cumaru','zb_cream')[i%3];lean=rg.uniform(-.25,.25,2);t=np.array([x+lean[0],y+lean[1]]);B.tube(m,[(x+lean[0]*k,y+lean[1]*k,.55+(HC4-.55)*k) for k in(0,.07,.3,.6,.93,1)],.045,8)
        for k in range(2):z=rg.uniform(1.1,1.9);p=np.array([x,y])+lean*(z-.5)/2.8;a=rg.uniform(0,6.28);B.tube(m,[(p[0]+np.cos(a)*.42*k,p[1]+np.sin(a)*.42*k,z+(HC4-z)*k) for k in(0,.12,.4,.7,.93,1)],.03,7)
    g=box(u-w-.02,v1-.02,u+w+.02,v0+.02);sol(g);c=np.array(g.exterior.coords);[solid(p,q,0,1.9) for p,q in zip(c,c[1:])]
for a,b,s in((-97.8,-103.8,1),(-108.4,-114.4,2),(-116.4,-122.4,3),(-127.,-132.,4),(-87.,-93.4,5)):treeseat(a,b,37.2,s)
for u,v in((34.2,-99.),(34.2,-101.2),(34.2,-109.2),(34.2,-111.4),(34.2,-113.6),(34.2,-118.2),(34.2,-120.4),(34.2,-128.),(34.2,-130.4),(39.6,-129.),(39.6,-131.2),(37.4,-79.8+0),(37.4,-82.2)):
    if u==37.4:u=40.2 if v<-79 else u
    a,b=(u-1.0,v),(u+.95,v);bench(a,b,'zt_cumaru',.44,.42,'zt_cumaru')
for u,v in((49.6,-120.4),(49.6,-122.6),(52.6,-120.4),(52.6,-122.6)):bench((u-1.1,v),(u+1.1,v),'zt_cumaru',.44,.42,'zt_cumaru')
# 띠 울타리(발권 창구 앞)
for v in(-98.6,-101.6,-104.6,-107.4,-110.4,-113.):
    a,b=(43.2,v),(41.0+2.2 if 0 else 43.95,v)
for v0,v1 in((-98.,-103.),(-108.,-113.4)):
    ps=np.linspace(v0,v1,4);[B.lathe('steel',*C(43.35,v),[(.16,0),(.16,.02),(.025,.05),(.025,.92),(.04,.95),(.001,.96)],14) for v in ps];[q4('zb_rdl',[(43.35+o,a,.84),(43.35+o,b,.84),(43.35+o,b,.90),(43.35+o,a,.90)],(s,0,0)) for a,b in zip(ps,ps[1:]) for o,s in((.004,1),(-.004,-1))];solid((43.35,v0),(43.35,v1),0,1.8);sol(box(43.27,v1-.1,43.43,v0+.1))
# 매단 안내
for u,v,d,k,k2 in((39.6,-92.,'N','count','tick'),(39.6,-116.6,'S','count','tick'),(39.4,-126.,'N','dn2','wait'),(39.1,-138.4,'N','dn2','wait'),(39.,-78.,'N','wait','count')):hb(u,v,d,k,3.4 if k!='dn2' else 3.2,2.5,HC4,k2)
hb(51.,-126.,'W','wc',.6,2.5,HC4,'wc');wb(41.35,-78.,'W','map',1.1,1.5,True);wb(35.55,-80.,'E','rule',1.2,.8,True) if 0 else None;wb(41.3,-76.,'W','plate',1.2,.9,True)
# 위층으로 가는 에스컬레이터 셋(위쪽은 막아 둠)
for i in range(3):
    uc=44.6+i*1.45
    with frame((uc,-131.75),-90.):
        n=30;p0=1.3;dz=.18
        q4('zu_plate',[(0,-.46,.012),(p0,-.46,.012),(p0,.46,.012),(0,.46,.012)],(0,0,1),.2,None,.5)
        for j in range(n):s=p0+j*.32;z=j*dz;q4('msteel',[(s,-.46,z),(s,.46,z),(s,.46,z+dz),(s,-.46,z+dz)],(-1,0,0));q4('blackm',[(s,-.46,z+dz),(s+.32,-.46,z+dz),(s+.32,.46,z+dz),(s,.46,z+dz)],(0,0,1))
        for t in(-1,1):
            zl=lambda s:max(0,(s-p0)*.5625)
            for a,b in zip((0,p0,4.,7.,10.),(p0,4.,7.,10.,11.9)):q4('steel',[(a,t*.48,zl(a)),(b,t*.48,zl(b)),(b,t*.48,zl(b)+.95),(a,t*.48,zl(a)+.95)],(0,-t,0),.3);q4('steel',[(a,t*.70,-.0),(b,t*.70,0),(b,t*.70,zl(b)+.95),(a,t*.70,zl(a)+.95)],(0,t,0),.3);q4('zu_grey',[(a,t*.48,zl(a)+.95),(b,t*.48,zl(b)+.95),(b,t*.70,zl(b)+.95),(a,t*.70,zl(a)+.95)],(0,0,1))
            B.tube('blackm',M([(.05,t*.59,.2),(-.12,t*.59,.6),(.1,t*.59,.98),(p0,t*.59,1.),(11.8,t*.59,zl(11.8)+1.)]),.045,8);q4('steel',[(0,t*.48,0),(0,t*.70,0),(0,t*.70,.95),(0,t*.48,.95)],(-1,0,0))
    closed((uc-.5,-131.6),(uc+.5,-131.6),cst(0))
bx('zb_wood',43.75,48.15,-143.9,-131.7,HC4,6.4,'',None);[wall('zb_wood',a,b,HC4 if h!=(0,1) else 0,6.6,h,.3,2.4,False) for a,b,h in(((43.75,-131.7),(43.75,-143.9),(1,0)),((48.2,-131.7),(48.2,-143.9),(-1,0)),((43.75,-131.7),(48.2,-131.7),(0,-1)))];wall('zb_wood',(43.75,-143.85),(48.2,-143.85),0,6.6,(0,1),.3,2.4,False);flat('zb_cpan',box(43.75,-143.9,48.2,-131.7),6.6,False,.3,3.6);[LAMPS.append((*C(46.,v),6.4,8)) for v in(-134.,-138.,-142.)];sol(box(43.75,-143.9,48.2,-131.6));wall('zb_wood',(43.78,-131.7),(43.78,-140.8),0,HC4,(-1,0),.2,2.4)
# 편의점(이름은 지어낸 것)
F=FR(52.6,-131.7,'N',0);w=2.2;F.box('zb_cream',-w,-1.35,-.12,.12,0,2.35,'xXyY',res=.15,uvm=2.4);F.box('zb_cream',1.35,w,-.12,.12,0,2.35,'xXyY',res=.15,uvm=2.4);F.box('zb_cream',-w,w,-.14,.12,2.35,HC4,'xXyYz',res=.15,uvm=2.4);ab(F,'store',0,2.33,3.9,.52,-.2,True);F.box('zb_white',-1.98,1.98,-.19,-.14,2.3,2.88,'xXyzZ')
for x in(-1.5,-.5,.5,1.5):F.quad('zb_stage',(x-.42,-.146,2.93),(.84,0,0),(0,0,.32))
for a,b in(((50.4,-131.7),(51.25,-131.7)),((53.95,-131.7),(54.8,-131.7))):solid(a,b,0,2.4);sol(box(a[0],-131.85,b[0],-131.55))
flat('zu_glassd',box(0,0,.1,.1),0) if 0 else None
def pp(name,u,v,d,back=True):putp(name,u,v,d,0.,back)
for v in(-133.6,-135.5,-137.4,-139.3,-141.2):pp('cooler' if v<-138 else 'shelf_drink',54.72,v,'W')
for u,v,k in((52.3,-136.6,'gondola'),(52.3,-139.6,'gondola')):pp(k,u,v,'E',False)
for v in(-138.,-140.2):pp('shelf_snack',48.35,v,'E')
pp('register',50.95,-134.2,'E') if 1 else None
for u in(50.4,53.):
    for v in(-134.,-138.,-142.):
        if STORE.buffer(-.4).contains(Point(u,v)):LAMPS.append((*C(u,v),HC4-.15,8))
pp('bins_3',51.3,-130.9+.0,'W') if 0 else None
# 물품 보관함, 자판기
for i in range(4):pp('locker_6',47.62 if 0 else 49.,-118.95,'S') if 0 else None
for u in(56.,57.):pass
for i,v in enumerate((-134.6,-136.4,-138.2)):pp('locker_%d'%(6,8,6)[i],54.98,v,'E')
for u,k in((20.3,'vending_white'),(21.5,'vending_red')):pp(k,u,-152.45 if 0 else -149.95 if 0 else -152.4,'N') if 0 else None
for u,k in((-22.4,'wc'),(23.6,'wc')):pass
wb(22.35,-147.,'W','wc',2.3,.75,True) if 0 else None;wb(33.,-152.4,'N','map',1.,1.6,True);wb(43.,-152.2,'N','scr',1.,2.4,True);wb(27.,-149.98,'S','dn2',2.2,1.8,True) if 0 else None;wb(36.5,-141.02,'S','count',2.45,1.4 if 0 else 2.,True)
liftd(-32.8,-151.88,'N');liftd(18.2,-152.95,'N');liftd(-53.35,-76.9,'E')
sol(box(43.7,-114.,44.5,-97.4))                                                            # 창구 바로 앞의 좁은 자리
