"""차 여섯. 크기는 흔한 차종의 공개 제원에 가까운 어림값, 모양은 특정 차종이 아니고 상표도 없다. 앞이 -x, 옆면이 -y."""
from carkit import *
import shapely.affinity
def wipers(b,g,m='x_blk',n=2):
    a,_,c,_=g.bounds
    for t in((-.02,.62) if n==2 else(.1,)):
        b.tline([(a+.03,t),(a+.05+(c-a)*.10,t-.62)],.018,m,.012);b.tline([(a+.02,t+.02),(a+.05+(c-a)*.06,t-.28)],.022,m,.016)
def onebox(p,paint,L,W,H,wx,R,nose,win,seats_x,pl,wheel,belt=1.02,grille='b_blk',tum=.16,roofr=.10,yel=0,tint=GLS,rear=1,lampz=(.70,.86),chr_=1,slide=1,rack=0,sz=.95):
    """앞이 짧은 승합·경상용. nose: 앞 윤곽 점들(아래에서 위로)"""
    x0=-L/2;x1=L/2;b=Body(p,[(x0+a,z) for a,z in nose]+[(x1-.16,H),(x1-.03,1.0),(x1,.62),(x1-.02,.25)],W/2,paint,rc=roofr,belt=belt,tum=tum,wheels=wx,R=R)
    ws,we=nose[-3],nose[-2];A,C=(x0+ws[0]+(we[0]-ws[0])*.07,ws[1]+(we[1]-ws[1])*.07),(x0+we[0]-(we[0]-ws[0])*.05,we[1]-(we[1]-ws[1])*.05)
    g=b.band(tint,A,C,.95,.07);b.tp(SEAT,ftseats(b,g.bounds[0],g.bounds[2]).intersection(g.buffer(-.02)));b.tline(np.array(g.exterior.simplify(.004).coords),.03,'x_blk',.002);wipers(b,g)
    if rear:q=b.band(tint,(x1-.135,H-.16),(x1-.045,1.10),.88,.07);b.tline(np.array(q.exterior.simplify(.004).coords),.025,'x_blk',.002);b.tline([(q.bounds[2]-.05,-.1),(q.bounds[2]-.09,.55)],.018,'x_blk',.010)
    for w in win:
        w=rnd([(x0+x,z) for x,z in w],.05);b.sd(tint,w);b.sd(SEAT,seats([x0+x for x in seats_x],sz,.62).intersection(w.buffer(-.02)));b.outline(w,.022)
    # 앞: 등, 그릴, 범퍼
    z0,z1=lampz;fx=lambda z:x0+np.interp(z,[q[1] for q in nose],[q[0] for q in nose]);k=b.W0-b.r
    lam=lambda s:b.tp(LAMP,rnd([(b.sof(fx(z0),z0),s*.62*k),(b.sof(fx(z0),z0),s*1.2*k),(b.sof(fx(z1),z1),s*1.2*k),(b.sof(fx(z1),z1),s*.56*k)],.03) if 0 else shapely.affinity.scale(rnd([(b.sof(fx(z0),z0),s*.62*k),(b.sof(fx(z0),z0),s*1.2*k),(b.sof(fx(z1),z1),s*1.2*k),(b.sof(fx(z1),z1),s*.54*k)],.03),1,1/k,origin=(0,0)))
    lam(-1);lam(1);[b.tline(np.array(g_.exterior.simplify(.004).coords),.012,'x_blk',.003) for m_,g_,_ in b.tops if m_==LAMP and not g_.is_empty];[b.rib(np.array(Point((b.sof(fx(z0),z0)+b.sof(fx(z1),z1))/2,0).buffer(.045,5).exterior.coords)*[1,1/k]+[0,t],.012,'chrome',.004,b.top,False) for t in(-.80,.80)];b.sd(LAMP,rnd([(x0-.1,z0+.02),(x0+.16,z0+.05),(x0+.24,z1-.01),(x0-.1,z1)],.03));b.line([(x0+.0,z0+.02),(x0+.16,z0+.05),(x0+.24,z1-.01),(x0+.03,z1)],.012,'x_blk',.003);b.sd('b_org',rnd([(x0+.17,z0+.06),(x0+.21,z0+.06),(x0+.235,z1-.03),(x0+.195,z1-.03)],.01))
    gr=b.band(grille,(fx(z0+.02),z0+.02),(fx(z1-.02),z1-.02),.50,.02)
    if chr_:[b.tline([(b.sof(fx(z),z),-.49),(b.sof(fx(z),z),0),(b.sof(fx(z),z),.49)],.014,'chrome',.008) for z in(z0+.05,z1-.045)]
    b.band('b_blk',(fx(.36),.36),(fx(.47),.47),.60,.03);b.tline([(b.sof(fx(.56),.56),-1),(b.sof(fx(.56),.56),1)]);[b.tp(LAMP,shapely.affinity.scale(Point(0,0).buffer(.045),1,1/k).__class__(shapely.affinity.translate(shapely.affinity.scale(Point(0,0).buffer(.045),1,1/k),b.sof(fx(.41),.41),s*.80).exterior.coords)) for s in(-1,1)]
    # 뒤: 등, 문틈
    rz=(.86,1.30) if H>1.7 else(.80,1.02);rs=lambda z:b.sof(x1-.02,z)
    for s in(-1,1):b.tp('b_red',shapely.box(min(rs(rz[0]),rs(rz[1])),min(s*.86,s*1.01),max(rs(rz[0]),rs(rz[1])),max(s*.86,s*1.01)));b.tp('x_wht:g',shapely.box(min(rs(rz[0]),rs(rz[0]+.09)),min(s*.86,s*1.01),max(rs(rz[0]),rs(rz[0]+.09)),max(s*.86,s*1.01)))
    b.sd('b_red',rnd([(x1-.11,rz[0]+.09),(x1+.1,rz[0]+.09),(x1+.1,rz[1]),(x1-.09,rz[1])],.02));b.tline([(rs(.58),-1),(rs(.58),1)]);b.tline([(b.sof(x1-.16,H),-.97),(rs(.58),-.97)] if 0 else [(rs(.60),-.84),(b.sof(x1-.12,H-.08),-.84)]);b.tline([(rs(.60),.84),(b.sof(x1-.12,H-.08),.84)])
    b.line([(wx[0]+R+.08,.285),(wx[1]-R-.08,.285)],.07,'b_blk',.003);b.done(wheel);yb=0
    P_=lambda z,e:b.top([(b.sof(fx(z) if e<0 else x1,z),0)])[0][0][0]
    plate(p,P_(.50,-1)-.008,.50,pl,-1,yel=yel);plate(p,P_(.78 if H>1.7 else .72,1)+.010,.78 if H>1.7 else .72,pl,1,yel=yel);p.box('chrome',P_(.90,1)-.02,P_(.90,1)+.016,-.28,.28,.885,.915,.006)
    p.rod('sus',(x1-.35,-W*.28,.235),(x1+.005,-W*.28,.235),.026,10);p.solid(x0,x1,-W/2,W/2,0,H);return b,x0,x1
