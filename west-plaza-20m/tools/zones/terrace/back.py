# ==================== 6. 둘레: 버스 터미널 남쪽 면, 높은 건물, 선로, 하늘
def layers(a,b,h,top,um=8.):
    a,b=np.array(a,float),np.array(b,float);n=np.array(h,float);W=lambda m_,z0,z1,o,uu:fac(m_,tuple(a+n*o),tuple(b+n*o),z0,z1,h,uu,10.,.8)
    W('zu_glassb',6.1,9.8,-3.,(5.2,3.6));W('zu_white',9.8,10.6,0,3.);W('zu_slit',10.6,12.4,-1.2,(9.,1.8));W('zu_white',12.4,13.,0,3.);W('zu_glassa',13.,16.4,-.3,(5.2,3.4));W('zu_white',16.4,top,0,3.)
    for z,o0,s in((9.8,-3.,-1),(10.6,-1.2,1),(12.4,-1.2,-1),(13.,-.3,1)):
        for p,q in split(a,b,10.):q4('zu_white' if s<0 else 'zu_dgrey',[(*(p+n*o0),z),(*(q+n*o0),z),(*q,z),(*p,z)],(0,0,s),.8)
if not BUS:   # 위층 구역이 있으면 남쪽 벽과 계단탑은 그쪽이 만든다
    layers((-57.6,-150.),(13.,-150.),(0,-1),18.4);layers((13.,-150.),(58.4,-150.),(0,-1),20.4)
    wall('zu_white',(58.4,-150.),(58.4,-118.),6.1,20.4,(1,0),1.,3.,False,step=10.)
    # 남쪽 계단탑과 바깥 에스컬레이터 지붕(사진의 흰 계단)
    bx('zu_white',-12.,1.,-155.,-150.,13.,16.8,'NSEWT',.6,3.);bx('zu_glassb',-11.,0.,-155.05,-155.,13.6,16.,'S',None,(5.2,3.6))
    for i in range(2):
        a,b=((-34.,-154.5,6.1),(-20.,-154.5,13.)) if i==0 else ((-19.,-153.,13.),(-13.,-153.,16.4))
        for z,m_ in((-.5,'zu_white'),(.0,'zu_white')):q4(m_,[(a[0],a[1]-1.6,a[2]+z),(b[0],a[1]-1.6,b[2]+z),(b[0],a[1]+1.4,b[2]+z),(a[0],a[1]+1.4,a[2]+z)],(0,0,1 if z==0 else -1),.6)
        for v,h in((a[1]-1.6,-1),(a[1]+1.4,1)):q4('zu_white',[(a[0],v,a[2]-.5),(b[0],v,b[2]-.5),(b[0],v,b[2]+.1),(a[0],v,a[2]+.1)],(0,h,0),.6);[q4('kglasst',[(a[0],v+.01*s,a[2]+.1),(b[0],v+.01*s,b[2]+.1),(b[0],v+.01*s,b[2]+1.2),(a[0],v+.01*s,a[2]+1.2)],(0,s,0)) for s in(1,-1)];B.tube('zt_metal',M([(a[0],v,a[2]+1.2),(b[0],v,b[2]+1.2)]),.04,6)
    # 3층 난간 안쪽의 화분 나무
    for i,(u,v) in enumerate(((-40.,-158.6),(-34.,-158.6),(-22.,-164.),(-14.,-164.),(6.,-164.),(20.,-164.),(34.,-164.))):x,y=C(u,v);B.lathe('zu_pot',x,y,[(.55,6.1),(.6,6.75),(.5,6.75),(.5,6.65)],16);clump(('zt_leaf','zt_leaf2')[i%2],(x,y,7.6),.8,1.1,130,np.random.default_rng(500+i),.15)
# 높은 탑의 남쪽 면과 아래층
bx('zu_wpanel',59.6,112.,-118.05,-118.,6.7,30,'S',1.2,(4.8,1.6),step=10.);bx('zu_glassd',60.6,111.,-117.05,-117.,30,34.5,'S',None,4.,step=20.);wall('zu_tower',(112.,-118.02),(59.6,-118.02),34.5,157.,(0,-1),4.,(16.,14.),False,157.,26.)
for u in np.arange(62,111,8.2):
    for z in(8.,14.6,21.2):bx('zu_tower',u,u+6.6,-118.15,-118.05,z,z+5.4,'S',None,(6.6,5.4))
