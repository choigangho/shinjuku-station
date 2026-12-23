# 서브나드 옆 동쪽 끝에서 신주쿠산초메역까지 가는 지하 통로와 마루노우치선 개찰층(바닥 -2.10)
# 두 갈래 통로의 자리, 출구 번호와 자리, 계단·에스컬레이터 자리는 OSM(확인). 벽·기둥·난간까지의 거리와 천장 높이는 2018-06 사진 일곱 곳의 각도로 계산.
# 사진이 없는 곳(u -100~-10의 통로, 북쪽 통로, 개찰구 안쪽, 출구 계단의 깊이)은 추정
exec(open(os.path.join(ZDIR,'../z_sanchome/zsc_util.py')).read())
ZP=ZU=-2.10;CP,CW,CE=2.73,2.40,2.60;UPW,UWE=-16.,52.                                        # 천장: 앞 구역과 같은 통로, 서쪽 개찰층, 동쪽 개찰층(계산)
bx=lambda u0,u1,v0,v1:box(u0,v0,u1,v1)
_e=min(((Winv(*a),Winv(*b)) for c,ps in load('Space','B2') if c=='B019' for a,b in zip(ps[0],np.roll(ps[0],-1,0)) if 6.5<np.hypot(*(b-a))<8.5),key=lambda q:abs(q[0][0]+104.7)+abs(q[1][0]+104.7));WS,WN=sorted(_e,key=lambda q:q[1])
print('서쪽 끝',np.round(WS,2),np.round(WN,2))
NV,SV=7.4,-9.6
OUT=Polygon([WS,(-70,-.3),(-40,-1.4),(-22,-4.6),(-14,SV+.05),(3.2,SV+.05),(3.2,-13.4),(8.2,-13.4),(8.2,SV+.05),(UWE,SV+.05),(UWE,SV),(70.5,SV),(70.5,-12.6),(73.8,-12.6),(73.8,SV),(121.4,SV),(121.4,-12.6),(124.6,-12.6),(124.6,SV),(135.9,SV),(135.9,-5.3),(152,-5.3),(152,-12.),(168,-12.),(168,-2.),(172,-2.),(172,1.5),(174,1.5),(174,6.2),(170,6.2),(170,24),(162.4,24),(162.4,28),(158.4,28),(158.4,18.4),(154.6,9.),(152.6,NV),(152.6,13.4),(148.6,13.4),(148.6,NV),
 (100.4,NV),(100.4,14.3),(98.4,14.3),(98.4,NV),(57,NV),(57,15.4),(53,15.4),(53,NV),(0,NV),(-34,6.9),(-34,12.4),(-38,12.4),(-38,6.85),(-51,7.0),(-51,12.4),(-55,12.4),(-55,7.05),(-70,7.2),WN])
WW,WX,WE_=bx(31.5,37.9,-1.,1.8),bx(95.9,102.,-.35,1.15),bx(126.3,132.7,-1.,1.8)               # 승강장 계단(서), 에스컬레이터, 계단(동)이 지나는 칸
MB=bx(70.5,96.,-4.1,2.1);RB=bx(21.,29.4,-2.5,-.5);SOLID_=[MB,RB]
SQ=[bx(u-.45,u+.45,v-.45,v+.45) for u,v in((143.4,-1.),(143.4,4.4),(151.,-1.),(151.,4.4))]
TH=.06;BAR=[((-1.,-3.2),(-.15,-3.2),'r'),((4.15,-3.2),(21.,-3.2),'r'),((21.,-3.2),(21.,-2.44),'w'),((29.34,-2.5),(39.,-2.5),'w'),((39.,-2.5),(39.,2.1),'w'),((39.,2.1),(-1.,2.1),'g'),((-1.,2.1),(-1.,-3.2),'g'),((95.9,-3.7),(135.5,-3.7),'r'),((95.9,2.1),(135.5,2.1),'g'),((135.5,-3.7),(135.5,-2.2),'g')]
barp=[LineString([a,b]).buffer(TH,cap_style=3) for a,b,_ in BAR]
FL=OUT.difference(unary_union([MB,RB,*SQ,*barp]));FL=max(polys(FL),key=lambda q:q.area);WELLS=unary_union([WW,WX,WE_]);FLR=FL.difference(WELLS)
# ---------- 바닥
rp=FLR.intersection(bx(-200,UPW,-30,30));rw=FLR.intersection(bx(UPW,UWE,-30,30));re=FLR.intersection(bx(UWE,300,-30,60));shop=bx(3.2,8.2,-14,SV+.05);mos=bx(UWE,135.9,-9.7,-6.2)
rf('zmu_floor',rp,0,True,.12,5.02,True);rf('zsc_gtile',rw.difference(shop),0,True,.12,4.,True);rf('zsc_shop',rw.intersection(shop).intersection(bx(0,9,-14,-10.75)),0,True,.12,2.,True)
for a,b,m in((-10.75,-10.35,'zsc_marble'),(-10.35,-9.95,'zsc_shop'),(-9.95,SV+.05,'zsc_marble')):rf(m,rw.intersection(bx(3.2,8.2,a,b)),0,True,.12,1.4,True)
al=unary_union([bx(70.5,73.8,-13,SV),bx(121.4,124.6,-13,SV)]);rf('zsc_mosaic',re.intersection(unary_union([mos,al])),0,True,.12,2.,True);rf('zsc_ctile',re.difference(unary_union([mos,al])),0,True,.12,4.5,True)
# ---------- 천장과 그 단
CEI=OUT.difference(unary_union([MB,RB,*SQ]));CP_,CW_,CE_=[CEI.intersection(bx(a,b,-30,60)) for a,b in((-200,UPW),(UPW,UWE),(UWE,300))]      # 난간과 계단 칸 위도 천장은 이어짐
rf('zmu_ceil',CP_,CP,False,.14,2.8);rf('zsc_slat',CW_,CW,False,.14,2.);rf('zsc_cpanel',CE_,CE,False,.14,2.7)
for u,h0,h1,f in((UPW,CW,CP,'u'),(UWE,CW,CE,'U')):
    l=LineString([(u,-20),(u,20)]).intersection(FLR)
    for g in getattr(l,'geoms',[l]):v0,v1=sorted((g.coords[0][1],g.coords[-1][1]));P=[(u,v1,h0),(u,v0,h0),(u,v0,h1),(u,v1,h1)] if f=='u' else [(u,v0,h0),(u,v1,h0),(u,v1,h1),(u,v0,h1)];wq('zsc_white',P,res=.14)
