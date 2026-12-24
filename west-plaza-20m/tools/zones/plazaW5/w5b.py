# w5.py에 이어 도는 뒷부분: 벽, 간판, 가게, 계단, 기둥, 개찰구, 소품
S_,N_,W_,E_=-U,U,-E,E
def vwall(a,b,z0,z1,mat='p5_pan',step=1.3,uvm=2.,base_=False,zr=(),res=RES,col=True):
    """a에서 b로 갈 때 오른쪽을 보는 벽. 세로 줄눈, 가로 줄눈"""
    F,L=between(a,b);n=max(1,int(np.ceil(L/14)));a,b=np.array(a,float),np.array(b,float)
    for i in range(n):B.quad(mat,(*(a+(b-a)*i/n),z0),(*((b-a)/n),0),(0,0,z1-z0),res,uvm,None,col and z0<.1)
    if step:joints(F,L,z0,z1,step,(L%step)/2-step/2 if L%step>.2 else 0)
    rows(F,L,zr)
    if base_:base(a,b)
    return F,L
def cpil(c,hw,z1,ax=U,mat='p5_col',seam=True):
    ay=np.array([-ax[1],ax[0]]);B.box(mat,(*c,0),ax*hw,ay*hw,z1,.045,2.4,True);B.box('granite',(*c,0),ax*(hw+.012),ay*(hw+.012),.09)
    for f in(ax,-ax,ay,-ay):
        F=Fr(B,c+f*hw,f);[F.quad('dark',(-hw,-.0025,z),(2*hw,0,0),(0,0,.006)) for z in np.arange(1.22,z1,1.2)];[F.quad('dark',(x-.003,-.0025,.09),(.006,0,0),(0,0,z1-.09)) for x in(-hw/3,hw/3)] if hw>.6 else None
# ---------------- 높은 홀을 두르는 벽
a,b=(bl(YS)+.02,YS),(bl(223.3)+.02,223.3);FB,LB=between(a,b)              # 광장 쪽 벽: 동쪽을 본다
vwall(a,b,2.90,ZV,step=1.32)
F,L=FB,LB;F.box('steel',-L/2,L/2,-.05,0,2.86,2.96,'yYzZ');F.box('p5_pan',-L/2,L/2,-.10,0,2.96,3.03,'yYzZ')
s0=lambda y:(y-YS)/(223.3-YS)*L-L/2                                                          # y 자리를 벽 위의 x로
x=s0(184.0);F.box('p5_pan',x-.06,s0(206.2)+.06,-.10,0,3.02,3.56,'xXyzZ')
for k,w in (('sgM',4.9),('sgA',5.6),('sgY',6.35),('sgM',4.9)):
    pic(F,x+w/2,w-.02,3.06,.45,k,'p5_lit',-.103,(14,2),uvs(k,0,min(1,w/6.4)));x+=w
WN=lambda e0,e1,n,z0,z1,**k:vwall(P(e0,n),P(e1,n),z0,z1,**k)                                    # 남쪽을 보는 벽
WN(-139.,EM,197.,ZN,ZV,step=1.2);F,L=between(P(-139.,197.),P(EM,197.));F.box('p5_char',-L/2,L/2,-.03,.0,ZN-.01,ZN+.05,'yYz')
F,L=vwall(P(EM,197.),P(EM,183.9),ZM,ZV,step=0);F.box('p5_pan',-L/2,L/2,-.02,.06,ZM-.02,ZM+.10,'yYz')     # 발매기 위 광고 면(서쪽을 본다)
x=-L/2+.55
for k,w in(('A0',1.2),('A1',3.05),('A2',2.5),('A3',2.5),('A4',1.2)):
    x+=w/2;h=1.9;ar=dict(A0=700/1100,A1=1700/1050,A2=1400/1050,A3=1400/1050,A4=700/1100)[k];r=w/h/ar;uv=uvs(k,.5-min(1,r)/2,.5+min(1,r)/2,.5-min(1,1/r)/2,.5+min(1,1/r)/2);framed(F,x,w,3.22,h,k,'p5_ad');B.v['p5_ad'].pop();[q['p5_ad'].pop() for q in(B.n,B.uv,B.lm,B.f)];B.cnt['p5_ad']-=(max(2,int(w/.4))+1)*(max(2,int(h/.4))+1);pic(F,x,w,3.22,h,k,'p5_ad',-.072,(8,5),uv);x+=w/2+.17
    F.box('p5_char',x-.105,x-.065,-.05,0,ZM+.1,ZV,'xXy')
F,L=vwall(P(EM,183.9),P(EB,183.9),ZM,ZV,step=0);F.box('p5_pan',-L/2,L/2,-.02,.06,ZM-.02,ZM+.10,'yYz')
F,L=vwall(P(EB,183.9),P(EB,149.),ZL,ZV,step=0);F.box('p5_pan',-L/2,L/2,-.02,.06,ZL-.02,ZL+.08,'yYz')      # 전광판 면
x=-L/2+.25
for i in range(5):                                                                            # 발차 안내 다섯 판과 매단 난간
    w=2.14;F.box('p5_char',x,x+w,-.34,-.0,ZL+.03,ZL+1.36,'xXyzZ');pic(F,x+w/2,w-.02,ZL+.05,1.29,f'bd{i}','p5_led',-.343,(8,6));x+=w
xb=x;zr=ZL+1.98;F.box('p5_char',-L/2+.1,xb+.1,-.40,-.32,zr-.04,zr+.04,'xXyYzZ')
for q in np.arange(-L/2+.2,xb+.1,1.07):F.box('p5_char',q-.025,q+.025,-.40,0,zr-.03,zr+.03,'xXyzZ');F.box('p5_char',q-.012,q+.012,-.37,-.345,ZL+1.34,zr,'xXyY')
x+=.25
for i in range(6):
    w=3.05;F.box('redm' if i%3==0 else 'steel',x-.05,x+w+.05,-.12,0,ZL+.30,ZL+2.05,'xXyzZ');pic(F,x+w/2,w,ZL+.35,1.65,f'R{i%3}','p5_ad',-.123,(8,5));x+=w+.28
    if x+w>L/2:break
# ---------------- 남쪽 앞면: 백화점의 돌벽, 아치, 승강기 옆 붉은 안내 벽 [추정: 글귀]
TZ=2.75
def south(a,b,z0,z1,**k):return vwall(a,b,z0,z1,**k)
pt=[np.array(q) for q in SF]                                                                  # 서쪽에서 동쪽으로. 벽은 북쪽을 보므로 동쪽에서 서쪽으로 짓는다
F,L=vwall(pt[2],pt[1],0,ZV,'p5_tan',0,3.6,True);F.box('redm',-1.25,1.45,-.03,0,.42,2.86,'xXyzZ');pic(F,.10,2.62,.46,2.36,'info','p5_at',-.033,(6,6));F.box('steel',-1.15,1.25,-.12,0,3.15,4.45,'xXyzZ');F.box('blackm',-1.06,1.16,-.125,-.12,3.24,4.36,'y')
F,L=vwall(pt[1],pt[0],0,ZV,'p5_pan',1.1,2.,True)                                                # 승강기 덩어리와 건물선 사이: 셔터와 검은 그물 상자
F.box('p5_char',-L/2-.05,L/2+.05,-.62,.0,3.35,5.35,'xXyzZ');[F.box('dark',-L/2-.06,L/2+.06,-.632,-.62,z,z+.028,'y') for z in np.arange(3.4,5.32,.075)];F.box('steel',-.9,.9,-.06,0,2.25,2.6,'xXyz');F.quad('p5_shut',(-.86,-.03,0),(1.72,0,0),(0,0,2.27),res=.08,uvm=1.92)
a,b=pt[3],pt[2];F,L=between(a,b);wo=3.4;xc=L/2-.62-wo/2;x0,x1=xc-wo/2,xc+wo/2;ro=wo/2;zt=2.36       # 아치: 반원 유리와 두꺼운 돌 테
for q0,q1 in((-L/2,x0),(x1,L/2)):F.quad('p5_tan',(q0,0,0),(q1-q0,0,0),(0,0,ZV),res=RES,uvm=3.6,collide=True)
nA=28;an=np.linspace(np.pi,0,nA+1);V=[];FF=[];N0=F.d((0,-1,0))
for i,t in enumerate(an):V+=[F.p((xc+ro*np.cos(t),0,zt+.12+ro*np.sin(t))),F.p((xc+ro*np.cos(t),0,ZV))]
ch=B.plane_chart(F.p((x0,0,zt)),F.d((wo,0,0)),F.d((0,0,ZV-zt)),RES)
for i in range(nA):FF+=[[2*i,2*i+2,2*i+3],[2*i,2*i+3,2*i+1]]
V=np.array(V);loc=(V-F.o)@F.R;B.addfix('p5_tan',V,np.tile(N0,(len(V),1)),np.c_[loc[:,0],-loc[:,2]]/3.6,FF,B.cuv(ch,(loc[:,0]-x0)/wo,(loc[:,2]-zt)/(ZV-zt)))
for r0,r1,y in((ro,ro+.16,-.05),(ro-.03,ro,-.03)):                                            # 아치 테
    p_=[F.p((xc+r*np.cos(t),yy,zt+.12+r*np.sin(t))) for t in an for r,yy in((r0,0 if r1>ro+.01 else .3),(r0,y),(r1,y),(r1,0))];p_=np.array(p_);nn=np.array([F.d(q) for t in an for q in((-np.cos(t),0,-np.sin(t)),(0,-1,0),(0,-1,0),(np.cos(t),0,np.sin(t)))])
    B.addfix('p5_tan',p_,nn,np.zeros((len(p_),2)),[f for i in range(nA) for k in range(3) for f in([4*i+k,4*i+k+1,4*i+4+k+1],[4*i+k,4*i+4+k+1,4*i+4+k])])