def vline(b,x,z0,z1):b.line([(x,z0),(x,z1)])
@prop('차','floor','흰 승합차(원박스). 4.7x1.70x1.98, 뒤 창이 막힌 짐차꼴','사진')
def st_car_van_white(p):
    b,x0,x1=onebox(p,'prop_paint_white',4.70,1.70,1.98,(-1.62,.95),.325,[(.06,.26),(0,.42),(.0,.72),(.10,1.02),(.72,1.90),(1.05,1.98)],[[(.52,1.05),(1.50,1.05),(1.50,1.80),(.86,1.80)],[(1.62,1.05),(2.62,1.05),(2.62,1.80),(1.62,1.80)]],(1.05,2.05),1,lambda p,R:wh_steel(p,R))
    for q in([(1.56,1.90),(1.56,.62),(1.40,.30)],[(.42,.75),(.45,1.0),(.78,1.86),(1.56,1.90)],[(2.72,1.90),(2.72,.33)],[(1.60,1.90),(2.72,1.90)],[(2.74,.99),(4.45,.99)]):b.line([(x0+x,z) for x,z in q])
    handle(b,x0+1.42,.93,'b_blk');handle(b,x0+1.72,.93,'b_blk');mirror(b,x0+.62,1.10,'b_blk',h=.19);b.line([(x0+1.55,.52),(x0+2.0,.52),(x0+2.70,.52)],.05,'b_blk',.006)