hc=lambda u:CP if u<UPW else CW if u<UWE else CE
# ---------- 벽
OPENW=LineString([WS,WN]);EXS=[];rs_=np.random.default_rng(33)
EXIT={(-53,12.4):('B7',6.5),(-36,12.4):('B6',6.5),(55,15.4):('B5',6.5),(150.6,13.4):('B3',6.),(72.15,-12.6):('A4',5.5),(123.,-12.6):('A2',6.),(174,3.85):('C1-C8',5.)}
SHUT={(160.,-12.):'nvF',(166.2,24.):'xB2'}
def smart(p,q):
    """남쪽 긴 벽: 나무·벽돌·붉은 판·화분이 섞인 벽(사진)"""
    L=np.hypot(q[0]-p[0],q[1]-p[1]);d=(np.array(q)-p)/L;s=0.;i=0;wcol(tuple(p),tuple(q),0,CE);M_=('zsc_rust','zsc_wood','zsc_wood2','zsc_brick','zsc_wood','door','zsc_brick','zsc_wood2','zsc_wood','zsc_rust','zsc_wood2','zsc_plants','zsc_brick','win','zsc_wood')
    while s<L-.01:
        m=M_[i%len(M_)];w=dict(zsc_rust=.7,zsc_plants=1.,door=2.6,win=1.6).get(m,(1.5,2.1,1.2)[i%3]);w=min(w,L-s);w=L-s if L-s-w<.5 else w;a,b=np.array(p)+d*s,np.array(p)+d*(s+w);i+=1;s+=w;F,_=frame_(a,b)
        if m in('door','win') and w>1.4:
            z0=0. if m=='door' else .75
            F.quad('zsc_wood2',(-w/2,0,2.15),(w,0,0),(0,0,CE-2.15),res=.12,uvm=1.6)
            if z0:F.quad('zsc_brick',(-w/2,0,.0),(w,0,0),(0,0,z0),res=.12,uvm=1.2)
            F.box('zsc_shop',-w/2,w/2,.55,.6,z0,2.15,'y',res=.14);F.quad('zsc_shop',(-w/2,0,z0+.001),(w,0,0),(0,.55,0),res=.14);F.quad('zsc_wood2',(-w/2,.55,2.15),(w,0,0),(0,-.55,0),res=.14)
            for x,sg in((-w/2,1),(w/2,-1)):F.quad('zsc_wood2',(x,0 if sg>0 else .55,z0),(0,.55*sg,0),(0,0,2.15-z0),res=.14,uvm=1.6)
            if m=='door':
                for k in range(3):x=-w/2+w*k/3;F.quad('kglasst',(x+.05,.06,.06),(w/3-.1,0,0),(0,0,2.05));F.box('blackm',x,x+.05,.04,.08,0,2.15,'xXyY');F.box('steel',x+w/6-.015,x+w/6+.015,.0,.03,.8,1.4,'xXy')
                F.box('blackm',w/2-.05,w/2,.04,.08,0,2.15,'xXyY')
            else:F.box('blackm',-w/2,w/2,-.02,.02,z0-.04,z0,'xXyzZ');zs(F,0,z0+.12,min(w-.3,1.2),1.1,'p%d'%(i%4),True,None,y=.52)
            LAMPS.append((*F.p((0,.3,1.95)),1))
        else:F.quad(m,(-w/2,0,0),(w,0,0),(0,0,CE),res=.12,uvm=dict(zsc_brick=1.2,zsc_plants=.9,zsc_wood=1.5,zsc_wood2=1.9).get(m,1.))
        F.box('zsc_dbase',-w/2,w/2,-.012,0,0,.10,'yZ') if m!='door' else None
