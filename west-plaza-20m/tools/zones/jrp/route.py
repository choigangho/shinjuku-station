"""걷기 검사 경로를 만들어 zone.json에 적는다. 지은 뒤 WORK를 정하고 돌린다: python3 route.py"""
import json,os,pickle,heapq,numpy as np
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
from shapely.prepared import prep
D=os.path.dirname(os.path.abspath(__file__));S=pickle.load(open(os.environ['WORK']+'/scene.pkl','rb'));o=Polygon(S['outline']);Z0=5.1
SL=[Polygon(p) for z,s,p in S['raised'] if s];ob=[Polygon(p).buffer(0) for p in S['solids']]
free=o.buffer(-.40).difference(unary_union(ob+SL).buffer(.40));fr=prep(free);g=.25;x0,y0,x1,y1=o.bounds
X=np.arange(x0,x1,g);Y=np.arange(y0,y1,g);ok={(i,j) for i,x in enumerate(X) for j,y in enumerate(Y) if fr.contains(Point(x,y))};pt=lambda c:(float(X[c[0]]),float(Y[c[1]]))
near=lambda p:min(ok,key=lambda c:(X[c[0]]-p[0])**2+(Y[c[1]]-p[1])**2)
def path(a,b):
    q=[(0,a)];co={a:0};fm={a:None}
    while q:
        _,c=heapq.heappop(q)
        if c==b:break
        for d in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
            n=(c[0]+d[0],c[1]+d[1])
            if n in ok and (d[0]==0 or d[1]==0 or ((c[0]+d[0],c[1]) in ok and (c[0],c[1]+d[1]) in ok)):
                k=co[c]+np.hypot(*d)
                if k<co.get(n,1e9):co[n]=k;fm[n]=c;heapq.heappush(q,(k+np.hypot(n[0]-b[0],n[1]-b[1]),n))
    if b not in fm:return None
    r=[b]
    while fm[r[-1]] is not None:r.append(fm[r[-1]])
    return r[::-1]
STR=json.load(open(os.environ['WORK']+'/stairs.json'))
T=[(-55,46),(-58.6,30),(-58,22),(-49,22),(-49.8,34),(-53,40),(-61,50),'D',(-61.5,64),(-59,71),(-54.5,66),(-52.6,55),(-55,72),(-60,82),(-63.5,95),(-65.4,101),(-61.7,108),'C',(-56.6,108),(-56.5,96),(-61,110),(-65,125),(-57.6,125),(-61,135),(-66,150),(-62.9,152),'A',(-66.2,160),(-60,168.8),(-58,160),(-60.9,171.2),'B',(-65.7,178),(-62,184),(-57.6,178),(-58,192),(-64.5,192),(-64.8,206.6),(-63.5,215),(-60.5,220),'N',(-57.6,214),(-60,205),(-57.5,221),(-57.6,226),(-60,230),(-60,239.5),(-61.6,239.),(-58,200),(-61,110),(-56,80),(-55,46)]
R=[];cur=near(T[0]);bad=[]
def go(t):
    global cur
    b=near(t);p=path(cur,b)
    if np.hypot(pt(b)[0]-t[0],pt(b)[1]-t[1])>1:print('먼 목표',t,pt(b))
    if p is None:bad.append(t);return
    if not R:R.append([*pt(cur),Z0])
    i=0
    while i<len(p)-1:
        j=len(p)-1
        while j>i+1 and (np.hypot(p[j][0]-p[i][0],p[j][1]-p[i][1])*g>28 or not fr.contains(LineString([pt(p[i]),pt(p[j])]))):j-=1
        R.append([*pt(p[j]),Z0]);i=j
    cur=b
for t in T[1:]:
    if isinstance(t,str):
        s=STR[t];o_,d=np.array(s['o']),np.array(s['d']);go(o_-d*.9)
        n=np.array([-d[1],d[0]]);w=s['hw']-.45;L=s['L']
        for a,b,z in((-.6,-w,0),(5.2,-w,-2.38),(L,-w,-5.1),(L,w,-5.1),(5.2,w,-2.38),(-.6,w,0)):R.append([*(o_+d*a+n*b),Z0+z])
        cur=near(R[-1][:2])
    else:go(t)