F.box('p5_tan',x0,x1,-.05,.30,zt-.10,zt+.12,'xXyYzZ');V=np.array([F.p((xc+(ro-.03)*np.cos(t),.12,zt+.12+(ro-.03)*np.sin(t))) for t in an]+[F.p((xc,.12,zt+.12))]);B.addfix('mrefl',V,np.tile(N0,(len(V),1)),np.zeros((len(V),2)),[[i,i+1,nA+1] for i in range(nA)])
for t in an[4:-3:4]:F.box('steel',xc+(ro-.05)*np.cos(t)-.012,xc+(ro-.05)*np.cos(t)+.012,.08,.12,zt+.12,zt+.12+(ro-.05)*np.sin(t),'xXy')
F.quad('p5_plas',(x0,.0,zt-.10),(wo,0,0),(0,1.2,0),sub=(6,2));base(a,F.p((x0,0,0))[:2]);poster(F,-L/2+.62,.62,.85,.92,'note1')
a,b=pt[4],pt[3];F,L=vwall(a,b,0,ZV,'p5_tan',0,3.6,True);pic(F,-.15,3.3,3.05,1.06,'depa','p5_at',-.012,(6,3));F.box('steel',-1.55,.75,-.05,0,1.12,2.36,'xXyzZ');F.box('gloss2',-1.48,.68,-.055,-.05,1.19,2.29,'y');framed(F,1.55,.62,.9,.88,'pos0','p5_ad',.03,.05);F.box('steel',-2.12,-1.92,-.03,0,1.5,1.7,'xXyzZ')
for a,b,k in((pt[5],pt[4],0),(pt[6],pt[5],1)):                                                 # 두 통로 위의 벽: 아래 2.75m까지 트임. 계단 쪽은 더 높이 트임
    z=TZ if k==0 else 4.3;F,L=vwall(a,b,z,ZV,'p5_tan' if k==0 else 'p5_pan',0 if k==0 else 1.1,3.6)
    F.box('steel',-L/2,L/2,-.04,.12,z-.06,z,'yYz')
    if k==0:F.box('p5_purp',-L/2,L/2,-.10,0,2.79,3.29,'xXyzZ');pic(F,-.9,1.96,2.80,.48,'hs1','p5_lit',-.103);pic(F,1.0,1.96,2.80,.48,'hs0','p5_lit',-.103)
for q in(pt[5],pt[6]):B.box('p5_col',(*(q-U*.16),0),E*.17,U*.17,4.3,.07,2.,True)
F,L=between((-92.4,176.05),(-97.0,177.0));F.quad('p5_pan',(-L/2,0,2.6),(L,0,0),(0,0,ZV-2.6),res=.08)
for a,b in(((-91.35,180.95),(-92.4,176.05)),((-97.0,177.0),(-95.9,181.8))):                        # 계단 위 빈 곳의 옆벽
    F,L=between(a,b);F.quad('p5_pan',(-L/2,0,0),(L,0,0),(0,0,ZV),res=.08);F.quad('p5_tan',(L/2,.16,0),(-L,0,0),(0,0,ZV),res=.08,uvm=3.6)
# ---------------- 매점 [계산: 칸 나눔(사진의 각도), 추정: 물건]
ka,kb=np.array([-87.65,182.6]),np.array([-91.15,165.4]);kn=np.array([-90.76,183.25]);dk_=(kb-ka)/np.hypot(*(kb-ka));kb=ka+dk_*(182.6-YS)/abs(dk_[1])
F,L=between(kb,ka)                                                                            # 동쪽을 본다. x는 남쪽에서 북쪽으로
YB=1.25;F.quad('p5_pan',(-L/2,YB,2.80),(L,0,0),(0,0,ZV-2.80),res=.08);F.quad('p5_plas',(-L/2,0,2.80),(L,0,0),(0,YB,0),res=.10);x=L/2;D=2.5      # 가게 지붕 위의 빈 곳: 흰 판, 환기 살, 배관
for q0,q1 in((-L/2+.8,-L/2+5.2),(L/2-8.6,L/2-3.4)):
    F.quad('dark',(q0,YB-.01,3.35),(q1-q0,0,0),(0,0,1.55));[F.quad('p5_pan',(q0,YB-.09,z),(q1-q0,0,0),(0,.06,.05),sub=(3,1)) for z in np.arange(3.37,4.86,.085)]
    for q in np.linspace(q0,q1,5):F.box('p5_pan',q-.02,q+.02,YB-.10,YB,3.33,4.92,'xXy')
    F.box('p5_pan',q0-.02,q1+.02,YB-.11,YB,4.88,4.94,'xXyzZ')
for z,r,y in((3.06,.055,.62),(3.20,.04,.70),(4.98,.05,1.02)):
    F.tube('p5_pan',[(-L/2+.1,y,z),(L/2-.3,y,z)],r,10);[F.box('steel',q-.02,q+.02,y-r-.01,y+r+.01,z-r-.03,z+r+.01,'xXyYz') for q in np.arange(-L/2+.6,L/2,2.1)]
for q in(L/2-9.4,L/2-2.9):F.tube('p5_pan',[(q,.62,3.06),(q,.62,ZV-.02)],.055,10)
F.box('p5_purp',-L/2,L/2+.42,-.42,.0,2.22,2.80,'xXyzZ',res=.06);pic(F,L/2-9.3,6.2,2.25,.52,'kio','p5_at',-.424,(14,2));pic(F,L/2-2.7,5.6,2.25,.52,'kio','p5_at',-.424,(12,2));F.box('steel',-L/2,L/2+.44,-.44,-.40,2.19,2.23,'yYz')
for q in np.arange(-L/2+.8,L/2,1.5):F.box('tube',q-.55,q+.55,-.30,-.26,2.175,2.20,'xXyYz');p=F.p((q,-.28,2.12));L5(*p,2)
def shutp(x0,x1,k,z1=2.2,lit=False):                                                          # 그림을 찍은 셔터: 가는 골
    None;n=int(z1/.10)
    u=A5[k];
    for i in range(n):za,zb=i*z1/n,(i+1)*z1/n;v1=u[3]+(u[1]-u[3])*(za/z1);v0=u[3]+(u[1]-u[3])*(zb/z1);F.quad('p5_at',(x0,-.03,za),(x1-x0,0,0),(0,.014,zb-za-.006),uv=(u[0],v0,u[2],v1),sub=(3,1));F.quad('p5_char',(x0,-.016,zb-.006),(x1-x0,0,0),(0,-.014,.006))
    B.col.append(np.array([[F.p((x0,0,0)),F.p((x1,0,0)),F.p((x1,0,2.2))],[F.p((x0,0,0)),F.p((x1,0,2.2)),F.p((x0,0,2.2))]]))
BAY=[('sh2',1.45,'s'),('door',1.55,'d'),('sh1',2.15,'s'),('sh0',2.0,'s'),('',2.55,'o'),('',2.35,'g'),('',1.5,'c'),('sh2',1.4,'s')]
for k,w,t in BAY:
    x-=w
    if x<-L/2:break
    F.box('p5_purp',x+w-.07,x+w+.05,-.07,.06,0,2.22,'xXy',collide=True);a,b=x+.05,x+w-.07
    if t=='s':shutp(a,b,k)
    elif t=='d':
        F.box('p5_purp',a,b,-.0,.05,0,2.2,'y',res=.06,collide=True);F.quad('dark',((a+b)/2-.004,-.003,0),(.008,0,0),(0,0,1.95));[F.box('white',q-.14,q+.14,-.02,0,1.0,1.22,'xXyzZ') for q in((a+b)/2-.32,(a+b)/2+.32)]
        for i,(u,v,w_,h_) in enumerate(((-.05,1.72,.9,.34),(-.28,1.36,.42,.33),(.30,1.36,.42,.33))):pic(F,(a+b)/2+u,w_,v,h_,('hy','nt3','nt1')[i],'p5_at',-.006)
    else:
        cx=(a+b)/2                                                                            # 안이 보이는 가게
        F.quad('p5_pan',(a,D,0),(b-a,0,0),(0,0,2.5),res=.1);F.quad('jrdark',(a,0,.004),(b-a,0,0),(0,D,0),uvm=1.2);F.quad('white',(a,D,2.45),(b-a,0,0),(0,-D,0),sub=(4,4))
        for q in(a,b):F.quad('p5_pan',(q,D if q==a else 0,0),(0,-D if q==a else D,0),(0,0,2.5),sub=(4,4))
        for y in(.5,1.4):F.box('tube',cx-.5,cx+.5,y-.02,y+.02,2.40,2.43,'xXyYz');p=F.p((cx,y,2.36));L5(*p,2)
        n=max(1,int((b-a)/1.22))
        for i in range(n):q=F.p((a+(i+.5)*(b-a)/n,D-.26,0))[:2];pl(('shelf_drink','shelf_snack','shelf_mix')[(i+(t=='g'))%3] if (b-a)/n>1.0 else 'shelf_low',q,F.d((0,-1,0))[:2],0,False)
        if t=='g':
            F.box('p5_purp',a,b,-.03,.02,0,.42,'xXyZ',collide=True);[F.box('steel',q-.02,q+.02,-.02,.02,.42,2.2,'xXyY') for q in(a+.02,cx,b-.02)];F.quad('kglasst',(a,-.005,.42),(b-a,0,0),(0,0,1.78));pl('gondola',F.p((cx,1.1,0))[:2],F.d((0,-1,0))[:2],0,False)
            for i,k_ in enumerate(('pos0','nt4','nt6','nt2')):pic(F,a+.35+i*.5,.36,.62+(i%2)*.1,.5,k_,'p5_at',-.02)
        if t=='o':pl('register',F.p((a+.7,.75,0))[:2],F.d((0,-1,0))[:2],0,False);pl('gondola',F.p((b-.75,1.15,0))[:2],F.d((0,-1,0))[:2],0,False)
        if t=='c':pl('jw_cooler_glass',F.p((cx,.45,0))[:2],F.d((0,-1,0))[:2],0,False)
        if t!='g':solid([F.p((a,.08,0))[:2],F.p((b,.08,0))[:2]],0,2.2)
fE=F.d((0,-1,0))[:2]
for nm,xx,y in(('jw_boxes_shop',L/2-5.2,-.30),('jw_crates_stack',L/2-10.35,-.30),('jw_wire_rack',L/2-9.15,-.34),('jw_spin_rack',L/2-7.55,-.42),('jw_crates_dolly',L/2-12.3,-.36),('jw_wagon_sale',L/2-14.2,-.55)):
    if xx>-L/2+.4:pl(nm,F.p((xx,y,0))[:2],fE)