@prop('차','floor','검은 큰 고급 승합차. 4.9x1.85x1.93, 짙은 유리와 은빛 그릴','사진')
def st_car_van_black(p):
    b,x0,x1=onebox(p,'prop_paint_black',4.90,1.84,1.93,(-1.50,1.48),.345,[(.08,.24),(0,.40),(.02,.80),(.22,1.02),(.62,1.14),(1.42,1.86),(1.75,1.93)],[[(1.02,1.10),(1.42,1.10),(1.42,1.66),(1.30,1.55)],[(1.52,1.10),(2.28,1.10),(2.28,1.74),(1.52,1.74)],[(2.40,1.10),(3.42,1.10),(3.42,1.74),(2.40,1.74)],[(3.54,1.10),(4.60,1.12),(4.50,1.72),(3.54,1.74)]],(1.85,2.85,3.75),3,lambda p,R:wh_alloy(p,R,5,1),grille='q_dk',lampz=(.68,.90),sz=1.0)
    for q in([(2.34,1.82),(2.34,.72),(2.16,.30)],[(1.38,.92),(1.40,1.08),(1.48,1.80),(2.34,1.82)],[(3.48,1.82),(3.48,.80),(3.40,.33)],[(2.34,1.82),(3.48,1.82)],[(2.38,1.02),(4.66,1.02)]):b.line([(x0+x,z) for x,z in q],m='q_gry' if 0 else 'x_blk')
    b.line([(x0+1.0,1.068),(x0+4.62,1.082)],.018,'chrome',.006);b.line([(x0+1.5,.36),(x0+3.3,.36)],.025,'chrome',.006);handle(b,x0+2.18,.96);handle(b,x0+2.52,.96);mirror(b,x0+1.30,1.10,'prop_paint_black')
@prop('차','floor','은색 가족용 승합차. 4.7x1.70x1.83, 지붕 살','사진')
def st_car_minivan(p):
    b,x0,x1=onebox(p,'prop_gate',4.68,1.70,1.83,(-1.42,1.43),.315,[(.08,.23),(0,.38),(.03,.72),(.26,.94),(.72,1.06),(1.62,1.76),(1.95,1.83)],[[(1.10,1.03),(1.50,1.03),(1.50,1.52),(1.40,1.44)],[(1.60,1.03),(2.34,1.03),(2.34,1.64),(1.74,1.62)],[(2.46,1.03),(3.38,1.03),(3.38,1.64),(2.46,1.64)],[(3.50,1.03),(4.40,1.06),(4.26,1.60),(3.50,1.64)]],(1.95,2.85,3.62),4,lambda p,R:wh_alloy(p,R,7,0),lampz=(.66,.84),belt=.98,sz=.92)
    for q in([(2.40,1.72),(2.40,.68),(2.22,.30)],[(1.50,.86),(1.52,1.0),(1.66,1.68),(2.40,1.72)],[(3.44,1.72),(3.44,.75),(3.34,.32)],[(2.40,1.72),(3.44,1.72)],[(2.44,.95),(4.45,.95)]):b.line([(x0+x,z) for x,z in q])
    handle(b,x0+2.22,.89,'q_gry');handle(b,x0+2.60,.89,'q_gry');mirror(b,x0+1.42,1.02,'q_gry')
    for s in(-1,1):p.pipe('sus',[(x0+1.95,s*.60,1.81),(x0+2.10,s*.60,1.87),(x0+4.10,s*.60,1.86),(x0+4.25,s*.60,1.80)],.014,.08,7)