# 13·14번선. 두 승강장은 이 구역 안에서 이어지지 않으므로 따로 걷는다(WALK_RANGE로 나눔)
T2=[(-37.5,42),(-37,41),(-41.5,41.5),(-32.7,36),(-32.2,25),(-33,40),(-38.4,52),'D2',(-44.4,60),(-44.6,66),(-41,71),(-36.6,66),(-36,59),(-38,72),(-41.5,82),(-45.6,90),(-38.6,94),(-38,87),(-43,99.8),(-46.6,105),(-43.8,112.3),'C2',(-39.4,106),(-41,113),(-47,122),(-41.5,122),(-44.5,126),(-48,140),(-42.8,140),(-45.8,150),(-48,165),(-46.2,175.4),'N2',(-48.9,181),(-46.4,190),(-43.6,181),(-44,195),(-48.6,200),(-46.4,209),(-44.4,216),(-46.6,221),(-48.9,216),(-46.6,232),(-46.5,240),(-46.6,221),(-44.4,216),(-43.7,190),(-45,150),(-39,97),(-37.5,42)]
T3=[(-22,45),(-25.3,41),(-24.9,31),(-21.5,26),(-18,31),(-18.6,41),(-19,46),(-22,55),(-22,65),'D3',(-26.4,70),(-27,77),(-24.5,81),(-20.9,77),(-21,68),(-22,83),(-28.4,97),(-29.4,104),(-27,107),(-23.6,100),(-23.8,106),(-24.6,114),(-27.5,123),(-30.8,114),(-28,126),(-29,142),(-32.5,150),(-27.5,150),(-31,165),(-31.4,173),'N3',(-34.3,180),(-32,190),(-29.4,196),(-28.7,181),(-28.6,175),(-29.5,192),(-32,212),(-32.6,222),(-32.8,240),(-32.6,222),(-32,200),(-34.2,181),(-31,160),(-25,95),(-22,45)]
T4=[(-3.6,47),(-9,47.5),(-5,53),(-3.8,60),(-9,59),(-3.6,66),(-10.6,67.5),(-7,68.4),'D4',(-10.9,74),(-11.6,85),(-9.5,91.5),(-5.8,85),(-5,72),(-7,95),(-12.7,99),(-13,105.5),(-10.5,109),(-7.6,102),(-8.5,95),(-9,110),(-8.4,122),(-9,134),(-15.5,122),(-16.6,134),(-13,134.3),(-17.2,141),(-14.5,149.5),(-11.2,140),(-12,150),(-16.2,168.5),'N4',(-19.5,175),(-18,187),(-14.4,180),(-15,168),(-17.5,192),(-19.5,211),(-17.5,190),(-19.3,178),(-15,155),(-17,125),(-10.5,95),(-3.6,47)]
_R=[];K_=[];SEED=[];first=R
def seg(T):
    global R,cur
    R=[];cur=near(T[0])
    for t in T[1:]:
        if isinstance(t,str):
            s=STR[t];o_,d=np.array(s['o']),np.array(s['d']);go(o_-d*.9);n=np.array([-d[1],d[0]]);w=s['hw']-.45;L=s['L']
            for a,b,z in((-.6,-w,0),(5.2,-w,-2.38),(L,-w,-5.1),(L,w,-5.1),(5.2,w,-2.38),(-.6,w,0)):R.append([*(o_+d*a+n*b),Z0+z])
            cur=near(R[-1][:2])
        else:go(t)
    return R
_R=first;K_=[[0,len(first)-1]]
for T_ in(T2,T3,T4):r=seg(T_);SEED.append([round(float(v),2) for v in r[0][:2]]);K_.append([len(_R),len(_R)+len(r)-1]);_R=_R+r
R=_R;print('나눠 걷기:',K_);json.dump(K_,open(os.environ['WORK']+'/ranges.json','w'))
J=json.load(open(D+'/zone.json'));J['seeds']=SEED;J['title']='JR 9~16번선 승강장';J['route']=[[round(float(v),2) for v in r] for r in R];json.dump(J,open(D+'/zone.json','w'),ensure_ascii=False)
P=np.array(R);print('지점',len(R),'길이',round(float(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1).sum()),1),'못 간 곳',bad)