def plain(p,q,mat,base,h,uvm=1.8,bh=.16):
    wedge(p,q,0,h,mat,uvm=uvm);wedge(p,q,0,bh,base,res=None,col=False,out=.012)
PWS=[]                                                                                    # 그림을 걸 벽
for a,b in bwalls(OUT):
    p,q=b,a;w=np.hypot(*(q-p));m=(p+q)/2;M_=Point(m)
    if w<.02 or OPENW.distance(M_)<.05:continue
    u,v=m;h=hc(u);ex=next((k for k in EXIT if np.hypot(k[0]-u,k[1]-v)<.6),None);sh=next((k for k in SHUT if np.hypot(k[0]-u,k[1]-v)<.6),None)
    if ex:exstair(p,q,EXIT[ex][1],h,EXIT[ex][0]);continue
    if sh:shutter(p,q,2.2,SHUT[sh],h);continue
    if abs(v-28)<.05 and u>150:wcol(tuple(p),tuple(q),0,2.4);continue
    if abs(v+13.4)<.05:shutter(p,q,2.05,None,h);continue
    if abs(v-14.3)<.05:plain(p,q,'zsc_wpanel','zsc_dbase',h);F,_=frame_(p,q);F.box('steel',-.62,.62,-.04,0,0,2.2,'xXyZ',res=.1);F.box('doorg',-.45,.45,-.046,-.04,0,2.05,'y');F.box('blackm',-.004,.004,-.05,-.046,0,2.05,'y');zs(F,.78,1.35,.24,.24,'ev');continue
    if UWE-.01<u<136 and abs(v-SV)<.05 and w>2:smart(p,q);continue
    if u<UPW:
        for s,t in(((p,q),1),):plain(p,q,'zmu_wall','zmu_base',CP)
    elif min(p[0],q[0])<UPW<max(p[0],q[0]):
        t=(UPW-p[0])/(q[0]-p[0]);k=p+(q-p)*t;s1,s2=((p,k),(k,q))
        for s in(s1,s2):l=(s[0]+s[1])[0]/2<UPW;plain(*s,*(('zmu_wall','zmu_base',CP) if l else ('zsc_wpanel','zsc_base',CW)))
    elif min(p[0],q[0])<UWE<max(p[0],q[0]):
        t=(UWE-p[0])/(q[0]-p[0]);k=p+(q-p)*t
        for s in((p,k),(k,q)):plain(*s,'zsc_wpanel','zsc_base',CW if (s[0]+s[1])[0]/2<UWE else CE)
    elif u<UWE:plain(p,q,'zsc_wpanel','zsc_base',CW)
    elif u>136 and v>NV+.05 and u>153 or u>167:plain(p,q,'zsc_gglass','zsc_white',CE,2.4,.35)
    else:plain(p,q,'zsc_wpanel','zsc_dbase',CE)
    if w>3:PWS.append((p,q))
for g in(MB,RB,*SQ):
    for a,b in bwalls(orient(g)):
        p,q=a,b
        if g is MB and abs(a[0]-96)<.01 and abs(b[0]-96)<.01:
            for v0,v1 in((-4.1,-.35),(1.15,2.1)):plain((96.,v0),(96.,v1),'zsc_wpanel','zsc_dbase',CE)
            continue
        plain(p,q,'zsc_col' if g in SQ else 'zsc_wpanel','zsc_dbase' if a[0]>UWE else 'zsc_base',hc(a[0]))
        if g is MB and np.hypot(*(q-p))>3:PWS.append((p,q))
# 계단 칸의 바깥 면. 문턱 쪽(서쪽 계단은 서쪽 끝, 나머지는 동쪽 끝)은 열려 있음
for (u0,v0,u1,v1),mo in((WW.bounds,'u'),(WX.bounds,'U'),(WE_.bounds,'U')):
    h=hc(u0);S_=dict(v=((u0,v0),(u1,v0)),V=((u1,v1),(u0,v1)),u=((u0,v1),(u0,v0)),U=((u1,v0),(u1,v1)))
    for k,(p,q) in S_.items():
        if k==mo:F,w=frame_(p,q);F.box('mnavy',-w/2,w/2,-.10,0,2.12,h,'xXyz');t=ZC['nvM'];ww=min(w-.1,(h-2.14)*6.4);F.quad('zsc_atlit',(-ww/2,-.104,2.13),(ww,0,0),(0,0,ww/6.45),uv=ZC['nv1' if u0<50 else 'nv2'],sub=(4,1));continue
        if u0>95.5 and u0<96 and k=='u':continue
        plain(p,q,'zsc_wpanel','zsc_dbase',h)