@prop('차','floor','흰 작은 해치백. 3.9x1.69x1.50','사진')
def st_car_hatch(p):
    L,W,H=3.92,1.69,1.50;x0,x1=-L/2,L/2;b,x0,x1=onebox(p,'prop_paint_white',L,W,H,(-1.22,1.30),.300,[(.10,.20),(0,.34),(.03,.60),(.16,.78),(.88,.96),(1.62,1.42),(2.00,1.50)],[[(1.34,.95),(2.02,.95),(2.02,1.37),(1.72,1.33)],[(2.12,.95),(2.92,.97),(2.84,1.36),(2.12,1.37)],[(3.02,1.00),(3.38,1.06),(3.14,1.31),(2.96,1.34)]],(1.85,2.72),5,lambda p,R:wh_alloy(p,R,6,0),belt=.92,tum=.30,lampz=(.58,.76),roofr=.09,sz=.80)
    for q in([(2.07,1.42),(2.07,.62),(1.94,.27)],[(1.18,.70),(1.20,.90),(1.62,1.36),(2.07,1.42)],[(2.97,1.40),(3.00,.98),(2.80,.62),(2.72,.55)],[(2.07,1.42),(2.97,1.40)],[(.70,.60),(1.9,.70),(3.4,.74)]):b.line([(x0+x,z) for x,z in q])
    handle(b,x0+1.90,.84,'prop_paint_white');handle(b,x0+2.78,.86,'prop_paint_white');mirror(b,x0+1.36,.93,'prop_paint_white',h=.12);p.rod('g_blk',(x1-1.1,0,1.47),(x1-.92,0,1.62),.004,5)
@prop('차','floor','흰 경상용 밴(경차 크기). 3.4x1.47x1.90, 노란 번호판, 지붕 짐대','사진')
def st_car_kei(p):
    b,x0,x1=onebox(p,'q_wht',3.39,1.47,1.89,(-1.12,.92),.265,[(.05,.24),(0,.36),(.0,.68),(.06,.96),(.55,1.80),(.80,1.89)],[[(.40,.98),(1.20,.98),(1.20,1.68),(.72,1.68)],[(1.30,.98),(2.18,.98),(2.18,1.68),(1.30,1.68)],[(2.30,.98),(3.12,1.0),(3.06,1.66),(2.30,1.68)]],(.80,1.72),6,lambda p,R:wh_steel(p,R,'q_dk'),belt=.96,tum=.13,lampz=(.64,.82),chr_=0,yel=1,sz=.90)
    for q in([(1.25,1.78),(1.25,.60),(1.12,.30)],[(.36,.70),(.38,.95),(.66,1.74),(1.25,1.78)],[(2.24,1.78),(2.24,.62),(2.12,.32)],[(1.25,1.78),(2.24,1.78)],[(2.26,.90),(3.2,.90)]):b.line([(x0+x,z) for x,z in q])
    handle(b,x0+1.12,.86,'b_blk');handle(b,x0+1.40,.86,'b_blk');mirror(b,x0+.50,1.02,'b_blk')
    for x in(.95,1.75,2.55):p.rod('alu',(x0+x,-.60,1.96),(x0+x,.60,1.96),.014,7);[p.box('b_blk',x0+x-.02,x0+x+.02,s*.59-.015,s*.59+.015,1.84,1.96,.003) for s in(-1,1)]
    for s in(-1,1):p.rod('alu',(x0+.85,s*.56,1.98),(x0+2.70,s*.56,1.98),.014,7)