bx('zu_wpanel',69.2,112.,-157.6,-118.,-8.,9.4,'SETW',1.,(4.8,1.6),step=10.)
# PLATEAU 상자
sys.path.insert(0,TD+'/..');import inside as INS                                       # 역 안으로 들어오는 배경 벽을 자름
GS={140:('zt_band',(8.,3.9)),425:('zt_tow',(8.,8.)),527:('zt_hotel',(8.,7.)),315:('zu_b2',(13.,14.)),378:None}
TP=np.array([(-70,-90),(-72,-150),(-73,-220),(-68,-290),(-66,-325),(0,-290),(60,-300),(67,-200),(0,-180),(-50,-165)],float)
for i,bk in enumerate(json.load(open(TD+'/blocks.json'))):
    p=np.array(bk['p']+bk['p'][:1],float);h=bk['z'];s=GS.get(bk['i']);k=(i*7+int(abs(p.mean(0)[0])))%6;k=3 if h>60 else k
    for a,b in zip(p,p[1:]):
        L=np.hypot(*(b-a))
        if L<1.:continue
        d=(b-a)/L;n_=np.array([d[1],-d[0]]);m_=(a+b)/2
        old=bk['old'] and not(n_@(np.array([0,-50.])-m_)<0 and np.hypot(m_[0],m_[1]+50)>90)
        if old or not ((TP-m_)@n_>0).any():continue
        mt,um=(s if s else('zu_b%d'%k,(L/max(1,round(L/13)),14.)));near=s is not None and L>8
        for t0,t1,zl in INS.split(C(*a),C(*b),-7.6+12.15,np.array(C(*n_))[:2]-np.array(C(0,0))[:2]):wall(mt,tuple(a+d*L*t0),tuple(a+d*L*t1),zl-12.15,h,n_,4. if near else None,um,False,h,24. if near else 1000.) if zl-12.15<h else None
    if bk['i'] in(140,425,527):flat('zt_roof',orient(PG(bk['p'])),h,True,6.,8.) if h<60 else None
# 가까운 높은 건물의 아래층
def lowr(P_,z0,z1,m,um,o):
    for a,b in zip(P_,P_[1:]):n=np.array(nrm_out(b,a));wall(m,tuple(np.array(a)+n*o),tuple(np.array(b)+n*o),z0,z1,tuple(n),.8,um,False,z1,8.)
lowr([(-85.2,-191.6),(-85.,-264.8)],.4,16.,'zt_curt',(8.,8.),.3);lowr([(-85.2,-191.6),(-85.,-264.8)],16.,17.4,'zu_ceilg',(2.4,2.4),2.2);[bx('zu_ceilg',-86.,-83.,v-1.5,v+1.5,1.6,16.,'NSEW',.8,(2.4,2.4)) for v in(-193.4,-263.)]
lowr([(-76.,-296.5),(-76.,-380.)],8.,9.6,'zu_white',3.,2.4);lowr([(-76.,-296.5),(-76.,-380.)],0.,8.,'zt_curt',(8.,8.),.3)
bx('zu_wpanel',-92.,-86.6,-265.,-255.5,1.5,6.,'NSET',.6,(4.8,1.6))
# 선로 쪽 바닥
_vf=420 if os.environ.get('SKY','0')=='1' else -420      # 이어진 모형에서는 고슈카이도 구역의 먼 땅이 v -420까지 깐다
q4('zu_far',[(-420,-560,-8.7),(420,-560,-8.7),(420,_vf,-8.7),(-420,_vf,-8.7)],(0,0,1),None,None,20.,sub=(20,24))
TR=PG([(-61.,-179.8),(64.,-179.8),(61.,-440.),(-34.,-440.),(-42.,-300.),(-48.,-250.),(-60.,-190.)]);v_,f_=tri(TR)
for g in [TR.intersection(box(u,-440.,u+16.,-150.)) for u in range(-64,72,16)]:
    for p in polys(g):
        for w in [p.intersection(box(-99,-440+i*20,99,-420+i*20)) for i in range(15)]:
            for y in polys(w):a,f=tri(y);B.addfix('zt_track',np.c_[C(a[:,0],a[:,1]),np.full(len(a),-7.6)],np.tile([0,0,1.],(len(a),1)),a/8.,f)
wall('zu_conc',(-61.,-179.8),(64.,-179.8),-7.6,-1.6,(0,-1),1.5,3.,False,step=16.) if 0 else None
def proof(u0,u1,v0,v1,z,m='zt_roof',tl=0.):bx(m,u0,u1,v1,v0,z-.35,z,'NSEWT',1.5,4.,step=8.);[bx('zu_grey',(u0+u1)/2-.12,(u0+u1)/2+.12,v-.12,v+.12,-7.6,z-.3,'NSEW') for v in np.arange(v0-6,v1,-14.)];bx('zu_conc',u0+.6,u1-.6,v1-4,v0,-7.6,-6.5,'NSEWT',1.5,3.,step=12.)
proof(5.,13.,-190.,-286.,-1.6);proof(24.,31.,-180.,-262.,-2.6);proof(38.,43.,-180.,-246.,-2.6);proof(-2.,3.,-186.,-248.,-2.8,'zu_pinks')
wall('zu_conc',(-61.2,-179.8),(-60.4,-195.),-7.6,1.6,(1,0),1.,3.,False,step=8.);[wall('zu_conc',a,b,-7.6,1.6,(1,0),1.,3.,False,step=8.) for a,b in(((-60.4,-195.),(-57.1,-216.)),((-57.1,-216.),(-50.6,-250.)),((-50.6,-250.),(-43.6,-283.)),((-41.4,-294.),(-41.4,-340.)))]
for v in np.arange(-200,-430,-28.):                                                       # 전차선 기둥
    a,b=float(np.interp(-v,[180,282,440],[-56,-38,-32])),55.
    for u in(a,-14.,16.,b):B.tube('zu_grey',M([(u,v,-7.6),(u,v,-.9)]),.14,6)
    for z in(-1.0,-1.8):B.tube('zu_grey',M([(a,v,z),(b,v,z)]),.06,5)
