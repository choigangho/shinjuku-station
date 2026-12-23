# 신주쿠역 서쪽 출구 지상 광장과 지상 개찰구 앞 홀 (2020년 무렵, 흐린 낮)
# 근거: 땅 높이와 윤곽은 도쿄도 점군, 건물 크기는 PLATEAU, 계단·홀 자리는 국교성 실내지도, 앞면 모양은 공개 사진과 2019~2020 스트리트뷰를 보고 계산하거나 추정. 자세한 구분은 NOTES.md
from zg_plan import *
exec(compile(open(ZDIR+'/zg_kit.py').read(),'zg_kit','exec'))
sys.path.insert(0,ZDIR+'/../odakyu');from zd_line import GF,F1
rg=np.random.default_rng(11);LOW=-.02                                       # 지하 차고 바닥(점군 -0.15, 이미 만든 바닥 0에 맞춤)
FP=[Face(ST[i+1],ST[i]) for i in range(len(ST)-1)]                          # 동쪽 건물 앞면(북에서 남으로, 바깥은 서쪽)
STORE=Polygon([*ST,(-60,306),(-60,122),(-105.2,122),(-107.72,138.59),(-111.67,155.93),(-115.59,157.88)]);SBP=Polygon([*SB,(-114.6,121),(-100,-17),(-142,-22)])
# ---------- 지상 개찰구 앞 홀의 자리
fd=(ST[1]-ST[0])/np.hypot(*(ST[1]-ST[0]));fe=np.array([fd[1],-fd[0]]);fpt=lambda s,o:ST[0]+fd*s+fe*o        # 앞선을 따라 북쪽 s, 안쪽(동쪽) o
DS0,DS1,DO=1.1,10.2,3.6                                                     # 문 자리와 문이 안으로 들어간 깊이
GT0,GT1,GU0,GU1=140.5,169.5,-8.6,10.9;ZU=float(Fz(*fpt((DS0+DS1)/2,DO)))      # 개찰구 쪽 끝(이미 만든 셔터 자리), 북쪽 끝, 위쪽 바닥 높이
gp=lambda u,t:GF.p(u,t);HMAIN=Polygon([gp(GU0,GT0),gp(GU1,GT0),gp(GU1,GT1),gp(GU0,GT1)]);HARM=Polygon([fpt(DS0,DO),fpt(DS1,DO),fpt(DS1,DO+14),fpt(DS0,DO+14)]);HALL=unary_union([HMAIN,HARM.difference(Polygon([gp(GU1,GT0),gp(GU1+30,GT0),gp(GU1+30,GT1),gp(GU1,GT1)]))]);RECESS=Polygon([fpt(DS0,-.01),fpt(DS1,-.01),fpt(DS1,DO+.02),fpt(DS0,DO+.02)])
# ---------- 계단: 이미 만든 지하 쪽 계단에 이어서 땅까지
SO=[]
def stairs(k):
    (m,d,W,n),RZ=STAIR[k];w=np.array([-d[1],d[0]]);top=n*.158;s0=.3*n;N=20
    for _ in range(6):e=m+d*(s0+.3*N);ze=float(Fz(*e));N=int(round((ze-top)/.158))
    r=(ze-top)/N;se=s0+.3*N;zt=lambda s:top+(s-s0)/.3*r;so=s0+max(0.,(4.2-top)/r*.3);P=lambda s,o,z:np.r_[m+d*s+w*o,z]
    for i in range(N):
        s=s0+.3*i;P4('zg_step',[P(s,W,top+i*r),P(s,-W,top+i*r),P(s,-W,top+(i+1)*r),P(s,W,top+(i+1)*r)],.12,(1.2,1.2));P4('zg_step',[P(s,W,top+(i+1)*r),P(s,-W,top+(i+1)*r),P(s+.3,-W,top+(i+1)*r),P(s+.3,W,top+(i+1)*r)],.12,(1.2,1.2));P4('zg_nose',[P(s-.003,W-.04,top+(i+1)*r+.003),P(s-.003,-W+.04,top+(i+1)*r+.003),P(s+.045,-W+.04,top+(i+1)*r+.003),P(s+.045,W-.04,top+(i+1)*r+.003)],None,sub=(3,1))
    q=[P(s0-.02,W,top),P(s0-.02,-W,top),P(se,-W,ze),P(se,W,ze)];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
    sf=lambda s:top+2.5+(s-s0)/max(so-s0,1e-6)*(6.5-top-2.5)
    if so>s0+.05:P4('zg_white',[P(s0,-W,sf(s0)),P(s0,W,sf(s0)),P(so,W,6.5),P(so,-W,6.5)],.15,(1.8,1.8))
    g0=float(Fz(*(m+d*so)));zs=min(6.5,sf(s0)) if so<=s0+.05 else 6.5;P4('zg_conc',[P(so,-W,zs),P(so,W,zs),P(so,W,g0+1.05),P(so,-W,g0+1.05)],.15,(2.,2.))
    a,b=so-.35,se+2.6;half=W+.24;ROT=Face(P(a,0,0)[:2],P(b,0,0)[:2]);LL=b-a;o=lambda x:x         # Face의 바깥(+o)은 d의 오른쪽
    for sg in(1,-1):
        K=[s0,so] if so>s0+.05 else [];K+=[so+(se-so)*i/4 for i in(range(1,5) if K else range(5))]
        for x,y in zip(K,K[1:]):
            hx,hy=(sf(x),sf(y)) if y<=so+1e-6 else (float(Fz(*(m+d*x)))+1.05,float(Fz(*(m+d*y)))+1.05);wi=sg*(W-.008);Q=[P(x,wi,zt(x)-.17),P(y,wi,zt(y)-.17),P(y,wi,hy),P(x,wi,hx)];P4('zg_white',Q if sg>0 else [Q[1],Q[0],Q[3],Q[2]],.13,(1.8,1.8));cw(P(x,sg*W,0)[:2],P(y,sg*W,0)[:2],zt(x)-.3,zt(y)+2.6 if y<=so+1e-6 else ze+2.4)
        for h in(.85,.62):tube('steel',[P(s,sg*(W-.07),zt(s)+h) for s in(s0,se)]+[P(se+.3,sg*(W-.07),ze+h)],.02,10)
        bp=Polygon([P(s,sg*q_,0)[:2] for s,q_ in((a,W),(b-.4,W),(b-.4,half),(a,half))]);obs(bp);prism('zg_granite',bp,up(-.05),up(.42),res=.2);prism('zg_conc',bp.buffer(-.02,join_style=2),up(.42),up(1.05),res=.2,uvm=2.)
        c0,c1=(P(a,sg*(W+.12),0)[:2],P(b-.4,sg*(W+.12),0)[:2]);G=Face(c0,c1) if sg<0 else Face(c1,c0);nn=max(2,int(round(G.L/1.6)));zb=float(Fz(*(c0+c1)/2))
        for i in range(nn):
            u0,u1=G.L*i/nn,G.L*(i+1)/nn;t='zg_glassl' if i%3 else 'zg_white';G.box(t,u0+.04,u1-.04,-.03,.03,zb+1.05,RZ-.42,'fk');G.box('zg_metal',u0-.03,u0+.04,-.06,.06,zb+1.,RZ-.3,'fklr')
        G.box('zg_metal',G.L-.05,G.L,-.06,.06,zb-.1,RZ-.3,'fklr')
    zb=float(Fz(*(m+d*a)));e0=Face(P(a,W+.24,0)[:2],P(a,-W-.24,0)[:2]);obs(e0.poly(0,e0.L,-.2,.02));e0.box('zg_granite',0,e0.L,-.2,.02,zb-.05,zb+.42,'fkt',.2);e0.box('zg_conc',.01,e0.L-.01,-.18,0,zb+.42,RZ-.3,'fk',.2,2.);e0.pan('map' if k!='B' else 'long',e0.L/2,1.5 if k!='B' else 2.3,1.14 if k!='B' else .32,zb+(.95 if k!='B' else 1.4))
    rp=Polygon([P(s,q_,0)[:2] for s,q_ in((a-.35,-half-.28),(b,-half-.28),(b,half+.28),(a-.35,half+.28))]);prism('zg_roofd',rp,RZ-.32,RZ,'zg_roof',None,1.,'zg_white')
    e1=Face(P(b,-half-.28,0)[:2],P(b,half+.28,0)[:2]);e1.pan('stairs',e1.L/2,1.24,.32,RZ-.32,o=.02,lit=True,frame=None);c=P((so+se)/2,0,0);LAMPS.append((c[0],c[1],RZ-.36,3));LAMPS.append((*P(se+1.,0,0)[:2],RZ-.36,3));[tube('tube',[P(s-.5,0,RZ-.35),P(s+.5,0,RZ-.35)],.02,6) for s in((so+se)/2,se+1.)]
    LAMPS.extend([(*P(s0+x,y,0)[:2],top+z,3) for x,z in((-1.2,2.0),(-.3,2.2),(1.3,3.1)) for y in(-.6,.6)])      # 지하 쪽 계단에서 올라오는 빛(보이지 않는 등, 밝기는 추정)
    SO.append(Polygon([P(s,q_,0)[:2] for s,q_ in((so,-W-.12),(se,-W-.12),(se,W+.12),(so,W+.12))]));return dict(m=m,d=d,s0=s0,se=se,ze=ze,top=top)