# ---------- 개찰구 안팎의 난간(허리 높이 벽과 유리)과 벽
for (a,b,k),bp in zip(BAR,barp):
    a,b=np.array(a),np.array(b);h=hc((a+b)[0]/2);L=np.hypot(*(b-a));d=(b-a)/L;n=np.array([-d[1],d[0]])*TH
    if k=='w':
        for p,q in((a-n-d*TH,b-n+d*TH),(b+n+d*TH,a+n-d*TH)):plain(p,q,'zsc_wpanel','zsc_dbase',h)
        continue
    for p,q in((a-n,b-n),(b+n,a+n)):
        if k=='g':plain(p,q,'zsc_wpanel','zsc_dbase',.34);wq('kglasst',[(*p,.34),(*q,.34),(*q,2.1),(*p,2.1)])
        else:wq('kglasst',[(*p,.16),(*q,.16),(*q,.95),(*p,.95)]);wcol(tuple(p),tuple(q),0,1.2)
    W_=lambda s,h0,h1,r=.025:B.box('steel',(*wp(*(a+d*s)),ZP+h0),(SE_*d[0]+SN_*d[1])*r,(SE_*n[0]+SN_*n[1])/TH*.03,h1-h0)
    c=(a+b)/2;wd,wn=SE_*d[0]+SN_*d[1],(SE_*n[0]+SN_*n[1])/TH
    if k=='r':
        B.box('steel',(*wp(*c),ZP+.95),wd*(L/2+.06),wn*.065,.10,bottom=True,res=.2);B.box('steel',(*wp(*c),ZP+.0),wd*(L/2+.06),wn*.05,.16,res=.2);[W_(s,.1,.95) for s in np.linspace(.02,L-.02,max(2,int(L/1.35)+1))]
    else:
        B.box('steel',(*wp(*c),ZP+2.1),wd*L/2,wn*.05,.05,bottom=True);[W_(s,.34,2.1) for s in np.linspace(.02,L-.02,max(2,int(L/1.8)+1))];wedge(a-n,b-n,2.15,h,'zsc_white',col=False);wedge(b+n,a+n,2.15,h,'zsc_white',col=False)
# ---------- 기둥
def col(u,v,r,mat,base,h):
    p=wp(u,v);B.lathe(mat,*p,[(r,ZP+.14),(r,ZP+h)],32,res=.10,uvm=1.);B.lathe(base,*p,[(r+.008,ZP),(r+.008,ZP+.14)],32);t=np.linspace(0,2*np.pi,17)
    for a,b in zip(t,t[1:]):B.col.append(np.array([[[p[0]+r*np.cos(a),p[1]+r*np.sin(a),ZP],[p[0]+r*np.cos(b),p[1]+r*np.sin(b),ZP],[p[0]+r*np.cos(b),p[1]+r*np.sin(b),ZP+h]],[[p[0]+r*np.cos(a),p[1]+r*np.sin(a),ZP],[p[0]+r*np.cos(b),p[1]+r*np.sin(b),ZP+h],[p[0]+r*np.cos(a),p[1]+r*np.sin(a),ZP+h]]]))
    KCOLS.append((*p,r,ZP));CL.append((u,v,r))
CL=[];sline,nline=LineString([WS,(-70,-.3),(-40,-1.4),(-22,-4.6)]),LineString([WN,(-70,7.2),(-34,6.9),(-14,7.)])
for k in range(17):
    u=-99.8+5.1*k;l=LineString([(u,-20),(u,20)]);a,b=[l.intersection(q).y if not l.intersection(q).is_empty else None for q in(sline,nline)]
    if a is None or b is None:continue
    col(u,(a+b)/2,.33,'zmu_col','zmu_base',CP)
for k in range(25):
    u=2.9+5.4*k
    if u<135:col(u,-6.9,.31,'zsc_col','zsc_dbase' if u>UWE else 'zsc_col',hc(u))
for u in(45.9,51.3,56.7,62.1,67.5):
    for v in(-1.9,2.4):col(u,v,.31,'zsc_granite' if u<UWE else 'zsc_col','zsc_base' if u<UWE else 'zsc_dbase',hc(u))
for u,v in((-6.,2.),(-6.,-3.),(158.,-1.),(165.5,-1.),(163.6,6.6),(163.6,14.6),(163.6,21.6)):col(u,v,.31,'zsc_col','zsc_dbase' if u>0 else 'zsc_col',hc(u))
# ---------- 등
FREEA=FLR.buffer(-.3);BLKD=wmap(FREEA)
def tubes(u0,u1,v,st=6.2,L=4.9):
    for u in np.arange(u0,u1-L+.1,st):mlight(wp(u,v if np.isscalar(v) else np.interp(u,*v)),wp(u+L,v if np.isscalar(v) else np.interp(u+L,*v)))
_MC=MC;MC=ZP+CP
for o in(-1.9,1.9):
    k=[-104.,-70.,-40.,-22.];tubes(-103.8,-17.,(k,[3.7+o,3.45+o,2.75+o*.9,1.2+o*1.3]),5.02,4.96)