@prop('차','floor','냉장 탑차(2톤). 4.9x1.88x2.75, 앞 위의 냉각기, 뒷문 걸쇠','사진')
def st_car_truck(p):
    L=4.95;x0=-L/2;W=1.70;nose=[(.06,.40),(0,.52),(0,.82),(.05,1.10),(.38,1.88),(.62,1.96)];Rw=.33
    b=Body(p,[(x0+a,z) for a,z in nose]+[(x0+1.42,1.96),(x0+1.50,1.5),(x0+1.50,.42)],W/2,'q_wht',rc=.07,belt=1.05,tum=.10,ends=.06,wheels=(x0+.78,),R=Rw,xc=.4)
    g=b.band(GLS,(x0+.07,1.16),(x0+.36,1.83),.95,.06);b.tp(SEAT,ftseats(b,g.bounds[0],g.bounds[2]).intersection(g.buffer(-.02)));b.tline(np.array(g.exterior.simplify(.004).coords),.03,'x_blk',.002);wipers(b,g)
    w=rnd([(x0+.34,1.10),(x0+1.22,1.10),(x0+1.22,1.78),(x0+.60,1.78)],.05);b.sd(GLS,w);b.sd(SEAT,seats([x0+.85],1.0).intersection(w.buffer(-.02)));b.outline(w,.022);k=b.W0-b.r;S=lambda z:b.sof(x0+np.interp(z,[q[1] for q in nose],[q[0] for q in nose]),z)
    for s in(-1,1):b.tp(LAMP,bx(S(.60),min(s*.62,s*.98),S(.74),max(s*.62,s*.98)));b.tp('b_org',bx(S(.77),min(s*.66,s*.98),S(.82),max(s*.66,s*.98)))
    b.band('b_blk',(x0,.88),(x0+.03,1.02),.80,.02);b.band('b_blk',(x0+.02,.45),(x0,.55),.9,.02);b.tline([(S(1.06),-1),(S(1.06),1)]);[b.line([(x0+x,z) for x,z in q]) for q in([(1.32,1.86),(1.32,.62),(1.18,.50)],[(.27,.78),(.28,1.06),(.56,1.86),(1.32,1.86)])]
    b.done(lambda p,R:wh_steel(p,R,'q_gry'));handle(b,x0+1.18,.98,'b_blk');X,_=b.on(x0+.40,1.3)
    for s in(-1,1):p.pipe('b_blk',[(x0+.30,s*(X[1]-.02),1.70),(x0+.12,s*(X[1]+.16),1.72),(x0+.12,s*(X[1]+.16),1.25),(x0+.28,s*(X[1]-.01),1.18)],.011,.05,6);p.push((x0+.12,s*(X[1]+.16),1.36));p.rbox('b_blk',.07,.18,0,.30,.03,e=.01);p.quad('chrome',(.0355,-.075,.02),(0,.15,0),(0,0,.26));p.pop()
    # 뼈대, 짐칸
    bx0,bx1,zb,zt,hw=x0+1.60,L/2-.03,.86,2.72,.93
    for s in(-1,1):p.box('b_blk',x0+1.0,L/2-.05,s*.38-.04,s*.38+.04,.52,.70,.004)
    p.box('q_wht',bx0,bx1,-hw,hw,zb,zt,.012,skip='zxXyY');p.panel('q_wht',bx0,bx1,zb,zt,-hw,.13);[(p.push(rz=r),p.panel('q_wht',*sorted((-c,-d)) if 0 else (c,d),zb,zt,-e,.13),p.pop()) for r,c,d,e in((180,-bx1,-bx0,hw),(90,-hw,hw,bx1),(-90,-hw,hw,-bx0))];p.box('b_blk',bx0,bx1,-hw+.02,hw-.02,zb-.10,zb,.002)
    for s in(-1,1):
        for a in((bx0-.004,bx1+.004,zb-.004,zb+.05),(bx0-.004,bx1+.004,zt-.05,zt+.004),(bx0-.004,bx0+.045,zb,zt),(bx1-.045,bx1+.004,zb,zt)):p.box('alu',a[0],a[1],*sorted((s*(hw-.01),s*(hw+.010))),a[2],a[3],.003)
        [p.box('q_wht',x-.012,x+.012,*sorted((s*hw,s*(hw+.006))),zb+.05,zt-.05,.002) for x in np.linspace(bx0+.42,bx1-.42,5)];p.box('q_blu',bx0+.05,bx1-.05,*sorted((s*hw,s*(hw+.0075))),1.30,1.42,0);p.box('q_blu',bx0+.05,bx1-.05,*sorted((s*hw,s*(hw+.0075))),1.46,1.49,0)
        [p.box('b_org' if i<2 else 'b_red',x-.05,x+.05,*sorted((s*hw,s*(hw+.012))),zb-.07,zb-.03,.003) for i,x in enumerate((bx0+.3,bx0+1.4,bx1-.2))]
        for z in(.40,.56):p.rod('sus',(x0+1.75,s*(hw-.06),z),(x0+2.95,s*(hw-.06),z),.017,7)
        [p.box('sus',x-.02,x+.02,*sorted((s*(hw-.10),s*(hw-.055))),.38,.80,.002) for x in(x0+1.85,x0+2.85)]
        with p.push((L/2-1.02,s*(hw-.10),Rw),rx=90 if s<0 else -90):wh_steel(p,Rw,'q_gry')
        p.box('b_blk',L/2-1.44,L/2-.60,*sorted((s*(hw-.34),s*(hw-.05))),.735,.755,.004);p.box('rub',L/2-.60,L/2-.585,*sorted((s*(hw-.36),s*(hw-.06))),.20,.72,.002)
        # 뒷문
        p.rod('sus',(bx1+.035,s*.10,zb+.06),(bx1+.035,s*.10,zt-.06),.014,7);p.rod('sus',(bx1+.035,s*.70,zb+.06),(bx1+.035,s*.70,zt-.06),.014,7);[p.box('sus',bx1,bx1+.05,s*q-.03,s*q+.03,z-.03,z+.03,.003) for q in(.10,.70) for z in(zb+.12,1.8,zt-.12)];p.box('sus',bx1+.03,bx1+.06,min(s*.08,s*.32),max(s*.08,s*.32),1.30,1.335,.005)
        p.box('b_red',bx1-.06,bx1+.02,min(s*.60,s*.86),max(s*.60,s*.86),.60,.72,.006);p.box('b_org',bx1,bx1+.022,min(s*.60,s*.68),max(s*.60,s*.68),.61,.71,.004);p.box('alu',bx1-.005,bx1+.012,min(s*.86,s*.93),max(s*.86,s*.93),zb,zt,.002)
    p.box('x_blk',bx1,bx1+.004,-.005,.005,zb+.03,zt-.03,0);p.box('b_blk',bx1-.12,bx1+.02,-.88,.88,.50,.585,.01);p.lathe('g_blk',[(0,0)],8) if 0 else None
    with p.push((x0+1.38,0,2.08)):p.box('q_wht',-.20,.24,-.62,.62,.0,.52,.05);p.box('b_blk',-.206,-.19,-.52,.52,.08,.44,.004);[p.box('q_gry',-.212,-.205,-.52,.52,.10+i*.055,.115+i*.055,0) for i in range(6)];p.box('alu',-.10,.24,-.45,.45,-.12,.0,.004)
    p.rod('sus',(x0+1.9,.75,.45),(x0+2.7,.75,.45),.05,10);p.box('b_gry',x0+1.75,x0+2.35,.45,.86,.38,.72,.02);plate(p,b.top([(S(.66),0)])[0][0][0]-.010,.66,2,-1);plate(p,bx1+.028,.66,2,1,y=.0);p.solid(x0,L/2,-hw,hw,0,2.75)