SR={k:stairs(k) for k in STAIR}
# ---------- 땅
STR0=np.array([-114.65,156.9]);sd=np.array([.2225,-.975]);sd/=np.hypot(*sd);sw_=np.array([sd[1],-sd[0]])        # 남쪽으로 올라가는 계단 거리: 시작점과 방향, 서쪽
sp=lambda s,o:STR0+sd*s+sw_*o;STREET=Polygon([sp(0,-3.05),sp(0,3.4),sp(24,3.4),sp(24,-3.05)]).difference(SBP)
SPINH=Point(*SPIN).buffer(11.6,quad_segs=12)
base=box(*GB).difference(unary_union([HOLE,SPINH,STORE.difference(RECESS),SBP,*SO,STREET]))
ea=EASTP.intersection(base).union(RECESS);kerb=path(CURB,.32).intersection(base);strip=unary_union([Polygon([ST[i],ST[i+1],ST[i+1]-FPn*1.5,ST[i]-FPn*1.5]) for i in range(1,5) for FPn in[-FP[i].n]]).intersection(ea)
isl=unary_union(list(ISL.values())).intersection(base);midp=MID.difference(unary_union([TREE,SQ,isl])).intersection(base);red=unary_union(RED).intersection(base).difference(TREE)
ground('zg_cob',ea.difference(unary_union([strip,kerb])),4.4,rot=.19);ground('zg_granite',strip,2.4);ground('zg_kerb',kerb.difference(strip),1.);ground('zg_slab',isl.union(midp).difference(kerb),3.);ground('zg_red',red.difference(unary_union([ea,isl,midp])),4.)
ground('zg_asph',base.difference(unary_union([ea,isl,midp,red,kerb])),6.)
FAR=Point(-150,200).buffer(490,quad_segs=16).difference(unary_union([box(*GB),box(-104,-600,900,302),box(0,302,900,900),Polygon([(-158.6,126),(-142,-22),(-80,-22),(-80,-600),(900,-600),(900,302),(-90,302),(-90,126)])]))
for i in range(-17,10):
    for j in range(-8,18):sheet('zg_asphb',FAR.intersection(box(i*40,j*40,i*40+40,j*40+40)),Fz,6.)
L_=lambda P,w=.15,m='zg_line',dash=None:ground(m,(path(P,w) if dash is None else unary_union([path([a+(b-a)*u,a+(b-a)*min(1,u+dash[0]/np.hypot(*(b-a)))],w) for a,b in zip(np.array(P,float),np.array(P,float)[1:]) for u in np.arange(0,1,dash[1]/np.hypot(*(b-a)))])).intersection(base),1.,.006,False)
XW=[]                                                                      # 건널목 줄
for x in np.arange(-136.6,-123.2,.92):
    if not -130.9<x<-128.6:ground('zg_line',Polygon([(x,209.6-(x+130)*.06),(x+.46,209.6-(x+130)*.06),(x+.40,215.2-(x+130)*.06),(x-.06,215.2-(x+130)*.06)]).intersection(base.difference(ea)),1.,.006,False)
CR=CURB[(CURB[:,1]>150)&(CURB[:,1]<285)][::-1];off=lambda P,o:np.array(P)+np.c_[-np.gradient(np.array(P)[:,1]),np.gradient(np.array(P)[:,0])]/np.hypot(*np.gradient(np.array(P),axis=0).T)[:,None]*o
L_(off(CR,.6));L_(off(CR,4.3),dash=(3.,8.));L_(off(CR[CR[:,1]<252],8.),dash=(3.,8.));L_(off(CR[(CR[:,1]>217)&(CR[:,1]<282)],7.7),.2)
for y in(217.3,207.2):L_([(-136 if y>210 else -138,y),(-122.5,y-.7)],.4)
for a,b in(((-206,224.8),(-137,229.6)),((-206,235.3),(-136,240.1)),((-206,246),(-131,250.9))):L_([a,b],.15,'zg_yline')
for k in 'ABCD':
    p,q,_=ROOF[k]
    for s in(-1,1):L_([np.array(p)+[2,s*2.65],np.array(q)+[-2,s*2.65]],.12)
for a,b in(((-145.5,239.2),(-143.5,234.5)),((-141.8,249.8),(-140.2,246.6)),((-147.5,229.3),(-146.,226.))):ground('zg_red',path([a,np.array(a)+(np.array(a)-np.array(b))*.9],2.2).intersection(base).difference(isl),4.,.005,False)
def tacl(P,w=.3):
    for a,b in zip(P,P[1:]):
        for p,q in seg(np.array(a,float),np.array(b,float),4.):
            d=(q-p)/np.hypot(*(q-p));n=np.array([-d[1],d[0]])*w/2;L=np.hypot(*(q-p));P4('zg_tac',[(*c,float(Fz(*c))+.022) for c in(p-n,p+n,q+n,q-n)][::-1],None,uv=[(0,0),(L/.3,0),(L/.3,1),(0,1)])
TL_=[(-116.9,240.),(-119.2,229.),(-118.4,226.5),(-113.9,208.),(-118.0,190.),(-120.6,176.),(-121.9,166.),(-126.,156.5),(-136.5,150.8)];TL_=[(-104.9,256.),(-107.3,241.),(-109.6,229.),(-111.9,218.),(-113.6,209.6),(-117.6,190.),(-121.0,176.),(-122.2,165.),(-126.,157.),(-135.6,151.9)]
tacl(TL_);tacl([(-113.6,209.6),(-122.4,211.4)]);tacl([(-122.2,165.),tuple(fpt(5.6,DO-.2))]);[ground('zg_tac',Point(p).buffer(.42,quad_segs=1).intersection(base),.3,.024,False) for p in(TL_[4],TL_[7],TL_[8],(-122.4,211.4))]
# ---------- 큰 구멍: 난간, 안벽, 아래 차고 바닥, 경사로, 못
rim=[np.array([TW[0],*NLs[::-1]])[1:],np.array([TW[1]]+[(-157.5,179.5)])]
edge=np.array([*SLs,*NLs]);PAR=1.05
rp=path(edge,.34);obs(rp);prism('zg_rail',rp,up(-.05),up(PAR-.09),'zg_kerb',.25,1.6);prism('zg_kerb',path(edge,.42),up(PAR-.09),up(PAR),None,None)
tr=path([TW[0],TW[1]],.3);prism('zg_conc',tr,LOW,up(PAR),None,.3,2.)
for a,b in zip(edge,edge[1:]):
    low=(a[0]+b[0])/2<-177.9;side('zg_conc',a,b,LOW if low else 4.35,up(0),.3,2.5);cw(a,b,up(-.6),up(2.4))
    if not low:side('zg_pv',a,b,LOW,4.35)
sheet('zg_asph',HOLE.intersection(box(-300,0,-177.9,400)),LOW,6.,False,.3);sheet('zg_pv',HOLE.intersection(box(-177.9,0,0,400)),LOW-.05)
for a,b in(RA,RB):
    f=lambda P:np.array([LineString(P).interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,29)]);a,b=f(a),f(b);l=np.r_[0,np.cumsum(np.hypot(*np.diff((a+b)/2,axis=0).T))];z=np.interp(l,[0,1.5,4.,l[-1]-3.5,l[-1]],[0,.03,.13,.985,1]);za=float(Fz(-157.5,190));z=za+(LOW-za)*z
    for i in range(28):
        P4('zg_red',[(*b[i+1],z[i+1]),(*b[i],z[i]),(*a[i],z[i]),(*a[i+1],z[i+1])][::1] if crs(b[i]-b[i+1],a[i]-b[i+1])>0 else [(*a[i+1],z[i+1]),(*a[i],z[i]),(*b[i],z[i]),(*b[i+1],z[i+1])],.2,(4.,4.))
        for E_,F_ in((a,b),(b,a)):                                           # 양옆 난간벽: 안쪽, 바깥쪽, 윗면
            p,q=E_[i],E_[i+1];d=(q-p)/np.hypot(*(q-p));n=np.array([-d[1],d[0]]);n=n if n@(F_[i]-p)>0 else -n;h=.95;Q=[(*p,z[i]-.05),(*q,z[i+1]-.05),(*q,z[i+1]+h),(*p,z[i]+h)]
            Q=Q if np.array([d[1],-d[0]])@n>0 else [Q[1],Q[0],Q[3],Q[2]];P4('zg_white',Q,.25,(2.,2.));t=.24;Q=[(*(p-n*t),LOW),(*(q-n*t),LOW),(*(q-n*t),z[i+1]+h),(*(p-n*t),z[i]+h)];Q=Q if np.array([d[1],-d[0]])@n<0 else [Q[1],Q[0],Q[3],Q[2]];P4('zg_conc',Q,.3,(2.5,2.5));Q=[(*p,z[i]+h),(*q,z[i+1]+h),(*(q-n*t),z[i+1]+h),(*(p-n*t),z[i]+h)];Q=Q if crs(d,-n)>0 else Q[::-1];P4('zg_kerb',Q,None)