MC=ZP+CW
for v in(-8.1,-4.4):tubes(-13.,51.,v)
tubes(-12.,51.,4.7);tubes(1.,30.,-.2,6.2,3.6);tubes(-13.,-2.,.2,6.2)
for v in(.3,):tubes(40.,51.,v,5.8)
MC=_MC;DL=[]
for u in np.arange(-13.,51.5,3.1):                                                       # 보정: 관의 옆빛과 바닥에서 되비친 빛이 천장과 벽으로 가는 몫(굽는 도구의 관은 아래로만 비춘다)
    for v in(-7.9,-4.6,-.2,2.,4.8):
        if FREEA.contains(Point(u,v)):p=W3(u,v,0);LAMPS.append((p[0],p[1],ZP+.5,9))
    for v in(-6.2,.6,4.8):
        if FREEA.contains(Point(u,v)) and int(u/3.1)%3==0:p=W3(u,v,1.5);LAMPS.append((*p,1))
def down(u,v,h=CE):
    if FREEA.buffer(-.05).contains(Point(u,v)) and not any(np.hypot(u-a,v-b)<1.3 for a,b in DL):
        disc_('zsc_down',u,v,h-.006,.10);disc_('msteel',u,v,h-.003,.125);p=W3(u,v,0);k=int(round(u/2.7))+int(round(v/2.7));LAMPS.extend([(p[0],p[1],ZP+h-.05,8)]+([(p[0],p[1],ZP+.5,9)] if k%2 else []));DL.append((u,v))
for u in np.arange(53.4,136,2.7):
    for v in(-8.4,-5.2,-1.6,1.2,4.6):down(u,v)
for u in np.arange(137.8,174,2.7):
    for v in np.arange(-10.6,28,2.7):down(u,v)
for u,v in((72.1,-11.),(123.,-11.),(99.4,9.),(99.4,12.),(55,10.),(55,13.),(150.6,10.),(160.4,26.)):down(u,v)
for u in(-53,-36):p=W3(u,9.8,CP-.1);B.box('tube',(p[0],p[1],p[2]+.06),SE_*.6,SN_*.05,.03,bottom=True);LAMPS.extend([(*p,3),(p[0],p[1],p[2]-.3,1)])
for u,v in((5.7,-11.2),):p=W3(u,v,CW-.03);B.box('tube',(*p[:2],p[2]),SE_*.45,SN_*.14,.025,bottom=True);LAMPS.append((*p,3))
# ---------- 개찰구: 서쪽(남쪽을 봄)과 동쪽(동쪽을 봄)
MZ=ZP
def zg(a,b,out,n,blue,key,h):
    A,B_=wp(*a),wp(*b);o=np.array(out);w=SE_*o[0]+SN_*o[1];mgates(A,B_,n,tuple(w),blue);p,q=(a,b) if (b[0]-a[0])*o[1]-(b[1]-a[1])*o[0]<0 else (b,a)
    for (x,y),s in(((p,q),1),((q,p),-1)):
        F,L=frame_(x,y);F.box('mnavy',-L/2,L/2,-.12,0,2.08,h,'xXyz');t=ZC[key if s>0 else('yW' if a[0]<50 else 'yE')];r=(t[2]-t[0])*2/(t[3]-t[1]);k=min(h-2.12,(L-.1)/r);F.quad('zsc_atlit',(-k*r/2,-.124,2.10+(h-2.1-k)/2),(k*r,0,0),(0,0,k),uv=t,sub=(6,1))
zg((-.05,-3.2),(4.05,-3.2),(0,-1),5,(1,3),'gate',CW);zg((135.5,-2.1),(135.5,2.05),(1,0),5,(1,2),'gate',CE)
GAP=lambda a,b,n,k:np.array(a)+(np.array(b)-a)/np.hypot(*np.subtract(b,a))*(.12+(k+.5)*(np.hypot(*np.subtract(b,a))-.24)/(n-1))
# ---------- 표 파는 곳(사진): 파란 판, 분홍 머리의 기계 셋, 기울어진 노선도와 요금표
F=wfrm(93.6,-4.1,'v');F.box('zmu_blue',-2.3,2.3,-.10,0,.75,1.62,'xXyz',res=.14);F.box('steel',-2.3,2.3,-.42,0,.70,.78,'xXyzZ',res=.14)
for x in(-.9,.3,1.5):F.box('zsc_wpanel',x-.36,x+.36,-.34,-.1,.78,1.66,'xXyZ',res=.12);F.quad('zsc_atlit',(x-.34,-.344,.80),(.68,0,0),(0,0,.84),uv=ZC['mach'],sub=(2,2))
for x,w,k in((-1.55,1.3,'pine'),(0.,1.7,'fare'),(1.6,1.3,'pine')):q4('zsc_atlit',[F.p((x-w/2,-.08,1.68)),F.p((x+w/2,-.08,1.68)),F.p((x+w/2,-.34,2.36)),F.p((x-w/2,-.34,2.36))],uv=ZC[k],sub=(3,2))
F.box('zsc_dbase',-2.35,2.35,-.36,0,2.37,2.42,'xXyzZ');SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((-2.3,-.45),(2.3,-.45),(2.3,0),(-2.3,0))]));F.box('steel',-2.3,2.3,-.44,0,0,2.,'',collide=True)
zh(95.3,-5.1,'U',1.7,'tick','tick',2.17,CE,.21,'msteel')
F=wfrm(72.0,-4.1,'v');F.box('yellowm',-.42,.42,-.05,0,.55,2.15,'xXyzZ');zs(F,0,1.55,.72,.47,'xA4',True,None,y=-.054);zs(F,0,.62,.72,.85,'bp0',True,None,y=-.054)
# ---------- 사물함, 자판기, 쓰레기통
def prop(nm,u,v,f,h=0.):
    F=wfrm(u,v,f);I=PP.INFO[nm];x0,x1=I['min'][0],I['max'][0];y0,y1=I['min'][1],I['max'][1];d=y1-y0;PP.place(B,nm,*F.p((0,-d/2-.02,0))[:2],PP.facing(*(-F.ey[:2])),ZP+h);SOLIDZ.append(np.array([F.p((x,y,0))[:2] for x,y in((x0,-d),(x1,-d),(x1,0),(x0,0))]))