F,L=between(ka,kn);F.box('p5_purp',-L/2-.4,L/2,-.40,0,2.22,2.80,'xXyzZ',res=.06);pic(F,0,3.0,2.26,.50,'kio','p5_at',-.404,(6,2),uvs('kio',0,.56));F.quad('p5_pan',(-L/2,.02,2.72),(L,0,0),(0,0,ZV-2.72),res=.08);F.quad('p5_purp',(-L/2,0,0),(L,0,0),(0,0,2.25),res=.06,collide=True);framed(F,-.72,1.3,.35,1.72,'sh2','p5_at',.03,.03);framed(F,.78,1.3,.62,1.22,'mp1','p5_at',.04,.05)
F,L=between(kn,pt[6]);F.quad('p5_pan',(-L/2,0,0),(L,0,0),(0,0,ZV),res=.08,collide=True)
# ---------------- 가운데 바닥판(찻집): 띠 간판, 유리 난간
def slab(a,b,west,sg,name=None):
    F,L=between(a,b);F.box('steel',-L/2,L/2,-.03,.30,ZN-.03,ZN+.05,'xXyYz');F.quad('p5_pan',(-L/2,0,ZN+.05),(L,0,0),(0,0,.5),res=.06);x=-L/2+.03
    if sg:
        F.box('p5_pan',-L/2,L/2,-.07,0,ZN+.05,ZN+.42,'xXyzZ');W=L-.06;tot=sum(w for _,w in sg)
        for k,w in sg:w_=w/tot*W;q=min(1,w_/(.33/190*2700));pic(F,x+w_/2,w_-.02,ZN+.07,.33,k,'p5_lit',-.073,(max(3,int(w_/.5)),1),uvs(k,0,q));x+=w_
    F.box('steel',-L/2,L/2,-.05,.0,ZN+.44,ZN+.54,'xXyzZ');z=ZN+.54
    if west:
        F.box('p5_pan',-L/2,L/2,-.05,.02,z,z+.90,'xXyzZ');n=max(1,round(L/7.4));w=L/n
        for i in range(n):
            pic(F,-L/2+(i+.5)*w,w-.01,z+.03,.84,'gal','p5_at',-.054,(14,3),uvs('gal',.5-min(.5,w/7.4/2),.5+min(.5,w/7.4/2)));pic(F,-L/2+i*w+.42,.80,z+.05,.80,'gtag','p5_at',-.057,(2,2))
        z+=.90;F.box('steel',-L/2,L/2,-.06,.04,z,z+.04,'xXyYzZ');z+=.04;zt=4.72
    else:zt=4.12
    n=max(1,round(L/1.9))
    for i in range(n):F.quad('kglasst',(-L/2+i*L/n+.02,.02,z),(L/n-.04,0,0),(0,0,zt-z));F.quad('kglasst',(-L/2+(i+1)*L/n-.02,.03,z),(-L/n+.04,0,0),(0,0,zt-z))
    for x in np.linspace(-L/2+.02,L/2-.02,n+1):F.box('steel',x-.018,x+.018,.0,.04,z,zt+.02,'xXyY')
    F.box('steel',-L/2,L/2,-.015,.055,zt,zt+.05,'xXyYzZ');return F,L
F,L=slab(P(MW,176.5),P(MW,NS),True,[('sgE',3.6),('sgB',5.7),('sgB',5.4)])
c=L/2-3.2;F.box('p5_pan',c-1.7,c+1.7,-.04,.0,3.98,4.66,'xXyYzZ');pic(F,c,3.3,4.0,.64,'cafe','p5_at',-.044,(6,2))
F,L=slab(P(MW2,184.38),P(MW2,176.5),True,[('sgM',5.0),('sgE',2.8)])
slab(P(MW2,176.5),P(MW,176.5),True,None)
F,L=(0,0)
F,L=slab(P(ME,NS),P(ME,184.38),False,[('sgY',3.8),('sgM',6.2),('sgA',6.2),('sgE',4.6)])
F,L=(0,0)
flat('stone',Pg((MW,NS),(ME,NS),(ME,184.4),(MW2,184.4),(MW2,176.5),(MW,176.5)),ZN+.53,uvm=1.2,res=.10)
F,L=between(P(ME,NS),P(MW,NS));F.quad('p5_tan',(-L/2,0,ZN),(L,0,0),(0,0,ZV-ZN),res=.08,uvm=3.6)          # 바닥판 남쪽 끝의 벽
for e,n in((-133.6,166.2),(-133.7,170.9),(-133.4,180.4),(-129.0,168.2),(-128.8,177.6)):p=P(e,n);PP.place(B,'pl_planter',*p,PP.facing(*W_),ZN+.53,False)
F,L=between(P(ME,184.4),P(MW2,184.4));n=5                                                       # 찻집 어귀: 계단참 앞의 닫힌 유리문
for i in range(n):x=-L/2+i*L/n;F.quad('kglasst',(x+.03,0,2.97),(L/n-.06,0,0),(0,0,2.2));F.quad('kglasst',(x+L/n-.03,.01,2.97),(-L/n+.06,0,0),(0,0,2.2));F.box('steel',x-.025,x+.025,-.03,.03,2.95,5.2,'xXyY')
F.box('steel',-L/2,L/2,-.03,.03,5.17,5.23,'xXyYzZ');pic(F,.0,2.4,4.55,.48,'cafe','p5_at',-.034)
B.col.append(np.array([[F.p((-L/2,0,2.9)),F.p((L/2,0,2.9)),F.p((L/2,0,5.2))],[F.p((-L/2,0,2.9)),F.p((L/2,0,5.2)),F.p((-L/2,0,5.2))]]))
# ---------------- 매표소: 창구, 안쪽 방, 초록 모서리
F,L=between(K1,K2);w=6.9;D=1.55
for s in(-1,1):
    x=s*(L/2-.28);F.box('jrgreen',x-.285,x+.285,-.02,0,0,ZN,'xXyZ',res=.05,collide=True);pic(F,x,.56,0,ZN,'grn','p5_at',-.024,(2,6));F.quad('p5_pan',(s*w/2,0 if s>0 else D,0),(0,D if s>0 else -D,0),(0,0,ZN),res=.08)
F.quad('p5_at',(-w/2,D,1.02),(w,0,0),(0,0,1.36),uv=uvs('tkin'),sub=(12,4));F.quad('p5_plas',(-w/2,D,2.36),(w,0,0),(0,-D,0),sub=(10,3));F.quad('p5_pan',(-w/2,0,1.0),(w,0,0),(0,D,0),sub=(10,3))
F.box('p5_col',-w/2,w/2,-.14,.38,.08,1.0,'xXyY',res=.05,uvm=1.2,collide=True);F.box('blackm',-w/2,w/2,-.09,.3,0,.08,'xXy');joints(F,w,.1,.98,1.12);F.box('steel',-w/2,w/2,-.20,.42,1.0,1.045,'xXyYZz',res=.05);F.tube('steel',[(-w/2,-.27,.93),(w/2,-.27,.93)],.024,8)
[F.box('steel',x-.015,x+.015,-.27,-.14,.915,.94,'xXyz') for x in np.arange(-w/2+.3,w/2,1.1)]
F.box('white',-w/2,w/2,-.10,.10,2.02,ZN,'xXyYz');pic(F,0,w-.04,2.045,.355,'tkh','p5_lit',-.104,(14,2))
for y in(.7,):
    for x in(-2.5,-1.25,0,1.25,2.5):F.box('tube',x-.55,x+.55,y-.03,y+.03,2.31,2.345,'xXyYz');p=F.p((x,y,2.26));L5(*p,1)
for i in range(6):                                                                            # 창구 여섯: 유리, 화면, 봉투 구멍, 종이
    x=-w/2+.58+i*1.148;F.box('steel',x-.585,x-.560,-.02,.01,1.045,2.02,'xXyY');F.quad('kglasst',(x-.56,-.005,1.18),(1.12,0,0),(0,0,.84));F.box('steel',x-.56,x+.56,-.015,.0,1.17,1.19,'yZz')
    F.box('blackm',x-.24,x+.18,.55,.60,1.28,1.60,'xXyYzZ');F.box('blackm',x-.05,x+.0,.52,.62,1.045,1.28,'xXyY');F.quad('ledblue',(x-.215,.548,1.30),(.37,0,0),(0,0,.27)) if i%2 else pic(F,x-.03,.37,1.30,.27,'tkin','p5_ad',.548,(1,1),uvs('tkin',.12,.18,.72,.95))
    F.box('plastic',x+.24,x+.46,.10,.36,1.045,1.20,'xXyYZ');F.box('plastic',x-.52,x-.30,.15,.40,1.045,1.13,'xXyYZ');pic(F,x+.32,.24,1.62,.32,f'nt{i%8}','p5_at',-.010,(1,1))
    if i in(1,2,4):pic(F,x-.34,.26,1.58,.36,f'nt{(i+3)%8}','p5_at',-.010,(1,1))
    q=F.p((x,1.0,0))[:2];F.box('p5_char',x-.24,x+.24,1.0,1.10,.9,1.45,'xXyZ')