for p in POOL:prism('zg_kerb',p.exterior.buffer(.22),LOW,LOW+.48,None,.3);sheet('zg_pool',p,LOW+.30,3.,False,.3)
for x,y,a,k in((-187,207.5,175,'taxi_black'),(-196,205,200,'taxi_yellow'),(-181,157,8,'taxi_green'),(-193,155.5,2,'taxi_black')):PP.place(B,k,x,y,a,LOW,False)
prism('zg_rail',path(OUTC,.34),up(-.05),up(.80),'zg_kerb',.25,1.6);obs(path(OUTC,.34))
# ---------- 화단, 나무, 환기탑, 나선 경사로
bed=lambda P,h,t='zg_soil',m='zg_rail':(prism(m,P,up(-.05),up(h),'zg_kerb',.25,1.6),sheet(t,P.buffer(-.3),up(h+.05),2.6,False,.3),obs(P))
bed(TREE,.75);bed(ISLN,.6);mound=lambda P,n,h,r,s0:[blob(('zg_leaf','zg_leaf2')[i%2],(x,y,float(Fz(x,y))+h*.7),r*g_,.55,s0+i) for i,(x,y,g_) in enumerate(scatter(P,n,s0))]
def scatter(P,n,seed):
    g=np.random.default_rng(seed);x0,y0,x1,y1=P.bounds;o=[]
    while len(o)<n:
        q=g.uniform((x0,y0),(x1,y1))
        if P.contains(Point(q)):o.append((*q,g.uniform(.75,1.25)))
    return o