for u in(22.7,25.7):prop('locker_8',u,-2.52,'v')
prop('bins_2',28.1,-2.52,'v')
for u in(43.,44.2):prop('vending_white' if u<44 else 'vending_red',u,SV+.05,'V')
for u in(107.,108.2):prop('vending_white',u,2.1+TH,'V')
# ---------- 남쪽 벽 끝의 큰 안내 지도(사진: 노란 테)
F=wfrm(137.6,-5.3,'V');F.box('yellowm',-1.6,1.6,-.10,0,.55,2.30,'xXyzZ');zs(F,.55,.75,1.9,1.14,'area',True,None,y=-.104);zs(F,-1.0,.75,.9,.97,'bp0',True,None,y=-.104)
for i,k in enumerate(('A1','A2','B2','B3','B4','C1-C8')):zs(F,-1.28+i*.5,1.96,.42,.27,'x'+k,True,None,y=-.104)
F=wfrm(155.2,10.4,'v') if 0 else None
# ---------- 벽의 그림: 지어낸 것
j=0
for p,q in PWS:
    F,w=frame_(p,q);m=(np.array(p)+q)/2
    for s in np.arange(-w/2+1.9,w/2-1.4,5.4 if m[0]>UPW else 6.8):
        j+=1;x=(np.array(p)+(np.array(q)-p)*((s+w/2)/w))
        if x[0]>91 and x[0]<96.5 and x[1]<-4 or 70<x[0]<74.5 and x[1]<0 or 21<x[0]<29.5 and x[1]<0 or 135.5<x[0]<140 and x[1]<-5 or 42<x[0]<45.5 and x[1]<-9:continue
        k=('wide','p0','wide2','bp1','p2','wide','p1','bp0','wide2','p3')[j%10];wd=2.0 if 'wide' in k else .95;zs(F,s,.72,wd,1.1 if 'wide' in k else 1.3,k,k[0]!='b',('steel','blackm')[j%2])
# ---------- 매단 안내
for u,v,f,w,a,b,d in((-60.,3.4,'u',2.4,'nvM','nvJ','mnavy'),(-30.,1.2,'u',2.4,'nvM','nvJ','mnavy'),(-11.,-5.2,'u',2.4,'nvM','nvJ','mnavy'),(-11.,4.7,'u',2.4,'yE','yW','yellowm'),(12.,-5.2,'u',2.2,'yE','yW','yellowm'),(40.5,-5.2,'u',2.2,'nvF','nvJ','mnavy'),(41.5,4.7,'u',2.2,'nvF','nvJ','mnavy'),(68.,-5.2,'u',2.2,'yE','nvM','yellowm'),(110.,-5.2,'u',2.2,'nvF','yW','mnavy'),(110.,4.7,'u',2.2,'yE','yW','yellowm'),(134.4,-7.9,'u',2.2,'nvF','nvM','mnavy'),(146.,-3.4,'u',2.4,'nvF','nvM','mnavy'),(166.6,10.,'v',2.4,'yE','nvM','yellowm')):
    if FREEA.contains(Point(u,v)):zh(u,v,f,w,a,b,2.06 if hc(u)<2.5 else 2.18,hc(u),dark=d)