for s in(-1,1):pl('jw_write_desk' if s>0 else 'flyer_stand',F.p((s*(L/2-.28),-.42,0))[:2],F.d((0,-1,0))[:2])
SF_=F.d((0,-1,0))[:2]
# ---------------- 계단 덩어리: 옆벽(간판), 계단, 유리 [계산: 꼭대기 높이 3.55, 기울기]
def side(a,b,east):
    """a: 매표소 모서리, b: 계단 아래 끝. t는 a에서 잰 거리"""
    a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));u=(b-a)/L;nrm_=np.array([u[1],-u[0]])*(1 if east else -1);F=Fr(B,a,nrm_);sg=1 if F.ex[:2]@u>0 else -1;X=lambda t:sg*t
    def Q(m,t0,t1,z0,z1,res=RES,y=0.,uvm=2.):x0,x1=sorted((X(t0),X(t1)));F.quad(m,(x0,y,z0),(x1-x0,0,0),(0,0,z1-z0),res=res,uvm=uvm)
    Q('p5_pan',.33,1.87,0,ZN+.55,y=-.01);solid([a,b],0,3.4)
    top=lambda t:np.interp(t,[3.45,5.85,L-.35,L],[3.55,3.55,.97,.97]);ts=np.r_[np.arange(3.45,5.85,.8),np.arange(5.85,L,.8),L];V=[];z=[]
    for t in ts:V+=[F.p((X(t),0,0)),F.p((X(t),0,top(t)))]
    V=np.array(V);n=len(ts);tl=(V-F.o)@F.R;ch=B.plane_chart(F.p((min(X(3.45),X(L)),0,0)),F.d((L-3.45,0,0)),(0,0,3.55),.04);xl=min(X(3.45),X(L));B.addfix('p5_col',V,np.tile(F.d((0,-1,0)),(2*n,1)),np.c_[tl[:,0],-tl[:,2]]/2.4,[f for i in range(n-1) for f in([2*i,2*i+2,2*i+3],[2*i,2*i+3,2*i+1])],B.cuv(ch,(tl[:,0]-xl)/(L-3.45),tl[:,2]/3.55))
    for t in np.arange(4.6,L-.3,1.15):F.quad('dark',(X(t)-.004,-.003,0),(.008,0,0),(0,0,top(t)-.10))
    for t0,t1 in zip(ts,ts[1:]):                                                             # 반들거리는 갓돌
        z0,z1=top(t0),top(t1);p=[F.p((X(t0),-.05,z0)),F.p((X(t1),-.05,z1)),F.p((X(t1),.34,z1)),F.p((X(t0),.34,z0))];hh=np.array([0,0,.09]);nn=np.cross(p[1]-p[0],p[3]-p[0]);nn*=np.sign(nn[2]);nn/=np.linalg.norm(nn);B.addfix('steel',np.array(p)+hh,np.tile(nn,(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        for i,j,d_ in((0,1,(0,-1,0)),(3,2,(0,1,0))):B.addfix('steel',[p[i],p[j],p[j]+hh,p[i]+hh],np.tile(F.d(d_),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        if t0>=3.4:                                                                          # 안쪽 면과 유리 난간
            B.addfix('p5_pan',[F.p((X(t0),.30,0)),F.p((X(t1),.30,0)),F.p((X(t1),.30,z1)),F.p((X(t0),.30,z0))],np.tile(F.d((0,1,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
            if not east or t0>5.8:
                g=[F.p((X(t0),.15,z0+.09)),F.p((X(t1),.15,z1+.09)),F.p((X(t1),.15,z1+.95 if not east else z1+.70)),F.p((X(t0),.15,z0+.95 if not east else z0+.70))]
                if not east:[B.addfix('kglasst',g,np.tile(F.d(d_),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]]) for d_ in((0,-1,0),)]
    F.box('steel',X(L)-.03,X(L)+.03,-.05,.36,0,1.02,'xXyYZ');return F,X,L,Q,top,u,nrm_
F,X,L,Q,top,uE,nE=side(K2,KN2,True)
framed(F,X(.76),.62,.55,1.35,'nt0','p5_at',.02,.025);framed(F,X(1.47),.62,.55,1.35,'mp1','p5_at',.02,.025);hp_=.79;c=CH
for c_,h_ in((CH,ZV),(CW,ZV)):B.box('p5_col',(*c_,0),E*hp_,U*hp_,h_,.05,2.4,True)
Fh=Fr(B,c+E*hp_,E);pic(Fh,.0,.96,1.0,1.10,'hrt','p5_at',-.006,(3,3));[Fh.quad('dark',(-hp_,-.003,z),(2*hp_,0,0),(0,0,.007)) for z in(1.2,2.42,3.6,4.8)];Fh.quad('dark',(-.004,-.003,0),(.008,0,0),(0,0,ZV))
Fw=Fr(B,CW-E*hp_,-E);[Fw.quad('dark',(-hp_,-.003,z),(2*hp_,0,0),(0,0,.007)) for z in(1.2,2.42,3.6,4.8)]
def Tb(t0,t1,z0,z1,k,mat='p5_at',a=0,b=1,c=0,d_=1,y=-.02):x0,x1=sorted((X(t0),X(t1)));F.box('white',x0-.015,x1+.015,y,0,z0-.015,z1+.015,'xXyzZ');F.quad(mat,(x0,y-.002,z0),(x1-x0,0,0),(0,0,z1-z0),uv=uvs(k,a,b,c,d_),sub=(max(2,int((x1-x0)/.4)),max(2,int((z1-z0)/.4))))
# 위쪽 판들은 비탈에 맞춰 사다리꼴로 자른다
def slope(t0,t1,z0,k,a,b,c,d_,zcap):
    n=8;V=[];UV=[];tt=np.linspace(t0,t1,n+1);u=uvs(k,a,b,c,d_)
    for t in tt:
        zt=min(zcap,top(t)-.10);zt=max(zt,z0+.01)
        for z in(z0,zt):V.append(F.p((X(t),-.022,z)));UV.append((u[0]+(u[2]-u[0])*(t-t0)/(t1-t0),u[3]+(u[1]-u[3])*(z-z0)/(zcap-z0)))
    B.addfix('p5_at',V,np.tile(F.d((0,-1,0)),(len(V),1)),UV,[f for i in range(n) for f in([2*i,2*i+2,2*i+3],[2*i,2*i+3,2*i+1])])
slope(3.55,8.15,2.12,'hw0',0,1,0,1,3.45)                                                       # 별관 안내: 식당, 매장
F.quad('p5_pan',(min(X(3.6),X(4.35)),-.012,.06),(.75,0,0),(0,0,2.0));F.box('steel',min(X(3.66),X(4.29)),max(X(3.66),X(4.29)),-.02,0,.12,.86,'y');[F.box('dark',X(3.975)-.27,X(3.975)+.27,-.022,-.02,z,z+.02,'y') for z in np.arange(.18,.82,.05)];pic(F,X(3.975),.44,1.5,.3,'bank','p5_at',-.016)
Tb(4.45,5.85,.58,2.02,'mp0');Tb(5.87,7.36,.58,2.02,'mp1');Tb(7.38,8.72,.66,2.02,'gift');slope(8.78,10.75,1.02,'org',0,1,0,1,2.02)
F.box('steel',X(6.6)-.17,X(6.6)+.17,-.16,0,.02,.44,'xXyZ')
F,X,Lw,Q,top,uW,nW=side(K1,KN1,False)
x0,x1=sorted((X(.86),X(4.86)));F.box('p5_col',x0-.10,x1+.10,-.10,0,2.52,2.66,'xXyzZ');F.quad('p5_shut',(x0,-.03,0),(x1-x0,0,0),(0,0,2.54),res=.05,uvm=1.92);[F.box('p5_col',q-.06,q+.06,-.10,0,0,2.54,'xXy',res=.05) for q in(x0-.03,x1+.03)]     # 서쪽 면의 큰 셔터와 비스듬히 튀어나온 간판 [계산: 자리]
x0,x1=sorted((X(.72),X(4.70)));F.box('p5_blue',x0,x1,-.34,0,2.68,3.76,'xXyzZ',res=.06);pic(F,(x0+x1)/2,x1-x0-.04,2.70,1.04,'hsb','p5_ad',-.344,(8,4));x=X(.66);F.box('p5_blue',x-.07,x+.07,-.36,0,0,2.68,'xXy',res=.05,collide=True);F.box('p5_blue',x-.07,x+.07,-1.05,-.36,0,2.10,'xXyYZ',res=.05,collide=True);G_=Fr(B,F.p((x,-.71,0))[:2]+F.ex[:2]*(-.071 if F.ex[:2]@uW<0 else .071)*-1,-uW);pic(G_,0,.60,.35,1.6,'gift','p5_ad',-.004)
xa,xb=sorted((X(.8),X(4.9)));F.quad('p5_tan',(xa,-1.75,.0035),(xb-xa,0,0),(0,1.70,0),res=.08,uvm=2.4);xm=(xa+xb)/2                                          # 셔터 앞의 붉은 돌바닥과 별무늬
for k in range(8):
    a0,a1=np.pi/4*k,np.pi/4*(k+.5);r=(.62,.44)[k%2];a2=np.pi/4*(k-.5)
    for m,b in(('granite',a1),('stone',a2)):p=[F.p((xm,-.9,.0055)),F.p((xm+r*np.cos(a0),-.9+r*np.sin(a0),.0055)),F.p((xm+.25*np.cos(b),-.9+.25*np.sin(b),.0055))];p=p if m=='granite' else [p[0],p[2],p[1]];B.addfix(m,p,np.tile([0,0,1.],(3,1)),np.zeros((3,2)),[[0,1,2]])
x0,x1=sorted((X(5.05),X(6.55)));tw=np.array([[5.05,.55],[6.55,.55],[6.55,1.20],[5.05,1.84]]);V=[F.p((X(t),-.012,z)) for t,z in tw];u_=uvs('win');UV=np.array([[u_[0]+(u_[2]-u_[0])*(t-5.05)/1.5,u_[3]+(u_[1]-u_[3])*(z-.55)/1.29] for t,z in tw]);B.addfix('p5_ad',V,np.tile(F.d((0,-1,0)),(4,1)),UV,[[0,1,2],[0,2,3]])       # 따뜻한 불이 켜진 사다리꼴 창
for a,b in((0,1),(1,2),(2,3),(3,0)):B.tube('steel',[V[a],V[b]],.018,6)
NST=20;RUN=.277;HL=2.95;t0=5.62;Fst=Fr(B,(K1+K2)/2,-U);wst=np.hypot(*(K2-K1))/2-.32;yy=lambda t:-1  # 계단: 북쪽에서 남쪽으로 오른다
def ST(t):return (K1+K2)/2+U*t
rs=HL/NST
for i in range(NST):
    ta=t0+(NST-i)*RUN;z=i*rs;G_=Fr(B,ST(ta),U);G_.quad('p5_col',(-wst,0,z),(2*wst,0,0),(0,0,rs),res=.06,uvm=2.4);G_.quad('granite',(-wst,0,z+rs),(2*wst,0,0),(0,RUN,0),res=.06,uvm=1.);G_.box('p5_char',-wst,wst,-.012,.035,z+rs-.004,z+rs+.003,'yZ')
G_=Fr(B,ST(t0),U);G_.quad('granite',(-wst,0,HL),(2*wst,0,0),(0,t0-1.95,0),res=.06,uvm=1.)
lowp,hig=ST(t0+NST*RUN),ST(t0);sx=np.array([U[1],-U[0]])*wst                                    # 충돌: 비탈 하나와 계단참
A_,B_,C_,D_=[np.r_[q,z] for q,z in((lowp+sx,0),(lowp-sx,0),(hig-sx,HL),(hig+sx,HL))];B.col.append(np.array([[A_,B_,C_],[A_,C_,D_]]));e_=ST(1.95);SXS=sx.copy();B.col.append(np.array([[np.r_[hig+sx,HL],np.r_[hig-sx,HL],np.r_[e_-sx,HL]],[np.r_[hig+sx,HL],np.r_[e_-sx,HL],np.r_[e_+sx,HL]]]))
for s in(-1,1):solid([ST(1.95)+sx*s,lowp+sx*s],0,5.0)
for s in(-1,0,1):                                                                             # 손잡이: 양쪽과 가운데
    q=[(*(ST(t)+sx*s*.985),(HL if t<=t0 else HL-(t-t0)/RUN*rs)+.86) for t in(3.0,t0,t0+NST*RUN+.2)];B.tube('steel',q,.021,10)
    for t in np.arange(3.2,t0+NST*RUN,1.1):p=ST(t)+sx*s*.985;z=HL if t<=t0 else HL-(t-t0)/RUN*rs;B.tube('steel',[(*p,z),(*p,z+.86)],.016,8) if s==0 else None
F=Fr(B,KN1-uW*.2+sx*0,U);[pic(Fr(B,ST(t0-1.2)-sx*.9 if s<0 else ST(t0-1.2)+sx*.9,U),0,.55,3.7,1.3,'pos1','p5_at',0) for s in()]
F,L=between(P(ME,184.41),P(MW2,184.41))
# ---------------- 서쪽 가게 덩어리: 남쪽은 과자점, 동쪽은 셔터와 잡화점
F,L=vwall(W1_,W2_,0,ZV,'p5_pan',0,2.);F.box('p5_col',-L/2,-L/2+.62,-.10,0,0,3.5,'xXyZ',res=.05,uvm=2.,collide=True);F.box('blackm',-L/2+.70,L/2+.02,-.16,0,2.18,2.98,'xXyzZ',res=.06);pic(F,.42,2.7,2.34,.45,'swh','p5_lit',-.163)
F.quad('p5_shut',(-L/2+.80,-.03,0),(2.35,0,0),(0,0,1.80),res=.05,uvm=1.92);F.box('p5_char',L/2-.68,L/2+.02,-.14,0,0,2.18,'xXy',res=.05,collide=True);pic(F,L/2-.34,.56,.95,1.05,'pos1','p5_ad',-.144)
for i,k in enumerate(('nt5','nt1','nt7')):pic(F,-L/2+1.22+i*.76,.70,1.82,.34,('hw0','hw0','hw0')[i],'p5_ad',-.034,(2,1),uvs('hw0',(.02,.10,.20)[i],(.10,.19,.29)[i],.48,.68))
def louvre(F,x0,x1,z0,z1,m='p5_tan'):                                                                    # 어두운 가로 살 [계산: 사진]
    F.quad('dark',(x0,-.01,z0),(x1-x0,0,0),(0,0,z1-z0));F.box('steel',x0,x1,-.10,0,z0-.05,z0,'xXyzZ')
    for z in np.arange(z0+.03,z1-.04,.085):F.quad(m,(x0,-.03,z),(x1-x0,0,0),(0,-.055,.048),sub=(max(1,int((x1-x0)/1.5)),1))
    for x in np.arange(x0,x1+.01,(x1-x0)/max(1,round((x1-x0)/1.3))):F.box('p5_char',x-.012,x+.012,-.09,0,z0,z1,'xXy')
louvre(F,-L/2+.62,L/2,3.35,ZV,'mbase')
F,L=vwall(W2_,W3_,0,ZV,'p5_pan',0,2.);X0=-L/2
F.box('blackm',X0,X0+3.75,-.10,0,2.20,2.98,'xXyzZ',res=.06);pic(F,X0+1.3,2.3,2.34,.383,'swh','p5_at',-.103);F.box('p5_char',X0,X0+.62,-.06,0,0,2.2,'xXy',res=.05);F.quad('p5_shut',(X0+.66,-.03,0),(3.0,0,0),(0,0,2.2),res=.05,uvm=1.92);louvre(F,X0,X0+3.75,3.05,ZV)
F.box('steel',X0+3.75,X0+4.20,-.07,0,0,3.3,'xXyZ',res=.05,collide=True);x=X0+4.20;Lb=L/2-x;F.box('p5_pan',x,L/2,-.16,0,2.72,3.25,'xXyzZ',res=.06);louvre(F,x,L/2,3.30,ZV)
F.box('p5_blue',x,L/2,-.30,0,2.12,2.70,'xXyzZ',res=.06);n=max(1,round(Lb/5.8))
for i in range(n):w=Lb/n;pic(F,x+(i+.5)*w,w,2.17,.48,'nonh','p5_at',-.304,(12,2),uvs('nonh',1-min(1,w/(.48/190*2700)),1))
F.box('p5_blue',x+.03,x+.34,-.08,0,0,2.12,'xXy',res=.05,collide=True);[F.quad('white',(q,-.084,.10),(.012,0,0),(0,0,1.95)) for q in np.arange(x+.07,x+.31,.045)];xa=x+.38
def shut2(x0,x1,k,z1):
    u=A5[k];n=int(z1/.10)
    for i in range(n):za,zb=i*z1/n,(i+1)*z1/n;v1=u[3]+(u[1]-u[3])*(za/z1);v0=u[3]+(u[1]-u[3])*(zb/z1);F.quad('p5_at',(x0,-.05,za),(x1-x0,0,0),(0,.014,zb-za-.006),uv=(u[0],v0,u[2],v1),sub=(3,1));F.quad('p5_char',(x0,-.036,zb-.006),(x1-x0,0,0),(0,-.014,.006))
shut2(xa,xa+1.55,'non',2.10);xg=xa+1.62;ge=L/2-.35;D=.62                                        # 유리 앞면 안의 진열
n=int((ge-xg)/1.35);wg=(ge-xg)/n
for i in range(n):
    a=xg+i*wg;F.box('steel',a-.03,a+.03,-.34,-.26,0,2.12,'xXyY');F.quad('kglasst',(a+.03,-.30,.10),(wg-.06,0,0),(0,0,2.0));q=F.p((a+wg/2,-.03,0))[:2]
    pl(('jw_cosme','shelf_mix','jw_cosme','shelf_snack','shelf_low')[i%5] if wg>1.25 else 'shelf_low',F.p((a+wg/2,.18,0))[:2],F.d((0,-1,0))[:2],0,False)
    F.box('tube',a+.15,a+wg-.15,-.20,-.17,2.07,2.10,'xXyYz');p=F.p((a+wg/2,-.18,2.03));L5(*p,2)
F.box('steel',xg,ge,-.36,-.24,0,.10,'xXyYZ');solid([F.p((xg-.05,-.33,0))[:2],F.p((ge,-.33,0))[:2]]);F.box('p5_col',ge,L/2,-.34,0,0,2.12,'xXy',res=.05,collide=True)
fE2=F.d((0,-1,0))[:2]
for nm,q in(('jw_spin_rack',xg+.9),('jw_capsule',L/2-1.4)):pl(nm,F.p((q,-.66,0))[:2],fE2)
F,L=between(W3_,W4_)                                                                     # 북쪽 면: 무늬 셔터, 소화전 기둥, 유리문 가게, 세로 광고 [계산: 차례와 폭, 추정: 그림]
def wq(x0,x1,z0,z1,m='p5_pan'):F.quad(m,(x0,0,z0),(x1-x0,0,0),(0,0,z1-z0),res=RES)
wq(-L/2,-L/2+2.2,0,ZN+.05);x=-L/2+.08;u=A5['rpat'];F.quad('p5_at',(x,-.03,0),(2.05,0,0),(0,0,2.04),uv=u,sub=(6,6));[F.quad('p5_char',(x,-.033,z),(2.05,0,0),(0,0,.006)) for z in np.arange(.1,2.0,.1)]
F.box('p5_blue',-L/2,-L/2+2.2,-.22,0,2.06,ZN,'xXyz',res=.06);pic(F,-L/2+1.1,2.16,2.08,.32,'nonh','p5_at',-.224,(6,1),uvs('nonh',.6,1.))
F.box('p5_col',-L/2+2.2,-L/2+3.5,-.06,.0,0,ZN+.02,'xXy',res=.05);x=-L/2+2.85;F.box('steel',x-.32,x+.32,-.085,-.06,.62,1.95,'xXyzZ');[F.box('redm',x+q-.05,x+q+.05,-.13,-.085,1.70,1.80,'xXyzZ') for q in(-.12,.12)];F.box('dark',x-.03,x+.03,-.09,-.085,1.2,1.24,'y')
xa,xb=-L/2+3.5,-L/2+5.75;D=1.15;F.quad('p5_pan',(xa,D,0),(xb-xa,0,0),(0,0,ZN),res=.08);F.quad('jrdark',(xa,0,.004),(xb-xa,0,0),(0,D,0));F.quad('white',(xa,D,2.36),(xb-xa,0,0),(0,-D,0),sub=(4,3));F.quad('p5_pan',(xa,0,0),(0,D,0),(0,0,ZN),sub=(3,4));F.quad('p5_pan',(xb,D,0),(0,-D,0),(0,0,ZN),sub=(3,4))
F.box('tube',xa+.3,xb-.3,.5,.54,2.32,2.35,'xXyYz')
for q in(.3,.8):p=F.p((xa+q*(xb-xa),.52,2.28));L5(*p,2)
for i,k in enumerate(('jw_spin_rack','shelf_mix')):pl(k,F.p((xa+.55+i*1.12,D-.34,0))[:2],F.d((0,-1,0))[:2],0,False)
F.box('p5_blue',xa,xb+.38,-.10,.0,2.10,ZN,'xXyz',res=.06);pic(F,(xa+xb+.38)/2,xb-xa+.34,2.12,.28,'nonh','p5_at',-.104,(6,1),uvs('nonh',.0,.42));[F.box('p5_col',q-.03,q+.03,-.03,.03,0,2.10,'xXyY') for q in(xa+.03,(xa+xb)/2,xb-.03)];F.box('p5_col',xa,xb,-.03,.03,0,.10,'yYZ');F.quad('kglasst',(xa+.06,0,.10),(xb-xa-.12,0,0),(0,0,1.98));solid([F.p((xa,0,0))[:2],F.p((xb,0,0))[:2]])
F.box('p5_blue',xb,xb+.38,-.06,0,0,2.10,'xXy',res=.05);[F.quad('white',(q,-.063,.05),(.010,0,0),(0,0,2.0)) for q in np.arange(xb+.05,xb+.34,.04)];F.box('p5_char',xb+.40,xb+1.58,-.12,0,0,ZN,'xXy',res=.05);pic(F,xb+.99,1.06,.08,2.27,'blk','p5_ad',-.124,(3,6));F.box('p5_col',xb+1.57,L/2,-.05,0,0,ZN,'xXy',res=.05);solid([W3_,W4_]);PP.place(B,'jw_rail_short',*F.p((xa+1.0,-.85,0))[:2],PP.facing(*F.d((0,-1,0))[:2]),0.,True)
Q1,Q2,Q3,Q4=(np.array(q) for q in((-106.72,228.32),(-102.92,227.52),(-102.55,229.12),(-98.98,228.42)))      # 맞은편(북쪽) 벽: 큰 보관함, 복권 매점 셔터, 식당가 안내
F,L=between(Q1,Q2);F.quad('p5_pan',(-L/2,0,0),(L,0,0),(0,0,ZN+.02),res=RES);F.box('brick',-L/2,-L/2+.30,-.05,0,0,ZN,'xXy',res=.05,uvm=2.4);x=-L/2+.32;w=1.52;F.box('p5_pan',x,x+w,-.55,0,.06,2.0,'xXyZ',res=.05);F.box('steel',x,x+w,-.50,0,0,.06,'xXy')
for i in range(4):
    a=x+.02+i*w/4
    if i==2:F.box('p5_char',a,a+w/4-.02,-.56,-.55,.10,1.96,'y');pic(F,a+w/8-.01,.26,1.30,.34,'tkin','p5_ad',-.563,(1,1),uvs('tkin',.12,.18,.72,.95));continue
    for z0,z1 in((.10,.72),(.74,1.34),(1.36,1.96)):F.box('white',a,a+w/4-.02,-.565,-.55,z0,z1,'xXyzZ');F.box('steel',a+w/4-.09,a+w/4-.055,-.585,-.565,(z0+z1)/2-.05,(z0+z1)/2+.05);pic(F,a+.07,.09,z1-.14,.09,'nt1','p5_at',-.567,(1,1))
F.box('p5_blue',x-.02,x+w+.02,-.58,0,2.02,ZN,'xXyz',res=.05);pic(F,x+w/2,w,2.04,.36,'lkb','p5_lit',-.584,(3,1));xa=x+w+.06;xb=L/2;F.box('p5_pan',xa,xb,-.46,0,0,2.12,'xXy',res=.05);F.quad('p5_shut',(xa+.05,-.47,.04),(xb-xa-.10,0,0),(0,0,1.76),res=.05,uvm=1.92);F.box('p5_purp',xa-.02,xb+.02,-.56,0,1.84,2.16,'xXyzZ',res=.05);pic(F,(xa+xb)/2,xb-xa,1.86,.28,'lot','p5_lit',-.564,(4,1));[F.box('steel',xa,xb,-.50,-.46,z,z+.018,'xXyzZ') for z in np.arange(2.19,2.41,.045)];solid([F.p((x,-.55,0))[:2],F.p((xb,-.55,0))[:2],F.p((xb,0,0))[:2],F.p((x,0,0))[:2]])
F,L=between(Q2,Q3);F.quad('p5_pan',(-L/2,0,0),(L,0,0),(0,0,ZN+.02),res=RES,collide=True);framed(F,-.28,.62,1.30,.86,'ylist','p5_at',.02,.02);framed(F,-.28,.70,.55,.62,'lkb','p5_at',.02,.02)
F,L=between(Q3,Q4);F.quad('p5_pan',(-L/2,0,0),(L,0,0),(0,0,ZN+.52),res=RES,collide=True);F.box('redm',-L/2+.08,-L/2+.80,-.05,0,.05,2.34,'xXyzZ');pic(F,-L/2+.44,.68,.08,2.02,'mor','p5_lit',-.053,(2,5));framed(F,.35,.9,.7,1.25,'org','p5_at',.03,.03);framed(F,1.35,.62,.8,.9,'pos0','p5_ad',.03,.04);base(F.p((-L/2,0,0))[:2],F.p((L/2,0,0))[:2])
drop(P(-105.2,206.95),P(-150,206.95),ZN,2.92)
F,L=between(W4_,W1_);F.quad('p5_pan',(-L/2,0,2.9),(L,0,0),(0,0,ZV-2.9),res=.1)
# 서북쪽 에스컬레이터 어귀 [계산: 자리와 폭, 추정: 기계]
F,L=between((-110.35,207.2),(-108.2,206.8));F.box('p5_pan',-L/2-.1,L/2+.1,-.12,.05,2.80,ZV,'xXyzZ',res=.06);pic(F,0,1.25,3.55,1.25,'gtag','p5_ad',-.124,(3,3));F.box('redm',-L/2,L/2,-.16,.05,2.42,2.78,'xXyzZ');pic(F,0,L-.06,2.45,.30,'red','p5_lit',-.163,(4,1))
F.quad('p5_char',(-L/2,2.9,0),(L,0,0),(0,0,2.8),sub=(4,5));[F.quad('p5_pan',(q,2.9 if q<0 else 0,0),(0,-2.9 if q<0 else 2.9,0),(0,0,2.8),res=.08) for q in(-L/2,L/2)];F.quad('p5_plas',(-L/2,0,2.8),(L,0,0),(0,2.9,0),sub=(4,4))
F.quad('mbase',(-L/2,0,.004),(L,0,0),(0,.55,0),sub=(4,2));n=11
for i in range(n):y=.5+i*.22;z=.0 if i==0 else i*.155;F.quad('mbase',(-L/2,y,z),(L,0,0),(0,0,.155),sub=(4,1));F.quad('dark',(-L/2,y,z+.155),(L,0,0),(0,.22,0),sub=(4,1));F.quad('yellowm',(-L/2,y-.002,z+.140),(L,0,0),(0,0,.014),sub=(4,1))
for x in(-L/2+.02,-.05,L/2-.12):F.prism('p5_char',[(.05,0),(2.88,0),(2.88,2.62),(.62,1.0),(.15,.96),(.05,.80)],x,x+.10);F.tube('blackm',[(x+.05,.06,.82),(x+.05,.16,.98),(x+.05,.62,1.03),(x+.05,2.86,2.64)],.035,8)
solid([F.p((-L/2,.0,0))[:2],F.p((L/2,.0,0))[:2]]);p=F.p((0,1.3,2.7));L5(*p,2)
B.box('p5_col',(-107.42,207.0,0),E*.72,U*.5,ZV,.05,2.4,True)
F,L=vwall((-71.8,201.12),(-65.9,201.98),0,ZG,'p5_pan',1.5,2.,True);framed(F,-.6,1.2,.8,1.1,'mp1','p5_at',.03,.03);framed(F,1.4,.62,.9,.88,'pos1','p5_ad',.03,.04)
# ---------------- 발매기 줄 [계산: 자리, 추정: 기계의 나눔]
def machines(a,b,seq,head,z1):
    F,L=between(a,b);F.quad('p5_pan',(-L/2,.0,.75),(L,0,0),(0,0,z1-.75),res=.06);F.box('p5_col',-L/2,L/2,-.38,.02,.10,.72,'xXyY',res=.05,uvm=2.4,collide=True);[F.quad('dark',(x-.004,-.383,.1),(.008,0,0),(0,0,.62)) for x in np.arange(-L/2+1.2,L/2,1.5)];F.box('blackm',-L/2,L/2,-.30,.02,0,.10,'xXy');F.box('steel',-L/2,L/2,-.42,.02,.72,.76,'xXyYZz',res=.05)
    n=int((L-.3)/.80);x0=-n*.80/2+.40
    for i in range(n):
        x=x0+i*.80;k=seq[int(i*len(seq)/n)]
        if k is None:framed(F,x,.58,1.0,.84,f'nt{i%8}','p5_at',.02,.02);continue
        bg={'ticket_green':'jrgreen','ticket_pink':'p5_pan','ticket_black':'p5_pan'}[k];F.box(bg,x-.40,x+.40,-.02,0,.76,2.05,'y');PP.place(B,k,*F.p((x,-.02,0))[:2],PP.facing(*F.d((0,-1,0))[:2]),0.,False)
        if i%3==1:pic(F,x+.33,.12,1.3,.22,f'nt{i%8}','p5_at',-.28,(1,1))
    F.box('white',-L/2,L/2,-.46,0,2.06,2.09,'xXyz');x=-L/2+.03;zb,zt=2.09,2.09+.46;F.box('p5_pan',-L/2,L/2,-.46,0,zb,z1,'xXyzZ',res=.08)
    for k,w in head:
        w=min(w,L/2-x-.03)
        if w<.4:break
        pic(F,x+w/2,w-.02,zb+.01,.46,k,'p5_dim',-.463,(max(3,int(w/.5)),2),uvs(k,0,min(1,w/(.46*2700/(250 if k=='tix' else 330)))));x+=w
    for x in np.arange(-L/2+.7,L/2,1.4):F.box('tube',x-.55,x+.55,-.30,-.26,2.03,2.06,'xXyYz');p=F.p((x,-.28,1.99));L5(*p,2)
    return F,L
m0,m1=np.array([-80.1,201.85]),np.array([-78.43,223.54]);um=(m1-m0)/np.hypot(*(m1-m0));G3,P3,K3='ticket_green','ticket_pink','ticket_black'
F,L=vwall(m1,m0,0,ZM+.02,'brick',0,2.4);machines(m0+um*18.1,m0+um*1.75,[K3,P3,P3,K3,K3,K3,P3,P3,None,K3,G3,G3,G3,G3,G3,G3,P3,P3,K3,K3],[('fare',3.76),('fare',3.76),('tix',4.95),('fare',3.76),('fare',3.7)],ZM)
Fb,Lb=between(m0+um*1.7,m0);Fb.box('p5_pan',-.05,.35,-.05,0,1.15,1.75,'xXyzZ');pic(Fb,.15,.34,1.18,.52,'nt2','p5_at',-.054)
q0,q1=np.array([-71.9,200.3]),m0;F,L=vwall(m0,q0,0,ZL,'brick',0,2.4)      # 개찰구 북쪽의 벽돌 벽(남쪽을 본다)
framed(F,-L/2+1.05,.95,1.25,1.0,'nt0','p5_at',.03,.03);F.box('doorg',-L/2+2.35,-L/2+3.15,-.035,0,.02,2.05,'xXyZ');F.box('steel',-L/2+3.0,-L/2+3.06,-.08,-.035,.95,1.1);pic(F,-L/2+3.6,.32,1.35,.45,'nt3','p5_at',-.006)
F.box('steel',-L/2+4.15,L/2-.2,-.10,0,.05,2.45,'xXyZ',res=.05);[framed(F,-L/2+4.65+i*1.02,.86,.22,1.98,k,'p5_ad',.03,.13) for i,k in enumerate(('ylist','pmap','pos0')) if -L/2+4.65+i*1.02+.45<L/2];F.box('p5_char',-L/2,L/2,-.05,0,ZG-.02,ZG+.05,'yz')
for z,r in((ZL-.10,.03),(ZL-.18,.022)):F.tube('p5_pan',[(-L/2,-.06,z),(-L/2+4.,-.06,z)],r,8)                  # 벽 위로 지나는 배관
bx=np.array([(-81.75,219.9),(-79.0,219.4),(-78.4,223.4),(-81.1,225.0),(-82.0,224.9)])                 # 흰 창고 칸, 초록 줄무늬 모서리 [계산]
for a,b,k in((bx[0],bx[1],0),(bx[4],bx[0],1)):
    F,L=vwall(a,b,0,ZN,'p5_pan',0,2.);solid([a,b])
    if k:
        F.quad('dark',(-.9,-.004,0),(.012,0,0),(0,0,2.05));F.quad('dark',(.75,-.004,0),(.012,0,0),(0,0,2.05));F.quad('dark',(-.07,-.004,0),(.01,0,0),(0,0,2.05));F.quad('dark',(-.9,-.004,2.05),(1.66,0,0),(0,0,.01));pic(F,.25,.36,1.5,.4,'nt4','p5_at',-.006);xs=L/2
    else:xs=-L/2
    s=1 if xs>0 else -1;x0,x1=sorted((xs,xs-s*.20));F.quad('jrgreen',(x0,-.004,.1),(x1-x0,0,0),(0,0,2.1),sub=(1,6))
    for z in np.arange(.14,2.1,.24):V=[F.p((x0,-.006,z)),F.p((x1,-.006,z+.10*s)),F.p((x1,-.006,z+.10*s+.09)),F.p((x0,-.006,z+.09))];B.addfix('white',V,np.tile(F.d((0,-1,0)),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
F,L=vwall((-84.3,226.0),(-80.9,224.9),0,ZN,'p5_pan',1.1,2.,True);pic(F,-.4,2.6,1.86,.5,'red','p5_lit',-.02,(5,2));put('locker_6',F.p((-.45,-.02,0))[:2]+F.d((0,-1,0))[:2]*.62,F.d((0,-1,0))[:2]);pl('pl_change',F.p((1.05,-.30,0))[:2],F.d((0,-1,0))[:2])
# ---------------- 기둥
cpil(CA,.75,ZM);cpil(CY,.60,ZN+.30);F=Fr(B,CY-E*.60,W_);framed(F,0,.62,.82,1.05,'gift','p5_ad',.04,.05);F.box('steel',-.36,.36,-.055,0,1.92,2.03,'xXyzZ')
pl('jw_exit_panel',CY-U*.61,S_,1.45,False)
def scr(F,x,w,z,h,k):F.box('blackm',x-w/2-.05,x+w/2+.05,-.03,0,z-.06,z+h+.05,'xXyzZ');pic(F,x,w,z,h,k,'p5_ad',-.034,(4,6))
for i,(c,ax) in enumerate(((c,U) for c in GP)):                                                 # 유리로 싼 기둥: 안쪽 심, 화면, 지도, 바깥 유리
    c=P(*c);zt=4.86;h=.95;B.box('p5_col',(*c,0),E*.56,U*.56,ZV,.07,2.);B.box('steel',(*c,0),E*h,U*h,.11,.06,1.,True)
    for s,f in enumerate((N_,S_,E_,W_)):
        F=Fr(B,c+f*.70,f);F.box('p5_pan',-.66,.66,-.0,.14,2.30,zt-.05,'xXyzZ',res=.05);pic(F,0,1.14,2.60,1.47,'plogo','p5_at',-.004,(4,5)) if (s+i)%2==0 or s<2 else None
        if (s<2)==(i%2==0) or i==3:F.box('p5_char',-.50,.50,-.06,.14,.11,2.28,'xXyZ',res=.05);scr(Fr(B,c+f*.76,f),0,.80,.72,1.40,f'sc{(i+s)%2}')
        else:F.box('p5_pan',-.62,.62,-.02,.14,.11,2.28,'xXyZ',res=.05);pic(F,0,1.1,.72,1.10,('mp0','mp1')[(i+s//2)%2],'p5_at',-.024,(4,4))
        G_=Fr(B,c+f*h,f);G_.quad('kglasst',(-h+.03,0,.12),(2*h-.06,0,0),(0,0,2.28));G_.quad('kglasst',(-h+.03,0,2.44),(2*h-.06,0,0),(0,0,zt-2.44));G_.box('steel',-h,h,-.012,.02,2.40,2.44,'yYzZ');G_.box('steel',-h,h,-.012,.02,zt,zt+.04,'yYzZ');[G_.box('blackm',x-.05,x+.05,-.03,.02,z,z+.09,'xXyzZ') for x in(-h+.12,h-.12) for z in(.16,2.36)]
        if s in(0,1):p=F.p((0,-.12,2.36));L5(*p,2)
    for sx in(-1,1):
        for sy in(-1,1):B.box('steel',(*(c+E*sx*(h-.02)+U*sy*(h-.02)),0),E*.016,U*.016,zt+.03)
    solid([c+E*a*h+U*b*h for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
    solid([c+E*a*h+U*b*h for a,b in((-1,-1),(1,1))])
for i,(e,n) in enumerate(BP):                                                                    # 검은 화면 기둥: 모서리를 접은 네모
    c=P(e,n);h=.90;q=.20;pg_=[(-h+q,-h),(h-q,-h),(h,-h+q),(h,h-q),(h-q,h),(-h+q,h),(-h,h-q),(-h,-h+q)];pts=[c+E*a+U*b for a,b in pg_]
    for j in range(8):
        a,b=pts[(j+1)%8],pts[j];F,L=between(pts[j],pts[(j+1)%8]);F.quad('p5_char',(-L/2,0,.0),(L,0,0),(0,0,ZN),res=.05)
        if L>1:scr(F,-.06,.78,.60,1.38,f'sc{(i+j//2)%2}');F.box('steel',.50,.60,-.012,0,.86,.98,'xXyzZ');F.box('white',.52,.58,-.014,-.012,.89,.95,'y');F.box('blackm',-L/2,L/2,-.02,0,ZN-.12,ZN-.06,'yzZ')
    solid(pts);solid([pts[0],pts[4]]);solid([pts[2],pts[6]])
cpil(CC,.60,ZL);B.box('p5_char',(*CC,0),E*.85,U*.85,2.08,.05,1.,True)
for i,f in enumerate((W_,S_,E_,N_)):F=Fr(B,CC+f*.852,f);framed(F,0,1.18,.62,1.30,('pmap','ylist','pmap','mp1')[i] if i!=1 else 'ylist','p5_ad' if i%2 else 'p5_at',.03,.02)
F=Fr(B,CC-E*.61,W_);F.box('p5_char',-.30,.30,-.10,0,2.18,2.66,'xXyzZ');F.quad('p5_ad',(-.25,-.104,2.22),(.5,0,0),(0,0,.40),uv=uvs('hy',.985,.995,.1,.2))
F.quad('dark',(-.012,-.107,2.42),(.024,0,0),(0,0,.15));F.quad('dark',(0,-.107,2.41),(.12,0,0),(0,0,.022))
cpil(CJ,.62,ZG)
for f in(E_,W_,U,-U):F=Fr(B,CJ+f*.625,f);F.box('jrgreen',-.40,.40,-.025,0,.98,2.28,'xXyzZ');pic(F,0,.76,.99,1.28,'jrw','p5_ad',-.028,(3,4))
# ---------------- 개찰구: 표지, 천장에서 내려온 유리, 남쪽 벽의 보관함과 현금 기계
F=FR(JE-.02,178.6,W_);F.box('jrgreen',-2.6,2.6,-.10,0,ZG-.12,ZG+.42,'xXyzZ');pic(F,0,5.1,ZG-.08,.48,'jr','p5_lit',-.103,(12,2),uvs('jr'))
F=FR(-111.6,168.2,E_);z=ZL-.62;F.box('steel',-2.1,2.1,-.05,.05,z-.03,z+.46,'xXyYzZ');pic(F,0,4.12,z,.41,'hy','p5_lit',-.053,(10,2));G_=FR(-111.65,168.2,W_);pic(G_,0,4.12,z,.41,'jr','p5_lit',-.003,(10,2));[F.box('p5_char',x-.015,x+.015,-.015,.015,z+.46,ZL,'xXyY') for x in(-1.8,1.8)]
F=FR(-107.75,171.5,W_)
for x0,x1 in((-6.2,-.12),(.0,6.1)):
    for y in(-.045,.045):None
    F.box('p5_char',x0,x1,-.05,.05,ZG-.05,ZG,'xXyYz');F.box('p5_char',x0,x1,-.05,.05,ZG-.36,ZG-.30,'xXyYzZ');[F.box('p5_char',x-.03,x+.03,-.05,.05,ZG-.33,ZG,'xXyY') for x in(x0+.03,x1-.03)];F.quad('kglasst',(x0,0,ZG-.30),(x1-x0,0,0),(0,0,.26))
sa,sb=np.array([-66.0,176.35]),np.array([-81.1,179.4]);sm=np.array([-66.5,176.5]);sb0=np.array([-72.1,177.6]);F,L=vwall(sm,sb,0,ZL,'p5_pan',1.5,2.,True);fN=F.d((0,-1,0))[:2]
xg=lambda x:F.p((x,0,0))[:2]
put('locker_8',xg(L/2-6.0)+fN*.66,fN);pl('locker_4',xg(L/2-8.2)+fN*.36,fN);pic(F,L/2-6.75,4.2,2.07,.36,'lkr','p5_at',-.012,(8,1))
for x,k in((L/2-1.65,'atm_blue'),(L/2-2.62,'atm_blue'),(L/2-3.6,'atm_red')):pl(k,xg(x)+fN*.50,fN)
pic(F,L/2-2.6,3.0,2.13,.32,'bank','p5_lit',-.02);pl('jw_charge_pole',xg(L/2-.75)+fN*.3,fN);pl('pl_photo_booth',xg(-L/2+.95)+fN*.62,fN);pl('pl_brochure_floor',xg(-L/2+2.5)+fN*.32,fN)
if L/2-10.5>-L/2:pl('jw_fare_adjust',xg(L/2-9.9)+fN*.4,fN)
# 남쪽 발매기 통로
s0,s1=np.array([-81.1,179.4]),np.array([-84.45,166.]);us=(s1-s0)/np.hypot(*(s1-s0));s1=s0+us*(179.4-YS)/abs(us[1])
F,L=vwall(s0,s1,0,ZL,'brick',0,2.4)
Fd,Ld=between(s0+us*1.66,s0+us*3.05);Fd.box('p5_pan',-Ld/2,Ld/2,-.05,0,0,ZL,'xXyZ',res=.05);Fd.quad('dark',(-.52,-.053,.02),(.01,0,0),(0,0,2.05));Fd.quad('dark',(.50,-.053,.02),(.01,0,0),(0,0,2.05));Fd.quad('dark',(-.52,-.053,2.07),(1.03,0,0),(0,0,.01));Fd.box('steel',.36,.42,-.09,-.05,.95,1.1)
machines(s0+us*3.1,s1,[G3,G3,G3,P3,P3,K3,K3,P3,None],[('tix',4.95),('fare',3.76),('fare',3.0)],ZL)
Fd,Ld=between(s0+us*0.05,s0+us*1.6);Fd.box('p5_blue',-Ld/2-.26,-Ld/2+.32,-.34,-.30,0,1.95,'xXyYZ');pic(Fd,-Ld/2+.03,.50,.4,1.35,'nt6','p5_at',-.343);PP.place(B,'cctv',*(s0-E*.5+us*.4),0,ZL,False)
# 자리마다의 소품
tv=P(-118.0,182.6);F=Fr(B,tv,S_);F.box('p5_char',-.70,.70,-.05,.09,3.02,3.86,'xXyYzZ');pic(F,0,1.30,3.07,.74,'tv','p5_ad',-.053,(5,3))      # 매단 운행 안내 화면
for s in(-.45,.45):F.box('p5_char',s-.035,s+.035,.0,.06,3.86,ZV,'xXyY')
hangers=[('jw_ad_band',(-131.,199.5),S_,ZN),('pl_clock_hang',(-122.6,161.6),N_,ZV-1.6)]
for nm,p,f,z in hangers:
    if nm=='jw_ad_band':continue
    PP.place(B,nm,*P(*p),PP.facing(*f),z,False)
    for s in(-.5,.5):q=P(*p)+np.array([-f[1],f[0]])*s;B.box('p5_char',(*q,z-.01),E*.014,U*.014,ZV-z+.01) if z<ZV-.1 else None
for k,(e,n,f,z) in enumerate(((-135.85,183.0,S_,3.52),(-135.85,183.0,S_,3.10))):                    # 서쪽 기둥 곁의 두 매단 표지
    F=FR(e,n,f);F.box('steel',-.86,.86,-.05,.05,z-.02,z+.34,'xXyYzZ');pic(F,0,1.68,z,.32*1.0,f'hs{k}','p5_lit',-.053,(4,1),uvs(f'hs{k}',0,1,.05,.95));G_=FR(e,n+.052,N_);pic(G_,0,1.68,z,.32,f'hs{1-k}','p5_lit',-.002,(4,1))
    if k==0:[F.box('steel',x-.015,x+.015,-.015,.015,3.86,ZV,'xXyY') for x in(-.6,.6)]
tk=en(-90.0,204.85);F=FR(tk[0],tk[1],S_);z=2.42;F.box('p5_char',-.70,.70,-.06,.06,z-.02,z+.56,'xXyYzZ');pic(F,0,1.34,z,.54,'tks','p5_lit',-.063,(3,2),uvs('tks',0,1,.0,1.));G_=FR(tk[0],tk[1]+.07,N_);pic(G_,0,1.34,z,.54,'tks','p5_lit',0,(3,2));[F.box('steel',x-.015,x+.015,-.015,.015,z+.54,ZV,'xXyY') for x in(-.5,.5)]
for e,k in((-131.6,0),(-124.0,1)):                                                             # 북쪽 계단 입구의 보라 표지
    F=FR(e,206.75,S_);F.box('p5_purp',-.86,.86,-.05,.05,1.98,2.34,'xXyYzZ');pic(F,0,1.68,2.0,.32,'met','p5_lit',-.053,(4,1));G_=FR(e,206.81,N_);pic(G_,0,1.68,2.0,.32,'met','p5_lit',0,(4,1));[F.box('steel',x-.012,x+.012,-.012,.012,2.34,ZN,'xXyY') for x in(-.6,.6)]
for nm,p,f in(('jw_rail_short',(-104.4,184.0),S_),('pl_bins_three',(-120.9,163.9),N_),('jw_news_vend',(-120.7,206.35),S_),('pl_brochure_floor',(-126.0,206.3),S_),('jw_stamp_desk',(-109.2,183.3),S_),('jw_whiteboard',(-110.8,182.9),S_),('pl_sanitizer',(-120.7,162.2),N_)):
    p=P(*p);pl(nm,p,f)
for k,(e,n) in enumerate(((-119.0,184.2),(-116.6,176.),(-128.,197.2),(-107.4,165.),(-134.,163.))):p=P(e,n)
WALKP=prep(FLR)
EXTRA=[]
# ---------------- 틈 막기: 사방으로 광선을 쏘아(tools/check/find_leaks.py) 하늘이 보이던 자리
def back(a,b,z0,z1,m='p5_pan',y=0.):F,L=between(np.array(a,float),np.array(b,float));F.quad(m,(-L/2,y,z0),(L,0,0),(0,0,z1-z0),res=.12)
back((-71.92,200.24),(-71.8,201.16),0,3.2)                                                     # 발매기 뒤 벽과 개찰구 안쪽 벽 사이
back((-71.85,201.12),(-65.9,202.0),2.3,3.2,y=.03);back((-80.1,201.86),(-71.9,200.3),2.4,3.3,y=.03)     # 벽 위와 천장 사이
back((-90.62,167.98),(-90.33,169.46),0,2.95,'p5_purp');back((-90.3,168.03),(-96.2,168.03),2.9,ZV)      # 매점의 남쪽 끝
back((-98.7,166.9),(-91.1,165.4),0,2.9,'odstone',.03)
flat('p5_char',Polygon([(-87.65,182.5),(-91.1,165.5),(-94.5,166.2),(-91.3,181.0),(-90.8,183.1)]),.0015,True,uvm=2.,res=.2);flat('plaster',Polygon([(-91.8,176),(-93.6,167.6),(-103.2,167.1),(-100.2,181.9),(-96.1,181.6),(-97.0,177)]),2.77,False,uvm=2.,res=.2)
flat('p5_char',HALL.buffer(.3).difference(unary_union([NB.buffer(-.4),SB.buffer(-.4),Polygon([(-104.4,240),(-104.4,231),(-98.75,228.4),(-84.2,225.6),(-82.5,229),(-82.5,240)]),Polygon([(-112,206),(-105,204.5),(-105,240),(-125,240)])])),-.03,True,uvm=2.,res=.4)      # 바닥 실금 사이로 하늘이 비치지 않게
# 승강기 덩어리 서쪽 통로의 천장 [추정: 높이 2.95m. 옛 모형은 5m 위에 있었고 옛 면을 고를 때 빠졌다]
WC_=Polygon([(bl(YS)-.02,YS),(bl(184.3)-.02,184.3),(-113.05,183.62),(-112.6,183.45),(-115.55,168.8),(-115.4,YS)]);WC2=Polygon([(-115.6,YS),(-112.2,YS),(-109.7,183.0),(-113.3,183.7)])
for g_,z_ in((WC_.union(WC2),2.95),(WC_.union(WC2).buffer(.05),2.99)):flat('p5_plas',g_,z_,False,uvm=2.,res=.06 if z_<2.96 else .4)
drop((bl(YS)-.05,YS-.004),(-112.,YS-.004),2.9,3.3)                                             # 남쪽의 높은 천장(3.2m)과 만나는 턱
drop((-112.02,YS-.004),(-106.,YS-.004),2.74,3.3);drop((-112.534,170.6),(-112.003,165.99),2.745,3.24);back((-65.95,202.40),(-65.3,202.49),0,2.95,'white')           # 그 동쪽의 2.75m 천장 위 빈틈과 서쪽 옆면
for y_ in(170.,173.4,176.8,180.2,183.):                                                        # 매립등 다섯
    x_=(bl(y_)+(-115.8+(y_-168.9)*.178))/2;B.lathe('white',x_,y_,[(.115,2.95),(.115,2.935),(.085,2.935)],24);B.lathe('tube',x_,y_,[(.001,2.937),(.085,2.937)],24);L5(x_,y_,2.88,0)
flat('p5_plas',Polygon([(bl(227.6)-.02,227.6),(bl(231.03)-.02,231.03),(-103.9,231.03),(-103.9,227.6)]),2.98,False,uvm=2.,res=.08)      # 서북쪽 구석: 옛 천장이 빠져 있던 자리
drop((bl(231.)+.015,231.),(bl(221.3)+.015,221.3),2.40,3.02)                                     # 2.9m 천장(W3)에서 2.4m 천장으로 내려오는 턱
nt={m:sum(len(f) for f in B.f[m]) for m in B.f};M=B.done()
print('삼각형',sum(nt.values()),'재질',len(M),'라이트맵 높이',B.sys[0],'등',len(LAMPS));print(sorted(nt.items(),key=lambda t:-t[1])[:14])
sq=lambda c,h:[c+E*a*h+U*b*h for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
SE_=[(-87.6,182.6),(-91.1,165.4),(-98.7,166.9),(-96.9,175.9),(-95.8,181.8),(-95.5,181.7),(-96.4,176.6),(-92.8,175.9),(-91.9,181.0),(-91.2,180.9),(-90.8,183.2)]
solid([(-87.62,182.55),(-91.1,165.4),(-91.1,165.4)],0,2.6)                                    # 남동쪽 가게 덩어리의 동쪽 면 전체를 막는다
IN_=[SE_,[(-96.5,176.4),(-92.8,175.7),(-92.3,178.4),(-96,179.1)],[(-115.8,168.9),(-112.9,168.3),(-110,182.8),(-113.2,183.5)],[(-108.2,167.8),(-103.5,166.8),(-100.2,182.1),(-104.9,183.1)],
[(-84.1,225.6),(-83.8,229),(-80.6,228.4),(-79.2,236),(-56,236),(-56,203.6),(-60,203.4),(-60,226),(-78.4,223.5),(-81.1,225)],[(-60,188.5),(-56,188.5),(-56,168),(-60,168)],[(-66.5,176.4),(-60,176.4),(-60,177.5),(-63.9,177.2)],
[(-106.7,228.3),(-102.9,227.5),(-102.5,229.1),(-101.6,229),(-100.7,236),(-105.1,236)],[(-110.3,207.2),(-106.4,206.4),(-106,209.1),(-107,209.4),(-106.9,214.8),(-107.3,216.5),(-107.2,221.2),(-108.4,221.4),(-108.9,216.7),(-108.0,209.6),(-110,209.9)],
[(-95.6,229.7),(-94,229.7),(-94,231.4),(-95.6,231.4)],[(-88,228.2),(-86.8,228.2),(-86.8,229.8),(-88,229.8)]]      # 막힌 속(걷기 검사의 칸에서 뺄 자리)
st_=[ST(1.9)+SXS,ST(1.9)-SXS];IN_+=[[K1,KN1,lowp-SXS*1.02,ST(1.95)-SXS*1.02],[K2,KN2,lowp+SXS*1.02,ST(1.95)+SXS*1.02]]
SOL=[*IN_,*[sq(P(*c),.95) for c in GP],*[sq(P(*c),.90) for c in BP],sq(CA,.75),sq(CC,.85),sq(CJ,.62),sq(CY,.60),[W1_,W2_,W3_,W4_],[K1,K2,ST(1.95)+SXS,ST(1.95)-SXS],[*bx],list(NB.exterior.coords)[:-1],list(SB.exterior.coords)[:-1]]
RAIS=[dict(z=0.,top=3.2,slope=True,poly=[lowp+SXS,lowp-SXS,hig-SXS,hig+SXS]),dict(z=HL,slope=False,poly=[hig+SXS,hig-SXS,e_-SXS,e_+SXS])]
os.makedirs(os.environ.get('WORK','/tmp/w5b'),exist_ok=True);pickle.dump(dict(mesh=M,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=[],solids=SOL,raised=RAIS),open(os.environ.get('WORK','/tmp/w5b')+'/scene.pkl','wb'))