mound(TREE.buffer(-1.),26,.8,1.1,100);mound(ISLN.buffer(-1.2),52,.8,1.2,200)
for i,(x,y,h,r) in enumerate(((-154.6,186.5,5.6,2.6),(-150.6,188.,6.6,3.),(-147.2,188.6,5.2,2.4),(-153.,182.6,6.2,2.7),(-149.,183.4,6.8,3.1),(-146.,181.6,5.2,2.3),(-149.6,178.4,5.6,2.5),(-146.9,175.,4.4,1.9))):tree(x,y,float(Fz(x,y))+.7,h,r,i)
for i,(x,y,h,r) in enumerate(((-182,267,4.4,2.2),(-176,271,5.,2.5),(-169.5,267.5,5.2,2.6),(-168.5,274,4.6,2.3),(-153.5,269.5,5.,2.5),(-148,268,4.6,2.4),(-143,270.2,4.4,2.2),(-137,268.5,3.8,2.))):tree(x,y,float(Fz(x,y))+.6,h,r,40+i)
tree(-137.7,222.2,float(Fz(-137.7,222.2)),6.4,2.9,60);obs(Point(-137.7,222.2).buffer(.9,quad_segs=3));prism('zg_kerb',Point(-137.7,222.2).buffer(.9),up(0),up(.35),'zg_soil')
def oval(c,ri,ro,z0,zt,mo,mi,seg_=40,res=None,uvo=1.):
    """윗면이 기운 둥근 탑. zt(x,y)는 꼭대기 높이"""
    prism(mo,Point(*c).buffer(ro,quad_segs=seg_//4).difference(Point(*c).buffer(ri,quad_segs=seg_//4)),z0,zt,'zg_kerb',res,uvo)
oval(VENT,3.35,3.75,6.2,lambda x,y:13.1+(y-VENT[1])*.32,'zg_ivy','zg_conc',36,None,2.4);sheet('zg_dark',Point(*VENT).buffer(3.4),8.)
for i in range(70):t=rg.uniform(0,6.283);z=rg.uniform(6.8,13.);blob('zg_ivy',(VENT[0]+3.75*np.cos(t),VENT[1]+3.75*np.sin(t),min(z,12.9+3.7*np.sin(t)*.32)),rg.uniform(.55,.95),.9,900+i,.2)
oval(SPIN,5.45,5.9,-1.,lambda x,y:11.2+(x-SPIN[0])*.13-(y-SPIN[1])*.06,'zg_brick','zg_conc',44,.25,2.2);oval(SPIN,11.35,11.75,-1.,up(1.05),'zg_brick','zg_conc',44,.3,2.2);sheet('zg_dark',Point(*SPIN).buffer(5.5),-1.)
for i in range(44):                                                          # 나선 경사로
    t0,t1=-i/44*2*np.pi*1.05+.3,-(i+1)/44*2*np.pi*1.05+.3;z0,z1=6.35-i*.115,6.35-(i+1)*.115;pt=lambda r,t,z:(SPIN[0]+r*np.cos(t),SPIN[1]+r*np.sin(t),z);P4('zg_asph',[pt(5.85,t0,z0),pt(5.85,t1,z1),pt(11.4,t1,z1),pt(11.4,t0,z0)],.3,(6.,6.))
sq=SQ;prism('zg_kerb',sq,up(-.05),up(.28),'zg_slab',.25,3.);obs(sq)
for i in range(3):
    for j in range(8):
        x,y=-148.4+i*1.85+(j%2)*.3-.1,194.9+j*2.05;z=float(Fz(x,y))+.28;B.lathe('zg_white',x,y,[(.40,z),(.52,z+.42),(.46,z+.46),(.42,z+.40)],20);sheet('zg_soil',Point(x,y).buffer(.44,quad_segs=5),z+.40,2.);blob('zg_flower' if (i+j)%3 else 'zg_leaf2',(x,y,z+.44),.34,.6,300+i*9+j)
# ---------- 버스 승강장
for k in 'ABCD':
    a,b,z=ROOF[k];a,b=np.array(a),np.array(b);F=Face(a,b);w=1.78 if k in 'AB' else 1.72
    rp=F.poly(0,F.L,-w,w);prism('zg_roof',rp,z-.34,z,'zg_roof',.4,1.,'zg_white')
    for s in(-1,1):F.box('zg_metal',0,F.L,s*w-(.05 if s>0 else 0),s*w+(.05 if s<0 else 0),z-.40,z-.02,'fk')
    for i,u in enumerate(np.arange(2.5,F.L-1,6.2)):
        for o in(-.72,.72):q=F.p(u,o,0)[:2];g=float(Fz(*q));B.lathe('zg_steel',*q,[(.075,g-.05),(.075,z-.34)],12);obs(Point(q).buffer(.12,quad_segs=2))
        F.box('zg_metal',u-.04,u+.04,-w+.1,w-.1,z-.48,z-.34,'lrb')
        if i%2==0:
            c=F.p(u+1.6,0,0)[:2];g=float(Fz(*c));F.box('zg_steel',u+.5,u+2.7,-.2,.2,g+.40,g+.46,'fklrtb');[F.box('zg_metal',u+v,u+v+.06,-.15,.15,g-.05,g+.40,'fklr') for v in(.7,2.4)];obs(F.poly(u+.45,u+2.75,-.25,.25))
        elif i%2==1 and u<F.L-4:
            c=F.p(u+1.,0,0)[:2];g=float(Fz(*c))
            for G,x in((Face(F.p(u+.2,0,0)[:2],F.p(u+1.8,0,0)[:2]),1),(Face(F.p(u+1.8,0,0)[:2],F.p(u+.2,0,0)[:2]),1)):G.box('zg_metal',0,1.6,-.02,.05,g+.5,g+2.15,'flrtb');G.pan(('map','a1','a0','a2')[(i//2+ord(k))%4],.8,1.45 if (i//2+ord(k))%4==0 else 1.,1.1 if (i//2+ord(k))%4==0 else 1.42,g+.62,o=.056,frame=None)
            obs(F.poly(u+.15,u+1.85,-.12,.12))
        if i%3==1:
            for s in(1,-1):G=Face(F.p(u-(.4*s),0,0)[:2],F.p(u+.4*s,0,0)[:2]);G.box('zg_metal',0,.8,-.05,.06,z-1.16,z-.42,'flrtb');G.pan('busA' if k in 'AC' else 'busB',.4,.68,.66,z-1.12,o=.064,lit=True,frame=None)
    for u in np.arange(4,F.L-2,6.2):F.box('tube',u,u+1.2,-.06,.06,z-.40,z-.34,'fkb')
    if k in HEAD:                                                             # 동쪽 끝의 넓은 지붕: 흰 타일 벽으로 된 대합 자리
        a,b,wd,z=HEAD[k];F=Face(a,b);h=wd/2;prism('zg_roof',F.poly(-.3,F.L+.4,-h,h),z-.45,z,'zg_roof',.4,1.,'zg_white')
        for u in(.3,F.L-.6):
            for s in(-1,1):
                P_=F.poly(u,u+.35,s*(h-.35)-.35,s*(h-.35)+.35);g=float(Fz(*np.array(P_.centroid.coords[0])));prism('zg_white',P_,g-.05,z-.45,None,.2,1.8);obs(P_)
        P_=F.poly(1.2,F.L-1.4,-.12,.12);g=float(Fz(*np.array(P_.centroid.coords[0])));prism('zg_white',P_,g-.05,g+(2.2 if k!='D' else 2.5),'zg_kerb',.2,1.8);obs(P_)
        for s in(0,1):
            G=Face(F.p(1.2,.12,0)[:2],F.p(F.L-1.4,.12,0)[:2]) if s==0 else Face(F.p(F.L-1.4,-.12,0)[:2],F.p(1.2,-.12,0)[:2]);G.pan('map',G.L*.25,1.4,1.06,g+.8);G.pan('a%d'%(ord(k)%3),G.L*.62,.95,1.35,g+.62);G.box('zg_steel',.4,G.L-.4,.0,.38,g+.40,g+.45,'flrtb');obs(F.poly(1.5,F.L-1.7,-.5,.5))
for x,y,k in((-188.,214.9+1.2,'x'),(-170.5,238.4,'zg_bus1'),(-190.,247.6,'zg_bus2'),(-165.,227.7,'zg_bus3'),(-188.,236.4,'zg_bus2'),(-196.,257.0,'zg_bus1')):
    if k!='x':bus(x,y,.068,k)
for x,y,a,k in((-133.4,196.,-84,'taxi_yellow'),(-128.5,248.,-80,'van_white'),(-119.9,250.,99,'taxi_black'),(-117.6,262.,99,'taxi_green'),(-150.,154.6,215,'taxi_yellow'),(-157.,150.2,208,'taxi_black')):PP.place(B,k,x,y,a,float(Fz(x,y)),False);obs(Point(x,y).buffer(1.) and path([(x-2.3*np.cos(np.radians(a)),y-2.3*np.sin(np.radians(a))),(x+2.3*np.cos(np.radians(a)),y+2.3*np.sin(np.radians(a)))],1.9))
# ---------- 길가: 돌난간, 쇠난간, 화분벽, 가로등, 신호등, 표지
cl=LineString(CURB[::-1]);yk=lambda y:float(np.interp(y,CURB[::-1][:,1],np.r_[0,np.cumsum(np.hypot(*np.diff(CURB[::-1],axis=0).T))]));sub_=lambda y0,y1,o=0.:off(np.array([cl.interpolate(t).coords[0] for t in np.linspace(yk(y0),yk(y1),max(3,int((yk(y1)-yk(y0))/3)))]),o)
for y0,y1 in((131.,163.),(164.2,187.),(193.,206.8)):q=path(sub_(y0,y1,-.35),.36);prism('zg_rail',q,up(-.05),up(.86),'zg_kerb',.2,1.6);prism('zg_kerb',path(sub_(y0,y1,-.35),.46),up(.86),up(.97));obs(q)
for y0,y1 in((215.6,243.),(187.6,192.4)):P=sub_(y0,y1,-.3);railing([tuple(p) for p in P],.95,2.,3);obs(path(P,.12))
for k,sg in(('B',-1),('C',1)):                                               # 계단 지붕과 길가 난간 사이의 좁은 틈은 낮은 화단으로 채움(추정)
    (m,d,W,_),_=STAIR[k];w=np.array([-d[1],d[0]]);q=SR[k];P_=Polygon([m+d*s_+w*sg*o_ for s_,o_ in((q['s0']+4.2,W+.25),(q['se']+1.9,W+.25),(q['se']+1.9,W+1.75),(q['s0']+4.2,W+1.75))]).intersection(EASTP).difference(path(sub_(131.,206.,-.35),.50))
    for g_ in polys(P_.buffer(-.1).buffer(.1,join_style=2)):bed(g_,.5,'zg_leaf','zg_rail')
for x,y in((-121.9,207.4),(-122.8,215.4)):P_=box(x-.9,y-.45,x+.9,y+.45);bed(P_,.62,'zg_flower','zg_brick')
for x,y,a in((-138.6,206.,.1),(-141.9,189.5,.15),(-122.8,205.,.2),(-128.3,179.,.2),(-134.2,160.4,.6),(-118.9,232.5,.2),(-116.2,246.6,.2),(-151.,150.,1.1)):lamp_post(x,y,a)
def signal(x,y,ang,L=5.5):
    z=float(Fz(x,y));tube('zg_dark',[(x,y,z-.1),(x,y,z+8.2)],.11,10);d=np.array([np.cos(ang),np.sin(ang)]);n=np.array([-d[1],d[0]]);tube('zg_dark',[(x,y,z+5.6),(*(np.array([x,y])+d*L),z+6.)],.06,8);obs(Point(x,y).buffer(.22,quad_segs=2))
    for s in(1,-1):
        F=Face(np.array([x,y])+d*(L-1.4 if s>0 else L)+n*.1*-s,np.array([x,y])+d*(L if s>0 else L-1.4)+n*.1*-s);F.box('zg_dark',0,1.3,-.1,.05,z+5.72,z+6.14,'flrtb')
        for i,m in enumerate(('zg_dark','zg_dark','lampr')):c=F.p(.24+i*.41,.055,z+5.93);t=np.linspace(0,2*np.pi,17);V=np.array([c+np.r_[F.d*np.cos(q)*.15,0]+np.array([0,0,.15*np.sin(q)]) for q in t]);B.addfix(m,np.r_[V,[c]],np.tile(np.r_[F.n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
    for s in(0,1):F=Face(*((np.array([x,y])+n*.16+d*o_ for o_ in((.15,-.15) if s else (-.15,.15)))));F.box('zg_dark',0,.3,0,.12,z+2.4,z+3.05,'flrtb');F.q('ledgreen' if s else 'lampr',.06,.24,z+2.47,z+2.7,.125)
signal(-122.3,207.9,2.75);signal(-137.6,214.8,-.2,5.)
pole_sign(-138.,205.4,'stop',.6,.6,2.2,-1.2);pole_sign(-122.6,217.,'park',.55,.55,2.3,-2.6);pole_sign(-116.4,212.2,'smok',.9,.45,2.2,-1.6);pole_sign(-120.2,157.6,'plaza',1.6,.64,2.6,2.2)
for x,y in((-118.2,196.5),(-119.,191.)):PP.place(B,'bollard',x,y,0,float(Fz(x,y)),True)
q=(-124.4,166.6);PP.place(B,'map_board',*q,PP.facing(-1,.2),float(Fz(*q)),True);obs(Point(q).buffer(.7))
# ---------- 동쪽 백화점과 역 건물의 앞면
def rows(F,u0,u1,z0,n,p=3.43,bay=1.95,first=0):
    """흰 띠와 갈색 창, 세로 살로 된 앞면. 바깥으로 .45m까지 나옴"""
    k=max(1,int(round((u1-u0)/bay)));bw=(u1-u0)/k;t=z0+n*p
    for i in range(n):
        z=z0+i*p;F.q('zg_sp',u0,u1,z,z+.18,.10,.38);F.q('zg_sp',u0,u1,z+.18,z+1.10,.38,.40);F.q('zg_sp',u0,u1,z+1.10,z+1.36,.40,.06);F.q('zg_win',u0,u1,z+1.36,z+p-.22,.02);F.q('zg_finl',u0,u1,z+p-.22,z+p,.10)
        F.q('zg_fin',u0,u1,z+2.45,z+2.52,.05);F.h('zg_finl',u0,u1,0.,.10,z+p-.22,True)
    for i in range(k+1):
        u=u0+i*bw
        for r in range(n):z=z0+r*p;F.box('zg_fin',u-.075,u+.075,0.,.44,z,z+p,'flr')
        if i<k and (i*7+3)%11==0:                                             # 가끔 있는 하늘색 창
            for r in range(n):
                if (r+i)%3==0:F.q('zg_glassl',u+.1,u+bw-.1,z0+r*p+1.38,z0+r*p+p-.25,.03)
    F.box('zg_sp',u0,u1,0,.5,t,t+.55,'ftb')
def upper(F,u0,u1,z0,z1,n,bay=2.6):
    p=(z1-z0)/n;k=int((u1-u0)/bay)
    for i in range(n):z=z0+i*p;F.q('zg_sp',u0,u1,z,z+.5,.12);F.q('zg_win',u0,u1,z+.5,z+p,0.);F.h('zg_sp',u0,u1,0,.12,z+.5);F.h('zg_sp',u0,u1,0,.12,z,True)
    for i in range(k+1):u=u0+(u1-u0)*i/k;F.box('zg_dark',u-.05,u+.05,0,.09,z0,z1,'flr')
Z0,ZG=13.2,11.3                                                            # 창 줄이 시작하는 높이, 처마 밑
def shopfront(F,u0,u1,kinds,bay=5.6):
    """1층: 기둥과 가게 앞, 처마"""
    k=max(1,int(round((u1-u0)/bay)));bw=(u1-u0)/k
    g=lambda u:float(Fz(*F.p(u,.6,0)[:2]))
    F.q('zg_glassl',u0,u1,ZG+.15,Z0-.1,1.15,.45,uvm=2.,sub=(max(1,int((u1-u0)/3)),1));F.h('zg_soff',u0,u1,-.9,1.2,ZG,True,res=.3);F.box('zg_fin',u0,u1,1.05,1.25,ZG,ZG+.22,'ftb');F.box('zg_fin',u0,u1,.3,.5,Z0-.12,Z0,'ftb')
    for i in range(int((u1-u0)/3)):u=u0+3*i+1.5;F.q('zg_fin',u-.03,u+.03,ZG+.2,Z0-.1,1.165,.465)
    for i in range(k):
        a,b=u0+i*bw,u0+(i+1)*bw;z=g((a+b)/2);t=kinds[i%len(kinds)];o=-.9
        F.box('zg_tilef',a-.4,a+.4,o,.0,z-.3,ZG,'flr',.2,1.2);a+=.4;b-=.4
        F.box('zg_granite',a,b,o,-.3,z-.3,z+.14,'ft',.2,2.4)
        if t=='s':F.q('zg_shut',a,b,z+.1,z+3.1,o+.02,res=.2,uvm=1.9);F.box('zg_cream',a,b,o,o+.22,z+3.1,z+3.5,'fb');F.q('zg_tilef',a,b,z+3.5,ZG,o,res=.25,uvm=1.2)
        elif t in('a','b'):F.q('zg_white',a,b,z+.1,ZG,o,res=.2,uvm=1.8);kk=('a0','a1','a2')[(i+(t=='b'))%3];F.pan(kk,(a+b)/2,2.05,2.9,z+.55,o=o+.05,lit=True,frame=None);F.box('zg_dark',(a+b)/2-1.1,(a+b)/2+1.1,o,o+.04,z+.48,z+3.52,'flrtb')
        elif t=='w':                                                          # 진열창
            F.q('zg_glow',a+.1,b-.1,z+3.0,z+3.2,o-1.,uvm=1.);F.q('zg_cream',a,b,z+.1,z+3.3,o-1.05,res=.25);F.h('zg_cream',a,b,o-1.05,o,z+.35,res=.25);F.h('zg_cream',a,b,o-1.05,o,z+3.3,True,res=.25);F.q('kglasst',a,b,z+.35,z+3.3,o);F.q('zg_tilef',a,b,z+3.3,ZG,o,res=.25,uvm=1.2);F.box('zg_dark',a,b,o-.04,o+.03,z+.28,z+.36,'ftb');[F.box('zg_dark',v-.03,v+.03,o-.04,o+.03,z+.3,z+3.3,'flr') for v in(a+.03,(a+b)/2,b-.03)];LAMPS.append((*F.p((a+b)/2,o-.5,0)[:2],z+3.2,8))
            for v in np.arange(a+.8,b-.5,1.1):h=.5+.3*((v*7)%1);F.box(('zg_white','zg_navy','zg_orgp')[int(v*3)%3],v-.28,v+.28,o-.8,o-.35,z+.35,z+.35+h,'flrt')
        elif t=='e':                                                          # 입구 유리문
            F.q('zg_glass',a,b,z,z+2.5,o,uvm=1.);F.box('zg_steel',a,b,o,o+.08,z+2.5,z+2.7,'fb');[F.box('zg_steel',v-.035,v+.035,o,o+.05,z,z+2.5,'flr') for v in np.linspace(a+.04,b-.04,5)];F.box('zg_cream',a,b,o,o+.12,z+2.7,ZG,'fb',.2);F.pan('store',(a+b)/2,min(b-a-.3,3.6),min(b-a-.3,3.6)*.13,z+3.0,o=o+.14,lit=True,frame=None);F.q('zg_glow',a+.4,b-.4,z+2.52,z+2.6,o+.09)
        cp=F.p((a+b)/2,0,0);LAMPS.append((*F.p((a+b)/2,.2,0)[:2],ZG-.03,3));F.box('tube',(a+b)/2-.6,(a+b)/2+.6,.17,.24,ZG-.05,ZG,'flrb')
T_=FP[1];FR=FP[2];FN=FP[3];FB=FP[0]
# 탑: 주황 타일이 위로 갈수록 하얘짐
zt0=float(Fz(*T_.p(9,1,0)[:2]))
P4('zg_orange',[T_.p(0,.55,zt0-.3),T_.p(T_.L,.55,zt0-.3),T_.p(T_.L,.55,69.8),T_.p(0,.55,69.8)],.4,uv=(0,0,T_.L/7.2,1),sub=(4,12))
for u,s in((0,1),(T_.L,-1)):Q=[T_.p(u,-11 if s>0 else .55,zt0-.3),T_.p(u,.55 if s>0 else -11,zt0-.3),T_.p(u,.55 if s>0 else -11,69.8 if s>0 else 63.6),T_.p(u,-11 if s>0 else .55,63.6 if s>0 else 69.8)];P4('zg_orange',Q,.5,uv=[(0,1),(1.6,1),(1.6,0 if s>0 else .09),(0,.09 if s>0 else 0)],sub=(3,12))
rows(FR,.4,FR.L,Z0,7);upper(FR,3.,FR.L,41.3,55.,4);FR.q('zg_dark',0,FR.L,37.2,41.3,-1.2);FR.h('zg_sp',0,FR.L,-1.2,.5,37.75);FR.h('zg_dark',0,FR.L,-1.2,0,41.3,True)
rows(FN,0,FN.L,Z0,7);rows(FP[4],0,FP[4].L,Z0,7)
FN.q('zg_metal',0,FN.L,37.75,40.1,-.6);shopfront(FR,.4,FR.L,'sawbeassa');shopfront(FN,0,FN.L,'swasebs');shopfront(FP[4],0,FP[4].L,'ssas')
for F,u,k in((FR,30.,'ban0'),(FR,33.,'ban1'),(FN,14.,'ban2'),(FB,3.,'ban2'),(FN,34.,'ban0')):F.box('zg_dark',u-1.15,u+1.15,.46,.60,17.,30.5,'flrtb');F.pan(k,u,2.2,12.4,17.5,o=.61,frame=None)
for F,u,k in((FN,34.,'bill0'),(FN,22.,'bill1'),(FN,10.,'bill2'),(FR,38.,None)):
    if k:F.box('zg_metal',u-5.2,u+5.2,-5.,-4.4,41.,46.6,'flrt');F.pan(k,u,10.,5.0,41.4,o=-4.38,lit=False,frame=None);[F.box('zg_dark',u+v,u+v+.2,-4.8,-4.6,39.5,41.,'flr') for v in(-4,0,4)]
# 역 입구가 있는 남쪽 블록
rows(FB,0,FB.L,Z0+.2,7);upper(FB,0,FB.L,41.5,55.,4);FB.q('zg_dark',0,FB.L,37.4,41.5,-1.2);FB.h('zg_sp',0,FB.L,-1.2,.5,37.95)
S1=Face(ST[0],(-115.59,157.88));S2=Face((-111.67,155.93),(-107.72,138.59))         # 남쪽을 보는 좁은 면, 거리 쪽 면
rows(S1,0,S1.L,Z0+.2,7);upper(S1,0,S1.L,41.5,55.,4);S1.box('zg_white',0,S1.L,-.3,.5,ZG-.2,Z0+.1,'flrb',.2,1.8);S1.pan('west2',S1.L/2,3.9,1.68,ZG-.05,o=.52,frame=None);S1.q('zg_orgp',0,S1.L,6.5,ZG,0.,res=.2,uvm=2.4)
FB.box('zg_white',-.05,FB.L+.05,-.3,.62,ZG-.35,Z0+.1,'flrb',.2,1.8);FB.pan('west',FB.L*.5,9.2,1.84,ZG-.28,o=.64,frame=None);FB.h('zg_soff',0,FB.L,-DO,.6,ZG-.36,True,res=.25)
u0,u1=FB.L-DS1,FB.L-DS0;gz=float(Fz(*FB.p(5,0,0)[:2]))
for a,b in((0,u0),(u1,FB.L)):FB.box('zg_orgp',a,b,-DO,0,gz-.4,ZG-.35,'flr',.2,2.4)
FB.box('zg_fin',u0,u1,-.35,-.1,10.05,10.75,'fkb');FB.pan('gate',(u0+u1)/2,7.6,.608,10.1,o=-.08,lit=True,frame=None);[LAMPS.append((*FB.p(v,-1.7,0)[:2],10.85,3)) for v in np.linspace(u0+1.2,u1-1.2,4)];[FB.box('tube',v-.6,v+.6,-1.75,-1.65,ZG-.42,ZG-.36,'fklrb') for v in np.linspace(u0+1.2,u1-1.2,4)]
FB.box('zg_steel',u0,u1,-DO-.1,-DO+.1,9.35,9.6,'fkbt');FB.box('zg_glass',u0,u1,-DO-.02,-DO+.02,9.6,ZG-.35,'fk')
for v in(u0+.08,u0+2.2,u1-2.2,u1-.08):FB.box('zg_steel',v-.06,v+.06,-DO-.08,-DO+.08,gz-.3,9.4,'fklr')
for a,b in((u0,u0+2.2),(u1-2.2,u1)):FB.box('kglasst',a,b,-DO-.01,-DO+.01,gz+.05,9.35,'fk');obs(FB.poly(a,b,-DO-.12,-DO+.12))
# 옆의 주황 벽과 세로 살 벽
S3=Face((-115.59,157.88),(-111.67,155.93));S3.q('zg_orgp',0,S3.L,6.4,38.,0.,res=.3,uvm=2.4);S2.q('zg_orgp',0,S2.L,6.4,38.,0.,res=.3,uvm=2.4)
for u in np.arange(.4,9.,.24):S2.box('zg_metal',u,u+.09,0,.10,10.3,17.5,'flr')
S2.box('zg_white',.2,9.2,0,.5,9.9,10.4,'flrtb');[S2.pan(('shop0','shop2')[i],2.6+i*4.6,3.6,.43,9.95,o=.52,lit=True,frame=None) for i in range(2)];[S2.q('zg_glass',.4+i*2.3,2.4+i*2.3,7.6+i*.3,9.8,.02) for i in range(4)]
# ---------- 남쪽 건물의 앞면
def grey(F,z0,z1,n,bay=2.5):
    p=(z1-z0)/n;k=int(round(F.L/bay));bw=F.L/k
    for i in range(n):z=z0+i*p;F.q('zg_finl',0,F.L,z,z+.62,.14);F.q('zg_winb',0,F.L,z+.62,z+p,.0);F.h('zg_finl',0,F.L,0,.14,z+.62);F.h('zg_finl',0,F.L,0,.14,z,True)
    for i in range(k+1):F.box('zg_finl',i*bw-.24,i*bw+.24,0,.16,z0,z1,'flr')
    F.box('zg_finl',0,F.L,0,.2,z1,38.4,'ftb')
SF,SW,SE=Face(SB[2],SB[1]),Face(SB[1],SB[0]),Face((-142,-22),SB[2]) if 0 else Face((-114.6,121),SB[2])
for F in(SF,SW):grey(F,14.6,36.4,6)
g1=Face(SB[0],(-142.,-22.));grey(g1,14.6,36.4,6);SE2=Face((-114.6,121.),(-118.2,149.7));
sys.path.insert(0,ZDIR+'/..');import inside as INS                               # 역 안으로 들어오는 배경 벽을 자름
for t0,t1,zl in INS.split((-114.6,121.),SB[2],6.,(28.7,3.6)):SE.q('zg_b3',t0*SE.L,t1*SE.L,zl,38.2,.02,res=.5,uv=(0,0,1.6,2))
for F,k in((SF,6),(SW,1)):
    n=max(1,int(round(F.L/6.)));bw=F.L/n
    for i in range(n):
        a,b=i*bw,(i+1)*bw;g=float(Fz(*F.p((a+b)/2,1,0)[:2]));F.box('zg_tilef',a-.45,a+.45,-.5,.18,g-.4,14.6,'flr',.2,1.2);F.q('zg_navy',a+.6,b-.6,11.5,14.3,1.55,.2,res=.25);[P4('zg_navy',[F.p(u,.18,11.5),F.p(u,1.55,11.5),F.p(u,.2,14.3),F.p(u,.19,14.3)] if s else [F.p(u,1.55,11.5),F.p(u,.18,11.5),F.p(u,.19,14.3),F.p(u,.2,14.3)],None) for u,s in((a+.6,1),(b-.6,0))]
        t=i%3;F.q('zg_tilef',a+.45,b,14.3 if 0 else g+3.3,14.6,0.,res=.3,uvm=1.2)
        if t==0:F.q('zg_glass',a+.45,b,g,g+2.7,-.4);F.box('zg_cream',a+.45,b,-.4,.0,g+2.7,g+3.3,'fb',.2);F.pan('store2',(a+b)/2+.2,3.,.39,g+2.8,o=.02,lit=True,frame=None);[F.box('zg_steel',v-.03,v+.03,-.4,-.33,g,g+2.7,'flr') for v in np.linspace(a+.5,b-.5,4)]
        elif t==1:F.q('zg_white',a+.45,b,g-.1,g+3.3,-.05,res=.2,uvm=1.8);F.pan('a%d'%((i+1)%3),(a+b)/2,1.7,2.4,g+.5,lit=True)
        else:F.q('zg_shut',a+.45,b,g-.1,g+3.3,-.15,res=.2,uvm=1.9)
F=SF;F.pan('ban1',F.L-4.,2.,11.2,17.,o=.3,frame=None);F.pan('ban0',5.,2.,11.2,17.,o=.3,frame=None)
# ---------- 남쪽으로 올라가는 계단 거리
z=float(Fz(*sp(0,0)));zz=z;n=16;Fs=Face(sp(0,3.4),sp(0,-3.05))
q=Polygon([sp(-.35,-3.05),sp(-.35,3.4),sp(1.,3.4),sp(1.,-3.05)]).difference(unary_union([SBP,STORE]));ring('zg_tilef',q,5.9,z+.012,uvm=1.2);sheet('zg_tilef',q,z+.012,2.4,False,.15,True)
for i in range(n):
    a,b=1.+i*1.05,1.+(i+1)*1.05;q=Polygon([sp(a,-3.05),sp(a,3.4),sp(b,3.4),sp(b,-3.05)]);zz=z+(i+1)*.15;ring('zg_tilef',q,zz-.4,zz-.001,uvm=1.2);sheet('zg_tilef',q,zz,2.4,False,.15,False);P4('zg_step',[(*sp(a-.002,3.4),zz-.15),(*sp(a-.002,-3.05),zz-.15),(*sp(a-.002,-3.05),zz),(*sp(a-.002,3.4),zz)],.15,(1.2,1.2));P4('zg_nose',[(*sp(a,3.4),zz+.003),(*sp(a,-3.05),zz+.003),(*sp(a+.06,-3.05),zz+.003),(*sp(a+.06,3.4),zz+.003)],None,sub=(4,1));q=[(*sp(a-.0 if i else a-.45,3.4),zz-.15),(*sp(a-.0 if i else a-.45,-3.05),zz-.15),(*sp(b,-3.05),zz+(.0 if 0 else 0.)),(*sp(b,3.4),zz)];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
sheet('zg_tilef',Polygon([sp(17.8,-3.05),sp(17.8,3.4),sp(24,3.4),sp(24,-3.05)]),zz,2.4,False,.2)
Wd=Face(sp(24,3.4),sp(24,-3.05));Wd=Face(sp(24,-3.05)[::1],sp(24,3.4)) if Wd.n@sd>0 else Wd;Wd.q('zg_plank',0,Wd.L,zz-.2,zz+9.,0.,res=.25,uvm=1.6);Wd.pan('long',Wd.L/2,5.4,.74,zz+3.2,o=.1,lit=True)
W3=Face(sp(24,3.4),sp(5.,3.4));W3=W3 if W3.n@sw_<0 else Face(sp(5.,3.4),sp(24,3.4));W3.q('zg_orgp',0,W3.L,6.4,30.,0.,res=.25,uvm=2.4)
for i in range(3):u=2.8+i*5.6;g=float(z)+1.6;W3.pan(('shop1','shop0','shop2')[i],u,3.8,.46,12.,o=.35,lit=True);W3.q('zg_glass',u-1.8,u+1.8,z,11.8,.02)
STW=Polygon([sp(-.6,-2.8),sp(-.6,3.2),sp(8.6,3.2),sp(8.6,-2.8)]).difference(unary_union([SBP.buffer(.25),STORE]));q=[sp(8.7,-2.6+i*1.4) for i in range(5)]
for p in q:zb=z+.15*7;B.lathe('zg_steel',*p,[(.05,zb-.02),(.05,zb+.85),(.001,zb+.88)],12)
[tube('zg_metal',[(*a,z+1.05+.72),(*(a+b)/2,z+1.05+.55),(*b,z+1.05+.72)],.014,6) for a,b in zip(q,q[1:])]
# ---------- 홀: 개찰구 바깥(5.10m)에서 계단으로 올라 광장 문까지
U=lambda P:P4;ZC0,ZC1=F1+3.35,ZU+3.05;TS0,NS=150.2,11;TR=.33;TS1=TS0+NS*TR;hq=lambda t0,t1,u0=GU0,u1=GU1:Polygon([gp(u0,t0),gp(u1,t0),gp(u1,t1),gp(u0,t1)])
hp=HALL.difference(hq(GT0-1,TS1,-60,60));sheet('zg_hall',hq(GT0-.06,TS0),F1,2.4,False,.10,True);sheet('zg_hall',hp,ZU,2.4,False,.10,True);rs=(ZU-F1)/NS
for i in range(NS):
    t=TS0+i*TR;zz=F1+(i+1)*rs;a,b=gp(GU0,t),gp(GU1,t);P4('zg_step',[(*a,zz-rs),(*b,zz-rs),(*b,zz),(*a,zz)],.12,(1.2,1.2));c,d=gp(GU0,t+TR),gp(GU1,t+TR);P4('zg_step',[(*a,zz),(*b,zz),(*d,zz),(*c,zz)],.12,(1.2,1.2));c,d=gp(GU0,t+.05),gp(GU1,t+.05);P4('zg_nose',[(*a,zz+.003),(*b,zz+.003),(*d,zz+.003),(*c,zz+.003)],None,sub=(12,1))
q=[(*gp(GU0,TS0),F1),(*gp(GU1,TS0),F1),(*gp(GU1,TS1),ZU),(*gp(GU0,TS1),ZU)];B.col.append(np.array([[q[0],q[1],q[2]],[q[0],q[2],q[3]]]))
for u in(GU0+.1,-2.2,4.6,GU1-.1):
    P_=[(*gp(u,t),h) for t,h in((TS0-.35,F1),(TS0,F1),(TS1,ZU),(TS1+.35,ZU))]
    for h in(.86,.62):tube('steel',[np.array(p)+[0,0,h] for p in P_],.02,10)
    if abs(u)<7:[tube('steel',[np.array(p),np.array(p)+[0,0,.86]],.022,8) for p in(P_[0],P_[3],(np.array(P_[1])+P_[2])/2)];obs(path([gp(u,TS0-.35),gp(u,TS1+.35)],.12))
sheet('zg_hallc',hq(GT0-.06,149.4),ZC0,1.2,True,.16);hc=HALL.difference(hq(GT0-1,149.4,-60,60));sheet('zg_hallc',hc,ZC1,1.2,True,.16)
a,b=gp(GU0,149.4),gp(GU1,149.4);P4('zg_hallw',[(*b,ZC0),(*a,ZC0),(*a,ZC1),(*b,ZC1)],.2,(1.8,1.8))
hc_=np.array(orient(HALL).exterior.coords)
for a,b in zip(hc_,hc_[1:]):                                                 # 안쪽을 보는 벽
    m=(a+b)/2;ut=GF.inv([m])[0]
    if abs(ut[1]-GT0)<.3 or FB.poly(u0-.2,u1+.2,-DO-.2,-DO+.2).contains(Point(m)):continue
    w=ut[1];side('shutterw' if ut[1]>GT1-.4 else 'zg_hallw',b,a,F1-.05,ZC1+.02,.15,1.9 if ut[1]>GT1-.4 else 1.8)
hx=HALL.exterior;[cw(p,q,F1-.3,ZU+2.4) for a,b in zip(hc_,hc_[1:]) for p,q in[(a,b)] if not(abs(GF.inv([(a+b)/2])[0,1]-GT0)<.3 or FB.poly(u0-.2,u1+.2,-DO-.2,-DO+.2).contains(Point((a+b)/2)))]
for t in np.arange(GT0+1.2,GT1-.5,2.4):                                       # 줄무늬처럼 늘어선 천장 등
    zc=ZC0 if t<149.4 else ZC1
    for u in np.arange(GU0+1.1,GU1-1,2.6):a,b=gp(u,t),gp(u+1.9,t);G=Face(a,b);G.box('tube',0,G.L,-.07,.07,zc-.05,zc,'fklrb');LAMPS.append((*((a+b)/2),zc-.08,3))
for s in np.arange(1.,8.,2.2):
    for v in np.arange(u0+1.2,u1-.8,2.5):p=FB.p(v,-DO-s,0)[:2]; q=GF.inv([p])[0]
    for v in np.arange(u0+1.2,u1-.8,2.5):
        p=FB.p(v,-DO-s,0)[:2]
        if GF.inv([p])[0,0]<GU0-.8:G=FB;G.box('tube',v-.85,v+.85,-DO-s-.07,-DO-s+.07,ZC1-.05,ZC1,'fklrb');LAMPS.append((*p,ZC1-.08,3))
HW=Face(gp(GU0,159.),gp(GU0,GT0));HE=Face(gp(GU1,GT0),gp(GU1,GT1))              # 서쪽 벽(동쪽을 봄), 동쪽 벽
HW=HW if HW.n@GF.E(150.)>0 else Face(HW.b,HW.a);HE=HE if HE.n@GF.E(150.)<0 else Face(HE.b,HE.a)
for G,L in((HE,((3.,'s','shop0'),(8.2,'a','a2'),(15.6,'m','map'),(20.4,'s','shop1'),(25.6,'w','a1'))),):
    for u,t,k in L:
        c=G.p(u,.0,0)[:2];tt=GF.inv([c])[0,1];g=F1 if tt<TS0 else ZU
        if t=='s':G.box('zg_shut',u-2.,u+2.,0,.05,g,g+2.4,'flrt',.15,1.9);G.box('zg_white',u-2.,u+2.,0,.12,g+2.4,g+2.92,'flrtb');G.pan(k,u,3.8,.456,g+2.43,o=.13,lit=True,frame=None)
        else:G.pan(k,u,1.0 if t!='m' else 1.8,1.42 if t!='m' else 1.36,g+.8,lit=True)
for u,k in((3.,'a0'),(6.5,'map'),(16.2,'a1')):
    if u<HW.L-1:c=HW.p(u,0,0)[:2];tt=GF.inv([c])[0,1];g=F1 if tt<TS0 else ZU;HW.pan(k,u,1.0 if k!='map' else 1.8,1.42 if k!='map' else 1.36,g+.8,lit=True)
for u,t in((-3.6,157.6),(5.8,157.6),(-3.6,165.),(5.8,165.),(-3.6,146.),(5.8,146.)):
    c=gp(u,t);g,zc=(F1,ZC0) if t<149 else (ZU,ZC1);e=GF.E(t);P_=Polygon([c+e*a+np.array([-e[1],e[0]])*b for a,b in((-.45,-.45),(.45,-.45),(.45,.45),(-.45,.45))]);prism('zg_white',P_,g,zc,None,.12,1.8);prism('zg_granite',P_.buffer(.012,join_style=2),g,g+.16);obs(P_)
    for s in(1,-1):G=Face(c+np.array([-e[1],e[0]])*-.45*s+e*-.45*s,c+np.array([-e[1],e[0]])*-.45*s+e*.45*s);G.pan('a%d'%(int(t+u+s)%3),.45,.66,.94,g+.95,lit=True)
for t,z_,k in((148.2,ZC0-.62,'gate'),(156.2,ZC1-.62,'plaza')):
    for s in(1,-1):e=GF.E(t);c=gp(-1.,t);w=5. if k=='gate' else 1.7;G=Face(c-e*w/2*s,c+e*w/2*s);G.box('zg_dark',0,w,-.05,.05,z_-.02,z_+(.40 if k=='gate' else .68),'flrtb');G.pan(k,w/2,w-.02,(w-.02)*(.08 if k=='gate' else .4),z_,o=.055,lit=True,frame=None)
# ---------- 북쪽 보행자 다리와 에스컬레이터
DECK=Polygon([(-114.6,257.4),(-104.,257.4),(-99.,275),(-98,300),(-125,300),(-150,300),(-165,303),(-185,307),(-215,311),(-215,301.5),(-195,300),(-175,295.5),(-160,291),(-145,288.8),(-125,288.4),(-113.6,287),(-112.6,275),(-114.2,263)]).difference(STORE.buffer(.7))
prism('zg_conc',DECK,10.45,11.3,'zg_tilef',.4,2.5,'zg_conc');dr=DECK.exterior.buffer(.12,join_style=2).intersection(DECK).difference(box(-114.7,257.2,-108.,257.9));prism('zg_white',dr,11.3,12.35,'zg_kerb',.4,1.8)
for x,y in((-112.6,268.5),(-106.5,268.5),(-111,282),(-104,284),(-120,292),(-134,293),(-148,293.5),(-163,297),(-178,301),(-194,304.5)):B.lathe('zg_conc',x,y,[(.48,float(Fz(x,y))-.1),(.48,10.5)],24,res=.3,uvm=2.)
ea_,eb_=np.array([-110.9,245.2]),np.array([-109.3,257.4]);d=(eb_-ea_)/np.hypot(*(eb_-ea_));n=np.array([-d[1],d[0]]);ga=float(Fz(*ea_));LE=np.hypot(*(eb_-ea_));ep=lambda s,o,z:(*(ea_+d*s+n*o),z);ez=lambda s:ga+np.clip((s-.8)/(LE-1.6),0,1)*(11.3-ga)
for o0,o1,m in((-1.35,1.35,'zg_step'),(1.6,3.2,'zg_step')):
    N=30
    for i in range(N):
        s0_,s1_=LE*i/N,LE*(i+1)/N;P4(m,[ep(s0_,o1,ez(s0_)),ep(s0_,o0,ez(s0_)),ep(s0_,o0,ez(s1_)),ep(s0_,o1,ez(s1_))],None);P4(m,[ep(s0_,o1,ez(s1_)),ep(s0_,o0,ez(s1_)),ep(s1_,o0,ez(s1_)),ep(s1_,o1,ez(s1_))],None)
    for o,s in((o0,-1),(o1,1)):
        for k in range(6):
            x,y=LE*k/6,LE*(k+1)/6;Q=[ep(x,o,ez(x)-.7 if k else ga-.05),ep(y,o,ez(y)-.7),ep(y,o,ez(y)+.95),ep(x,o,ez(x)+.95)];P4('zg_conc',Q if s<0 else [Q[1],Q[0],Q[3],Q[2]],None);P4('zg_glassl',Q[::-1] if s<0 else [Q[1],Q[0],Q[3],Q[2]][::-1],None)
        tube('zg_dark',[ep(s_,o,ez(s_)+1.) for s_ in np.linspace(0,LE,9)],.045,8)
    for k in range(6):x,y=LE*k/6,LE*(k+1)/6;P4('zg_soff',[ep(x,o0,ez(x)-.7 if k else ga-.05),ep(x,o1,ez(x)-.7 if k else ga-.05),ep(y,o1,ez(y)-.7),ep(y,o0,ez(y)-.7)],None)
for s_ in np.linspace(.2,LE,12):                                              # 둥근 유리 지붕의 살
    A_=np.linspace(0,np.pi,13);tube('zg_metal',[ep(s_,-1.6*np.cos(a),ez(s_)+1.+2.1*np.sin(a)**.8) for a in A_],.045,6)
for a in np.linspace(0,np.pi,9):tube('zg_metal',[ep(s_,-1.6*np.cos(a),ez(s_)+1.+2.1*np.sin(a)**.8) for s_ in np.linspace(.2,LE,7)],.028,6)
obs(Polygon([ep(s,o,0)[:2] for s,o in((-.2,-1.7),(LE+.3,-1.7),(LE+.3,3.3),(-.2,3.3))]));P_=box(-113.6,262.6,-110.8,265.6);prism('zg_glassl',P_,6.2,15.4,'zg_roofd');[tube('zg_metal',[(x,y,6.2),(x,y,15.4)],.09,6) for x in(-113.6,-110.8) for y in(262.6,265.6)]
# ---------- 주위 건물
BG=json.load(open(ZDIR+'/bldg.json'))
def wallpoly(mat,R,zmin,um,vm,z00,off_=0.,flat_=.35):
    """세로 다각형(고리들)을 zmin 위만 남겨 놓음"""
    r=np.array(R[0]);n=np.zeros(3)
    for p,q in zip(r,r[1:]):n+=np.cross(p-r[0],q-r[0])
    l=np.linalg.norm(n)
    if l<.4:return
    n/=l
    if abs(n[2])>flat_:return roofpoly('zg_roofd',R,zmin)
    d=np.array([-n[1],n[0]])/np.hypot(n[0],n[1]);o=r[0,:2];K=[np.c_[(np.array(q)[:,:2]-o)@d,np.array(q)[:,2]] for q in R]
    for p in polys(INS.cutwall(Polygon(K[0],K[1:]).buffer(0).intersection(box(-999,zmin,999,999)),o,d,n)):
        v,f=tri(orient(p));V=np.c_[o+v[:,:1]*d+n[:2]*off_,v[:,1]];nn=np.r_[n[:2]/np.hypot(*n[:2]),0]
        if abs(n[2])>.02:nn=n;V[:,:2]=o+v[:,:1]*d-(v[:,1:2]-r[0,2])*n[2]/np.hypot(*n[:2])*n[:2]/np.hypot(*n[:2])
        B.addfix(mat,V,np.tile(nn,(len(V),1)),np.c_[v[:,0]/um,-(v[:,1]-z00)/vm],f)
def roofpoly(mat,R,zmin=-99):
    r=np.array(R[0])
    if r[:,2].max()<zmin:return
    for p in polys(INS.cutroof(Polygon(r[:,:2],[np.array(q)[:,:2] for q in R[1:]]).buffer(0),r[:,2].max())):
        A_=np.c_[r[:,:2]-r[0,:2],np.ones(len(r))];k=np.linalg.lstsq(A_,r[:,2],rcond=None)[0];v,f=tri(orient(p));B.addfix(mat,np.c_[v,(v-r[0,:2])@k[:2]+k[2]],np.tile([0,0,1.],(len(v),1)),v/8.,f)
for b in BG:
    i=int(b['id']) if b['id'].isdigit() else 0;zmin,m,um,vm,z00=5.5,f'zg_b{i%5}',(24.,22.,28.,18.,24.)[i%5],(22.,21.,24.,22.,22.)[i%5],7.
    if i==5:m,um,vm='zg_coc',46.,62.
    if i==1280:m,um,vm,z00='zg_nb',26.,31.5,5.6
    if i in(1843,2725):zmin,m=11.9 if i==2725 else 14.,'zg_b3' if i==1843 else 'zg_b4'
    for t,R in b['P']:
        c=np.array(R[0])
        if i==2725 and c[:,0].max()<-115.5 and c[:,1].max()<158.7:continue      # 거리 위를 가로지르는 얇은 벽은 사진에 없어 뺌
        if t=='W':
            if i==2725 and c[:,0].max()<-96 and np.ptp(c[:,2])>5:                 # 자세히 만든 앞면 뒤에 숨을 벽은 조금 안쪽으로
                wallpoly(m,R,zmin,um,vm,z00,-.05);continue
            wallpoly(m,R,zmin,um,vm,z00,0.,.9 if i==5 else .35)
        elif i==5 and c[:,2].max()>30:wallpoly(m,R,zmin,um,vm,z00,0.,.97)
        else:roofpoly('zg_roofd' if i%3 else 'zg_conc',R,zmin)
# 1층 위 층계 사이의 빈틈(백화점 앞면 아래 처마 속)을 막는 판
sheet('zg_roofd',STORE.intersection(box(-125,140,-90,303)),12.2,4.)
# 서쪽 큰길의 가로수와 차선(배경, 자리는 추정)
for i in range(30):
    x,y=(-222.-(i%2)*24.,118.+(i//2)*13.) if i<26 else (-262.-(i-26)*18,236.);tree(x,y,float(Fz(x,y)),7.2+(i*7%5)*.4,2.6+(i*3%4)*.2,400+i)
for x in(-227.,-231.,-235.,-239.):
    for y in np.arange(100,330,8. if x in(-227.,-239.) else 10.):sheet('zg_line',box(x-.08,y,x+.08,y+(8. if x in(-227.,-239.) else 5.)),up(.012) if 0 else (lambda X,Y:Fz(X,Y)+.015))
# ---------- 하늘: 안쪽을 보는 큰 돔
nu,nv=64,16;th=np.linspace(0,2*np.pi,nu+1);ph=np.linspace(-.10,np.pi/2,nv+1);T_h,P_h=np.meshgrid(th,ph);D_=np.stack([np.cos(P_h)*np.cos(T_h),np.cos(P_h)*np.sin(T_h),np.sin(P_h)],-1).reshape(-1,3)
B.addfix('zg_sky',np.array([-150.,200.,0.])+D_*500,-D_,np.c_[T_h.ravel()/(2*np.pi)*2,np.clip(1-P_h.ravel()/(np.pi/2),.002,.998)],[f for j in range(nv) for i in range(nu) for q in[j*(nu+1)+i] for f in([q,q+1,q+nu+2],[q,q+nu+2,q+nu+1])])
# ---------- 걷는 구역
WEST=box(-206.8,214.3,-118,259.4).union(Polygon([(-150,214.4),(-150,186.2),(-112,186.2),(-112,259.4),(-150,259.4)]));EW=EASTP.intersection(Polygon([(-162.8,139.),(-156.3,132.6),(-120,130),(-90,140),(-95,257.),(-135,257.),(-135,190),(-166,150)]))
AREA=unary_union([EW,WEST]).difference(unary_union([Polygon([sp(.1,-9),sp(.1,3.4),sp(5.5,3.4),sp(5.5,9),sp(40,9),sp(40,-9)]),STORE,SBP,HOLE.buffer(.3)]));AREA=unary_union([AREA,RECESS.buffer(.05),HALL.buffer(.02),STW,*[s.buffer(.02) for s in SO]])
AREA=AREA.difference(hq(GT0-2,GT0+.2,-30,30))
frames=[[(-206.8,259.4),(-113.2,259.4)],[(-206.8,215.),(-206.8,259.4)],[(-141.6,186.2),(-127.6,186.2)],[(-162.8,139.),(-156.3,132.6)],[(-113.,257.),(-103.6,257.)]]
for P in frames:
    railing(P,1.05,2.4,3,'zg_metal')
    for a,b in seg(np.array(P[0]),np.array(P[1]),2.4)[::3]:G=Face(a,b);g=float(Fz(*(a+b)/2));[H_.box('zg_orgp',.3,2.0,.03,.06,g+.52,g+.86,'flrtb') for H_ in(G,Face(b,a))]
AREA=AREA.difference(unary_union([o.buffer(.02,join_style=2) for o in OBS])).buffer(-.40,join_style=2).buffer(.40,join_style=2);AREA=max(polys(AREA),key=lambda p:p.area)
OUTZ=Polygon(AREA.exterior,[r for r in AREA.interiors if Polygon(r).area>.03]).simplify(.02)
def soft(r):
    """계단이 땅 밑으로 들어가는 끝의 가로 변은 잘게 나눔: 그 아래로 걸어 내려갈 수 있어 밀기 검사 대상이 아님"""
    c=np.array(r.coords);o=[c[0]]
    for a,b in zip(c,c[1:]):
        k=int(np.hypot(*(b-a))/.4)+1 if any(abs((b-a)@q['d'])<.1*np.hypot(*(b-a)) and s_.buffer(.25).contains(Point((a+b)/2)) for s_,q in zip(SO,SR.values())) else 1;o+=[a+(b-a)*i/k for i in range(1,k+1)]
    return o
OUTZ=Polygon(OUTZ.exterior,[soft(r) for r in OUTZ.interiors]);print('걷는 구역',round(OUTZ.area),'m2, 구멍',len(OUTZ.interiors))
def low(x,y):
    """충돌벽의 아래 높이: 홀과 계단에서는 그곳 바닥, 나머지는 땅"""
    p=Point(x,y)
    if HALL.buffer(.1).contains(p):return F1-.3
    return float(Fz(x,y))-.5
for k,r in enumerate([OUTZ.exterior,*OUTZ.interiors]):
    c=np.array(r.coords)
    for a,b in zip(c,c[1:]):
        m=(a+b)/2;q=GF.inv([m])[0]
        if any(s.buffer(.1).contains(Point(m)) for s in SO):continue
        if abs(q[1]-GT0-.2)<.15 and GU0-.5<q[0]<GU1+.5:continue             # 오다큐 승강장 쪽으로 이어지는 곳은 막지 않음
        z=low(*m);z1=float(Fz(*m))+2.4 if z>5.5 else ZU+2.4;A,C=(*a,z),(*b,z);D,E_=(*b,z1),(*a,z1);B.col.append(np.array([[A,C,D],[A,D,E_],[D,C,A],[E_,D,A]]))
RAISEDZ=[(7.7,True,OUTZ)]
if os.environ.get('WG_OUT'):json.dump([np.array(OUTZ.exterior.coords).tolist(),[np.array(r.coords).tolist() for r in OUTZ.interiors]],open(os.environ['WG_OUT'],'w'))    # mkjson.py가 걷기 경로를 찾을 때 씀