bx('zu_asph',52.,61.8,-440.,-181.,-7.6,-7.2,'TEW',2.,3.,step=20.)
gflat('zu_asph',PG([(-260,-78.4),(-88.4,-78.4),(-88.4,-340.),(-260,-340.)]),lambda u,v:-5.+0*np.asarray(u,float),res=None or 3.,cell=20.);wall('zu_conc',(-88.4,-340.),(-88.4,-78.4),-5.,1.6,(-1,0),1.5,3.,False,step=16.)
FIL=PG([(-88.4,-78.4),(-78.1,-78.4),(-79.9,-80.2),(-79.9,-99.),(-88.,-99.),(-88.,-135.7),(-88.4,-135.7)]);pave('zu_asph',FIL.difference(box(-84.4,-99,-80,-80.2)),cst(-.05),3.,1.,False);pave('zu_beige',PG([(-88.4,-247.),(-83.,-247.),(-83.,-256.),(-81.,-256.),(-81.2,-272.6),(-82.,-279.),(-88.4,-279.)]),cst(.6),3.6,.6,False);pave('zt_pavb',PG([(-88.4,-330.),(-57.,-330.),(-46.6,-334.),(-41.4,-316.),(-41.4,-340.),(-57.,-341.),(-57.,-400.),(-76.,-400.),(-76.,-345.),(-88.4,-345.)]).buffer(0),cst(.12),3.2,.8,False);pave('zu_beige',box(-101.,-345.,-76.,-283.4),cst(.1),3.6,2.,False)
for i,(u,v) in enumerate(((-66.,-338.),(-50.,-339.),(-62.,-352.),(-84.6,-104.))):tree(u,v,7.5,3.,130+i,'zt_leaf',0.,.2,.6)
for a,b in(((-88.4,-345.),(-41.4,-345.)),):wall('zu_conc',a,b,-7.6,.12,(0,-1),None,3.,False)
bed(PG([(-57.5,-343.5),(-57.5,-336.6),(-50.,-336.6),(-50.,-343.5)]),1.1,'zt_mosaic',1.,'zt_ivy',cov=6.,seed=60,zmin=0.);hedge(PG([(-57.,-343.),(-57.,-337.1),(-50.5,-337.1),(-50.5,-343.)]),1.,1.7,61);clump('zt_leaf',(*C(-55.,-339.5),2.9),1.9,.95,1100,np.random.default_rng(62),.16)
# 멀리 보이는 층층 탑(지어낸 모양. 자리만 대략)
for k,(r,z0,z1) in enumerate(((26.,-7.6,118.),(21.,118.,150.),(15.,150.,178.),(9.,178.,200.),(4.,200.,222.))):
    for f,(a,b) in zip('NW',(((97+r,-585+r),(97-r,-585+r)),((97-r,-585+r),(97-r,-585-r)))):wall('zt_tow',a,b,z0,z1,(0,1) if f=='N' else (-1,0),None,(8.,8.),False,z1,1000.)
B.tube('zu_grey',M([(97,-585,222.),(97,-585,246.)]),.9,6)
# 빛을 가리는 것(굽고 나면 뺀다): 이웃 구역의 벽
def shade():
    wall('zu_tmp',(-8.6,-131.3),(-.8,-131.3),-.1,3.8,(0,-1),.3,(1.8,1.6),False);wall('zu_tmp',(52.4,-109.2),(67.7,-109.2),-.1,4.,(0,-1),.3,(1.8,1.6),False);bx('zu_tmp',-57.6,58.4,-146.,-71.,6.2,18.,'NEWT',None,3.)
    wall('zu_tmp',(-57.55,-146.),(-57.55,-150.),6.2,18.,(-1,0),None,3.,False)
tmp(shade)
nU,nV_=72,20;th=np.linspace(0,2*np.pi,nU+1);el=np.radians(np.r_[-6,np.linspace(0,90,nV_)]);c0=np.array([-60.,-20.,0.]);R_=640.
V=np.array([c0+R_*np.array([np.cos(e)*np.cos(t),np.cos(e)*np.sin(t),np.sin(e)]) for e in el for t in th]);NN_=np.array([-np.array([np.cos(e)*np.cos(t),np.cos(e)*np.sin(t),np.sin(e)]) for e in el for t in th]);UVs=np.array([[t/(2*np.pi)*2,1-max(0,e)/(np.pi/2)] for e in el for t in th])
B.addfix('zt_sky',V,NN_,UVs*[1,.998]+[0,.001],[t for j in range(len(el)-1) for i in range(nU) for k in(j*(nU+1)+i,) for t in((k,k+1,k+nU+2),(k,k+nU+2,k+nU+1))])