# ---------- 북쪽 통로에서 아래로 가는 계단과 에스컬레이터(E1~E4 방면, 보이기만 함)
F,w=frame_((158.4,28.),(162.4,28.));P=F.p
for i in range(20):
    y=i*.3;F.quad('mstone',(-w/2,y,-(i+1)*.165),(2.4,0,0),(0,.3,0),res=.14,uvm=1.2);F.quad('kstrip',(-w/2,y,-(i)*.165+.003 if i==0 else -(i+1)*.165+.003),(2.4,0,0),(0,.045,0),sub=(3,1));F.quad('msteel',(-w/2+2.75,y,-(i+1)*.165),(.95,0,0),(0,.3,0));F.quad('yellowm',(-w/2+2.75,y,-(i+1)*.165+.003),(.95,0,0),(0,.03,0))
for x in(-w/2+2.58,-w/2+3.86):
    for y0,z0,y1,z1 in((0,0,6.,-3.3),):q4('steel',[P((x-.13,y0,z0+.95)),P((x+.13,y0,z0+.95)),P((x+.13,y1,z1+.95)),P((x-.13,y1,z1+.95))],sub=(1,6));[q4('msteel',Q,sub=(6,1)) for Q in([P((x-.13,y1,z1-.3)),P((x-.13,y0,z0-.3)),P((x-.13,y0,z0+.95)),P((x-.13,y1,z1+.95))],[P((x+.13,y0,z0-.3)),P((x+.13,y1,z1-.3)),P((x+.13,y1,z1+.95)),P((x+.13,y0,z0+.95))])]
    F.quad('msteel',(x-.13,0,0),(.26,0,0),(0,0,.95));F.tube('rubber',[(x,.0,1.0),(x,6.,-2.3)],.035,8)
for x,s in((-w/2,1),(w/2,-1)):
    A=[(x,0,-.0),(x,6.6,-3.6),(x,6.6,-.9),(x,0,CE)];Q=A if s>0 else [A[1],A[0],A[3],A[2]];q4('zsc_wpanel',[P(k) for k in Q],res=.14,UV=[(k[1]/1.8,-k[2]/1.8) for k in Q])
q4('zsc_white',[P(k) for k in((-w/2,6.6,-.9),(w/2,6.6,-.9),(w/2,0,CE),(-w/2,0,CE))],res=.14);F.quad('zsc_wpanel',(-w/2,6.,-3.31),(w,0,0),(0,0,2.8),res=.14);LAMPS.extend([(*P((0,2.,.9)),1),(*P((0,4.6,-.6)),1)]);F.box('yellowm',-w/2,w/2,-.12,0,2.14,CE,'xXyz');zs(F,0,2.18,.62,.38,'xE1-E4',True,None,y=-.124)
F.tube('steel',[(-w/2+.08,-.2,.86),(-w/2+.08,0,.86),(-w/2+.08,6.,-2.44)],.02,8);F.tube('steel',[(-w/2+2.3,-.2,.86),(-w/2+2.3,0,.86),(-w/2+2.3,6.,-2.44)],.02,8);F.box('kglasst',-w/2,w/2,-.04,-.02,.1,.95,'yY');F.box('steel',-w/2,w/2,-.05,-.01,.95,1.0,'yYzZ')
# ---------- 점자블록(꺾이는 자리는 사진 계산, 사이는 이은 것)
TA=FLR.buffer(-.25)
for c in CL:TA=TA.difference(Point(c[:2]).buffer(c[2]+.18))
for L in([(-104.,1.75),(-70.,1.6),(-40.,.55),(-22.,-2.6),(-12.,-5.5),(50.,-5.5),(54.,-6.0),(100.,-6.),(102.,-7.8),(130.4,-7.8),(135.,-3.35),(164.6,-3.35),(164.6,-1.7)],[(164.6,-.3),(164.6,24.) if 0 else (164.6,23.)],[(-12.,-5.2),(-12.,4.),(69.,4.),(147.,4.)],[(41.,-5.2),(41.,3.7)],[(2.5,-5.2),(2.5,-1.),(12.,-1.),(30.8,1.)],[(72.1,-6.3),(72.1,-12.2)],[(123.,-8.1),(123.,-12.2)],[(99.4,4.3),(99.4,13.6)],[(55.,4.3),(55.,15.)],[(-53.,4.6),(-53.,12.)],[(-36.,4.2),(-36.,12.)],[(134.,-.3),(134.,-2.6),(103.,-2.6),(103.,.4)],[(164.6,3.9),(173.4,3.9)],[(159.3,26.8),(162.,26.8)]):tline(L,TA)
for i,(u,v) in enumerate(((-90,2.),(-65,5.),(-45,1.),(-26,3.),(6,-7.7),(20,5.8),(34,-7.7),(48,3.4),(60,-3.4),(76,-7.8),(90,4.6),(104,-7.9),(118,4.6),(130,-5.),(140,2.),(156,3.),(161,12.),(156,-8.))):
    if FREEA.contains(Point(u,v)):p=wp(u,v);PP.place(B,('cctv','speaker','smoke','diffuser')[i%4],*p,0.,ZP+hc(u))
_ov=[W3(*a,0) for a in((WS[0]-.7,WS[1]-.02),(WS[0]+.05,WS[1]-.02),(WN[0]+.05,WN[1]+.02),(WN[0]-.7,WN[1]+.02))];B.col.append(np.array([[_ov[0],_ov[1],_ov[2]],[_ov[0],_ov[2],_ov[3]]]))      # 서쪽 구역과 겹치는 충돌 바닥
# ---------- 걷는 구역. 승강장 계단 구멍은 외곽에서 가는 틈으로 도려낸다(구멍 안은 승강장 구역)
OZ=FL.buffer(.01,join_style=2).buffer(.02,join_style=2).buffer(-.02,join_style=2).difference(WELLS)
for g in(WW,WX,WE_):c=g.centroid;OZ=OZ.difference(LineString([(c.x,c.y),(c.x,30)]).buffer(.0015))
OUTZ=wmap(max(polys(OZ),key=lambda q:q.area));OUTZ=max(polys(OUTZ),key=lambda q:q.area)
RAISEDZ+=[(ZU,False,wmap(FL).buffer(.0713,join_style=2)),(ZU,False,wmap(FL).buffer(.0457,join_style=2))]
FREE=FLR.buffer(-.55)
for c in CL:FREE=FREE.difference(Point(c[:2]).buffer(c[2]+.6))
for s in SOLIDZ:FREE=FREE.difference(Polygon([Winv(*p) for p in s]).buffer(.6))
for a,b in(((-.05,-3.2),(4.05,-3.2)),((135.5,-2.1),(135.5,2.05))):FREE=FREE.difference(LineString([a,b]).buffer(1.5,cap_style=2))
g1,g2=GAP((-.05,-3.2),(4.05,-3.2),5,2),GAP((135.5,-2.1),(135.5,2.05),5,2);FREE=unary_union([FREE,LineString([(g1[0],-5.4),(g1[0],-1.)]).buffer(.05),LineString([(133.4,g2[1]),(137.6,g2[1])]).buffer(.05)])
FREE=unary_union([g for g in polys(FREE) if g.area>.5])
def seg(V):return autoroute(FREE,V,.4)
R1=seg([(-103.6,2.),(-103.6,6.),(-75,5.6),(-53,10.8),(-45,1.),(-36,10.8),(-20,5.),(-12.4,-7.5),(5.5,-11.8),(g1[0],-5.)])+[(g1[0],-5.1),(g1[0],-1.2)]+seg([(g1[0],-1.2),(12.,-1.4),(18.,-2.2),(30.4,1.),(12.,1.),(g1[0],-1.2)])+[(g1[0],-1.2),(g1[0],-5.1)]
R2=seg([(g1[0],-5.1),(24.,-5.),(33.,-8.6),(40.6,-3.),(41.,4.),(20.,5.),(-3.,5.),(-4.,-1.),(-3.,5.),(41.,5.6),(55.,13.8),(54.,0.),(65.,-8.2),(72.1,-11.),(85.,-5.2),(98.,-8.4),(112.,-5.),(123.,-11.),(134.,-7.7),(137.6,g2[1])])+[(137.6,g2[1]),(133.4,g2[1])]+seg([(133.4,g2[1]),(131.,-2.4),(114.,.4),(103.2,-2.4),(103.2,1.),(125.,1.2),(133.4,g2[1])])+[(133.4,g2[1]),(137.6,g2[1])]
R3=seg([(137.6,g2[1]),(147.,-3.5),(160.,-10.8),(170.6,0.),(172.8,3.8),(161.,3.),(168.8,22.6),(160.4,26.8),(160.,18.),(150.6,11.8),(147.,1.6),(138.,5.),(120.,5.),(99.4,13.),(80.,5.),(69.,5.6),(68.6,-3.),(52.,-7.),(30.,-4.6),(14.,-7.9),(-8.,-7.5),(-20.,2.),(-60.,1.),(-90.,5.6),(-103.6,2.)])
RT=[];[RT.append(r) for r in R1+R2+R3 if not RT or np.hypot(RT[-1][0]-r[0],RT[-1][1]-r[1])>.05];RT2=[RT[0]]
for r in RT[1:]:
    k=int(np.ceil(np.hypot(r[0]-RT2[-1][0],r[1]-RT2[-1][1])/24));a=RT2[-1];RT2+=[(a[0]+(r[0]-a[0])*i/k,a[1]+(r[1]-a[1])*i/k) for i in range(1,k+1)]
ZJ['seeds']=[wp(*k).round(2).tolist() for k in((8.,-1.),(103.4,-2.4),(133.6,.4))]+[wp(*k).round(2).tolist() for k in((g1[0],-2.),(g2[0]-1.5,g2[1]))];ZJ['route']=[[*np.round(wp(*r),2).tolist(),ZU] for r in RT2];json.dump(ZJ,open(ZDIR+'/zone.json','w'),ensure_ascii=False)
print('길',len(RT2),round(sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(RT2,RT2[1:]))),'m 기둥',len(CL),'구멍',len(OUTZ.interiors),'바닥',round(FLR.area),'등',len(LAMPS))
