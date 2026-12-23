# JR 7~16번선 지상 승강장의 남쪽 부분(y 20.3 남쪽). 선로 중심선은 OSM(확인), 폭·기둥·계단 자리는 사진 각도로 계산, 천장 높이와 13~16번선 남쪽은 추정. 근거는 NOTES.md
from zp_atlas import A as AP,A2 as AP2
from zq_atlas import A3 as AP3
JOIN=os.environ.get('JOIN','')                                          # 1이면 북쪽 승강장, 위층 계단과 만나는 곳의 임시 벽을 뺀다
NB=os.environ.get('NB','')                                              # 1이면 옆 승강장 구역과 함께 쓴다: 옆 구역 몫의 배경은 빛 계산에만 쓰고 저장하지 않는다
_add=B.add;BGF=[0]
def bg(v):BGF[0]=1 if v and NB else 0                                   # 켜 두면 재질 이름 뒤에 |99가 붙는다. bake.py는 그대로 읽고 export.py는 건너뛴다
B.add=lambda mat,*a,**k:_add(mat+('|99' if BGF[0] else ''),*a,**k)
Z0=5.10;ZR=Z0-1.10;ZB=Z0-1.27;TJ=json.load(open(ZDIR+'/tracks.json'));rgp=np.random.default_rng(716)
from scipy.interpolate import CubicSpline
exec(compile(open(f'{ZDIR}/kit.py').read(),f'{ZDIR}/kit.py','exec'))
YJ=20.3;YR=-57.;YD=-186.;SLB=10.9;CE=3.55;CBM=3.75;WT=.15               # 북쪽 승강장과 만나는 줄 / 도로 밑이 끝나는 곳 / 신남쪽 콩코스가 끝나는 곳 / 위층 밑면(추정) / 천장(추정) / 상자 보 밑면(추정)
TE=(-190.,YJ);WW=off('16',-2.05);XC=mid(off('7',0),off('6',0));XE6=mid(off('5',0),off('4',0))
# ---- 승강장 다섯 개. n=위층 남쪽 출구에서 내려오는 계단, s=신남쪽 개찰구에서 내려오는 에스컬레이터 두 줄. 네 점은 발치 두 점, 위 끝 두 점
PL=dict(
 p1516=dict(w='16',e='15',n=((-49.49,3.61),(-46.93,4.06),(-44.67,-8.95),(-47.23,-9.39)),s=((-32.61,-93.22),(-29.58,-92.59),(-26.66,-106.48),(-29.69,-107.12))),
 p1314=dict(w='14',e='13',n=((-37.46,6.43),(-32.12,7.27),(-30.09,-5.78),(-35.42,-6.61)),s=((-18.52,-90.26),(-15.49,-89.62),(-12.57,-103.52),(-15.60,-104.15))),
 p1112=dict(w='12',e='11',n=((-21.23,9.72),(-18.93,9.84),(-18.27,-3.35),(-20.57,-3.46)),s=((-6.15,-87.66),(-3.11,-87.02),(-.19,-100.91),(-3.22,-101.55))),
 p910=dict(w='10',e='9',n=((-7.81,12.76),(-4.23,13.06),(-3.11,-.09),(-6.69,-.40)),s=((5.55,-85.20),(8.59,-84.56),(11.51,-98.46),(8.47,-99.10))),
 p78=dict(w='8',e='7',n=((10.58,14.96),(13.65,15.22),(14.77,2.07),(11.71,1.80)),s=((23.36,-81.46),(26.40,-80.82),(29.32,-94.72),(26.28,-95.35))))
for k,p in PL.items():
    p['WE'],p['EE']=off(p['w'],1.5),off(p['e'],-1.5);p['SN'],p['SS']=sbox(*p['n']),sbox(*p['s']);p['M']=mid(p['WE'],p['EE']);p['y0']=float(min(p['s'][0][1],p['s'][1][1]))-.9
def use(k):
    """다음에 놓는 물건이 어느 승강장 것인지 정한다"""
    global WE,EE,M15,PF,DR,CUR
    p=PL[k];CUR=k;WE,EE,M15=p['WE'],p['EE'],p['M'];PF=(WE,EE);a,b=p['w'],p['e'];DR=lambda y:(lambda g:np.array([g,1.])/np.hypot(g,1))(float(TC[a](y,1)+TC[b](y,1))/2)
def roofz(WE,EE,y,x):return Z0+(CE if y<YR or CUR=='p78' else CBM)
def tubes(WE,EE,y0,y1,step=2.5,z=3.40,w=1.05,cut=None):
    """양 가장자리를 따라 이어진 형광등"""
    for s,e in((-1,WE),(1,EE)):
        f=sh(e,-s*w)
        for y in np.arange(y0+1.3,y1-1.2,step):
            g=float(f(y+.1)-f(y))/.1;u=np.array([g,1.])/np.hypot(g,1);n=np.array([u[1],-u[0]]);c=np.array([float(f(y)),y])
            if cut is not None and cut.contains(Point(c)):continue
            B.box('zw_white',(*c,Z0+z),n*.13,u*1.22,.06,bottom=True)
            for d in(-.06,.06):B.tube('tube',[(*(c+n*d-u*1.17),Z0+z-.03),(*(c+n*d+u*1.17),Z0+z-.03)],.018,8)
            lamp(*c,Z0+z-.05)
# ---- 7·8번선의 지하로 내려가는 에스컬레이터 자리(b6RP 사진). 아래에서 5·6번선 연결 통로(z_jr56link)로 이어진다
use('p78');WD=-DR(-19.);WO=np.array([float(WE(-14.))+1.75+2.10,-14.]);WF=PR.Fr(B,WO,-WD,Z0);WHW,WL=1.95,10.8;HW_=sq(WF,-WHW,WHW,0,WL);PL['p78']['H']=HW_;WOUT=sq(WF,-WHW-WT,WHW+WT,0,WL+WT)
# ---- 바닥
for k,p in PL.items():
    use(k);y0=p['y0'];H=unary_union([p['SN'],p['SS']]+([p['H']] if 'H' in p else []));p['ALL']=H
    F=RS(WE,EE,y0,YJ,Z0,Z0,True,.10);p['F']=F;bands(F,WE,EE,y0,YJ,H,None,flo='zw_tile');edge(WE,EE,y0,YJ,.2);solid_floor(WE,EE,y0,YJ,H)
    rib('zw_ballast',sh(WE,.44),sh(EE,-.44),TE[0],y0,ZB,ZB,.4,uvm=1.5);a,b=float(WE(y0)),float(EE(y0));B.quad('zw_conc',(a,y0,ZB),(b-a,0,0),(0,0,Z0-ZB),res=.3,uvm=1.6)
# ---- 선로와 자갈
for a,c in((WW,sh(PL['p1516']['WE'],.46)),(sh(PL['p1516']['EE'],-.46),sh(PL['p1314']['WE'],.46)),(sh(PL['p1314']['EE'],-.46),sh(PL['p1112']['WE'],.46)),(sh(PL['p1112']['EE'],-.46),sh(PL['p910']['WE'],.46)),(sh(PL['p910']['EE'],-.46),sh(PL['p78']['WE'],.46))):rib('zw_ballast',a,c,*TE,ZB,ZB,.25,uvm=1.5)
E8=sh(PL['p78']['EE'],-.46);rib('zw_ballast',E8,XC,TE[0],-2.,ZB,ZB,.3,uvm=1.5);rib('zw_ballast',E8,XE6,-2.,YJ,ZB,ZB,.3,uvm=1.5)
bg(1);rib('zw_ballast',XC,off('1',6.),TE[0],-2.,ZB,ZB,.5,uvm=1.5);rib('zw_ballast',XE6,off('1',6.),-2.,YJ,ZB,ZB,.5,uvm=1.5);bg(0)
def track(k,sl=True,y0=TE[0],y1=TE[1]):
    for d in(-.5335,.5335):
        a,b=off(k,d-.034),off(k,d+.034);rib('zw_rail',a,b,y0,y1,ZR,ZR,step=2.5)
        for e,s in((a,-1),(b,1)):rib('zw_rust',e,e,y0,y1,ZR-.15,ZR,step=2.5,n=(s,0,0))
    if sl:
        f=TC[k]
        for y in np.arange(y0+.3,y1,.62):x=float(f(y));g=float(f(y,1));t=np.array([g,1.])/np.hypot(g,1);n=np.array([t[1],-t[0]]);B.box('zw_sleep',(x,y,ZB-.02),n*1.0,t*.11,.12)
for k in('16','15','14','13','12','11','10','9','8','7'):track(k);f=TC[k];Y=np.arange(-186,YJ,2.5);B.tube('zw_dark',np.c_[f(Y),Y,np.full(len(Y),ZR+5.0)],.013,4)
track('6',True,-2.);bg(1);track('6',False,TE[0],-2.);[track(k,False) for k in'54321'];bg(0)
# ---- 서쪽 옆벽(추정)
rib('zw_wall',WW,WW,TE[0],YJ,ZB,SLB,.3,n=(1,0,0),uvm=3.2);rib('zw_conc',WW,sh(WW,.42),TE[0],YJ,ZB+.62,ZB+.62,.4,uvm=1.6);rib('zw_conc',sh(WW,.42),sh(WW,.42),TE[0],YJ,ZB,ZB+.62,.3,n=(1,0,0),uvm=1.6)
# ---- 위층 밑면: 도로 밑은 누런 갈색 철판과 보, 신남쪽 콩코스 밑은 크림색 판과 갈색 보
SBA=unary_union([p[q] for p in PL.values() for q in('SN','SS')]);E0=off('1',8.)
for a,b,y0,y1,g in((WW,XC,YR,-2.,0),(WW,XE6,-2.,YJ,0),(XC,E0,YR,-2.,1),(XE6,E0,-2.,YJ,1)):bg(g);r_=RS(a,b,y0,y1,SLB,SLB,False,.5);r_.put('zw_road',strip(a,b,y0,y1).difference(SBA),1.6)
for a,b,g in((WW,XC,0),(XC,E0,1)):bg(g);r_=RS(a,b,YD,YR,SLB,SLB,False,.5);r_.put('zw_panel',strip(a,b,YD,YR).difference(SBA),2.4)
bg(0);rib('zw_iron',WW,XE6,YJ-.01,YJ+.01,SLB,SLB,None,n=(0,0,-1)) if 0 else None;x0,x1=float(WW(YJ)),float(XE6(YJ));B.quad('zw_iron',(x0,YJ,SLB-.02),(x1-x0,0,0),(0,0,.14))
def across(y,mat,h,w,a,b,flg=True):
    """선로를 가로지르는 보. 계단 자리는 비운다"""
    d=DR(y);n=np.array([d[1],-d[0]]);c=np.array([float(M15(y)),y]);f=lambda e:float((float(e(y))-c[0])/n[0]);L=LineString([c+n*f(a),c+n*f(b)]).difference(SBA.buffer(.3))
    for g in getattr(L,'geoms',[L]):
        p,q=g.coords[0],g.coords[-1];bar(mat,(*p,SLB-h/2),(*q,SLB-h/2),w,h)
        if flg:bar(mat,(*p,SLB-h),(*q,SLB-h),w+.16,.05)
def along(f,mat,ys,z,w,h,cut=SBA.buffer(.12)):
    for a,b in zip(ys,ys[1:]):
        L=LineString([(float(f(a)),a),(float(f(b)),b)]).difference(cut)
        for g in getattr(L,'geoms',[L]):
            if g.length>.2:bar(mat,(*g.coords[0],z-h/2),(*g.coords[-1],z-h/2),w,h)
DX=3.6;C0=-10.1;COLY=[-5.1+DX*i for i in range(7,-1,-1)]+[C0-DX*i for i in range(23)];IY={y:i-8 for i,y in enumerate(COLY)};use('p1112')            # 기둥 줄 간격 3.6m(9·10번선 사진 두 곳에서 계산)
for y in COLY[2:22:2]:across(y,'zw_iron',.95,.34,WW,XC if y<-2 else XE6);across(y-DX,'zw_iron',.55,.22,WW,XC if y-DX<-2 else XE6,False)
for i in range(14):across(-61.7-8.9*i,'zw_iron',.85,.34,WW,XC);across(-61.7-8.9*i+4.45,'zw_iron',.5,.2,WW,XC,False) if i else None
AR=np.linspace(YR,YJ,16);AS=np.linspace(YD,YR,16)
for p in PL.values():
    for f in(off(p['w'],-.0),off(p['e'],.0),off(p['w'],1.85),off(p['e'],-1.85)):along(f,'zw_iron',AR,SLB,.18,.55);along(f,'zw_iron',AS,SLB,.18,.5)
# ---- 기둥
CQ=[];FRONT=[Polygon([c[0],c[1],c[1]+(c[1]-c[2])*.36,c[0]+(c[0]-c[3])*.36]) for p in PL.values() for c in[np.array(p['SN'].exterior.coords[:-1])]]      # 계단 앞 4.7m는 비운다
NOCOL=unary_union([SBA.buffer(1.0),WOUT.buffer(.25)]+FRONT)
def solidcol(x,y,r):
    P=[(x+r*np.cos(a),y+r*np.sin(a)) for a in np.arange(8)*np.pi/4+np.pi/8];ccl(P,Z0,Z0+3.4,True);ccl([P[0],P[4]],Z0,Z0+3.4);ccl([P[2],P[6]],Z0,Z0+3.4);SOLIDZ.append(np.array(P))
def stripes(x,y,r,z,h=.42,k0=0):
    """붉은 빗금 띠. 그림의 빗금은 세로 110화소마다 되풀이되고 가로 256화소에 130화소 내려감. 16면을 돌아 여섯 줄이 딱 맞게 면마다 그림을 조금씩 내려 씀"""
    u0,v0,u1,v1=AP['hazard'];w_=2*(r+.012)*np.sin(np.pi/16);du=(u1-u0)*(660/16)/130;pv=(v1-v0)/512
    for i in range(16):n_=np.array([np.cos(i*np.pi/8),np.sin(i*np.pi/8)]);G=PR.Fr(B,(x+n_[0]*(r+.004),y+n_[1]*(r+.004)),n_,Z0);o=v0+(4+(i*41.25)%110)*pv;G.quad('zw_at',(-w_/2,-.006,z),(w_,0,0),(0,0,h),uv=(u0+du*.5,o,u0+du*1.5,o+392*pv))
def rcol(x,y,r,top,mat='zw_cream',mark=True):
    """둥근 강관 기둥: 아래 회색 테, 용접선, 붉은 빗금"""
    B.lathe(mat,x,y,[(r,Z0+.23),(r,Z0+.8),(r,Z0+1.6),(r,Z0+2.18),(r,Z0+2.80),(r,top)],24);B.lathe('zw_dgrey',x,y,[(r+.006,Z0),(r+.006,Z0+.22)],24)
    for z in(1.05,2.30):B.lathe('zw_dgrey',x,y,[(r+.004,Z0+z),(r+.004,Z0+z+.018)],24)
    stripes(x,y,r,2.28) if mark else None;solidcol(x,y,r+.02);CQ.append((x,y))
def sqc(x,y,s,top,m='zw_slate'):
    """둘레가 회색이고 앞뒤가 흰 네모 기둥(FujzL 사진의 서쪽 줄)"""
    d=DR(y);F=PR.Fr(B,(x,y),-d,Z0);F.box(m,-.27,.27,-.27,.27,0,top-Z0,'xXyY',res=.13);F.box('zw_dgrey',-.285,.285,-.285,.285,0,.30,'xXyYZ');block(F,-.28,.28,-.28,.28,3.4);CQ.append((x,y))
    for G in(PR.Fr(B,F.p((0,-.27,0))[:2],-d,Z0),PR.Fr(B,F.p((0,.27,0))[:2],d,Z0)):G.box('zw_white',-.17,.17,-.012,0,.34,2.22,'xXyZ');pic(G,'hazard',0,-.014,2.28,.54,.42)
    pic(PR.Fr(B,F.p((s*.27,0,0))[:2],s*F.ex[:2],Z0),'nosm',0,-.01,1.35,.38,.48)
for k,p in PL.items():
    use(k);p['rows']=[]
    for y in COLY:
        if y>YJ-1.2 or y<p['y0']+7.:continue
        d=DR(y);wd=float(EE(y)-WE(y))*d[1];s_=y<YR;i=IY[y]
        for s,e in((-1,WE),(1,EE)):
            o=2.45 if s<0 else 2.25
            if k=='p78':
                if s<0 and (i%2 or y<-26 and i%4):continue
                o=1.62 if s<0 else 2.35
            if wd<6.5:                                                   # 좁은 곳은 가운데에 한 줄
                if s>0 or i%2:continue
                o=-wd/2
                x=float(M15(y))
            else:x=float(e(y))-s*o
            if NOCOL.contains(Point(x,y)):continue
            if not(1.35<x-float(WE(y)) and 1.35<float(EE(y))-x):continue
            if k=='p78' and s<0:
                B.lathe('zw_slate',x,y,[(.21,Z0+.31),(.21,Z0+1.8),(.21,Z0+CE-.02)],20);B.lathe('zw_steel',x,y,[(.222,Z0),(.222,Z0+.30)],20);solidcol(x,y,.22);pic(PR.Fr(B,(x-.0,y+.22),(0,1),Z0),'nosm',0,-.01,1.45,.3,.38);CQ.append((x,y));continue
            if s_ and s<0 and wd>=6.5:sqc(x,y,s,Z0+CE);continue
            rcol(x,y,.39 if wd>6.5 else .33,Z0+(CE-.02 if s_ or k=='p78' else CBM-.43 if wd>6.5 else CBM-.01),mark=(i+(s>0))%2==0)
            if not s_ and k!='p78' and wd>6.5:B.lathe('zw_box',x,y,[(.39,Z0+CBM-.42),(.56,Z0+CBM-.03),(.56,Z0+CBM)],24);p['rows'].append((s,x,y))
# ---- 9~16번선, 도로 밑: 기둥 줄 위를 따라가는 크림색 강철 상자 보(두 사진에서 자리 계산, 높이 추정)
def gird(f,ys,w=.95,h=1.15,cut=None):
    z0=Z0+CBM;Y=[a for a in ys]
    for a,b in zip(Y,Y[1:]):
        L=LineString([(float(f(a)),a),(float(f(b)),b)]).difference(cut if cut is not None else SBA.buffer(.6))
        for g in getattr(L,'geoms',[L]):
            if g.length<.4:continue
            p,q=np.array(g.coords[0]),np.array(g.coords[-1]);u=(q-p)/np.hypot(*(q-p));n=np.array([u[1],-u[0]]);L_=float(np.hypot(*(q-p)));sg=1 if u[1]>0 else -1
            for sd in(-1,1):o=n*sd*w/2;P=p+o if sd>0 else q+o;D=(q-p) if sd>0 else (p-q);B.quad('zw_box',(*P,z0),(*D,0),(0,0,h),res=.25)
            a_=p-n*w/2;B.quad('zw_box',(*(a_+n*w),z0),(*(-n*w),0),(*(q-p),0),res=.18);B.quad('zw_box',(*(a_),z0+h),(*(n*w),0),(*(q-p),0),res=None)
            for c_,s_ in((p,1),(q,-1)):B.quad('zw_box',(*(c_-n*s_*w/2),z0),(*(n*s_*w),0),(0,0,h),res=.3)      # 양 끝 막음
            m=(p+q)/2                                                     # 밑면의 점검 구멍과 이음판의 볼트
            if L_>2.4:
                B.tube('zw_iron',[(*(m+n*.21*np.cos(t)+u*.36*np.sin(t)),z0-.004) for t in np.linspace(0,2*np.pi,21)],.008,4)
            for t in(-.42,-.30,.30,.42):
                for r in(-.32,-.16,0,.16,.32):c=p+u*.9+u*t+n*r;B.lathe('zw_box',c[0],c[1],[(.022,z0+.01),(.022,z0-.012),(.001,z0-.014)][::-1],6) if L_>2.4 else None
AG=[YR+.02]+[y for y in COLY[::-1] if YR+.3<y<YJ-.3]+[YJ]
for k in('p1516','p1314','p1112','p910'):
    use(k);p=PL[k]
    wd=lambda y:float(EE(y)-WE(y))*DR(y)[1];wide=[y for y in AG if wd(y)>=6.5];nar=[y for y in AG if wd(y)<6.5]
    for s,o,e in((1,2.45,WE),(-1,2.25,EE)):gird(sh(e,s*o),wide) if len(wide)>1 else None
    if nar:gird(M15,nar+([wide[0]] if wide else []),1.3)
    for y in wide:
        if IY.get(y,1)%2:continue
        d=DR(y);n=np.array([d[1],-d[0]]);a=np.array([float(WE(y))+2.9,y]);b=np.array([float(EE(y))-2.7,y]);L=LineString([a,b]).difference(SBA.buffer(.5))
        for g in getattr(L,'geoms',[L]):
            if g.length>.3:q0,q1=g.coords[0],g.coords[-1];bar('zw_box',(*q0,Z0+CBM+.62),(*q1,Z0+CBM+.62),.62,.95)
    for y in AG[1:-1]:                                                    # 가장자리로 내민 받침 팔과 형광등 틀
        for s,e,o in((1,WE,1.95),(-1,EE,1.8)):
            q=(float(e(y))+s*.45,y);bar('zw_box',(*q,Z0+4.35),(float(e(y))+s*o,y,Z0+4.15),.12,.22) if not SBA.buffer(.3).contains(Point(q)) else None
    for s,e in((1,WE),(-1,EE)):
        for o in(.98,1.12):rib('zw_steel',sh(e,s*(o-.02)),sh(e,s*(o+.02)),YR,YJ,Z0+3.52,Z0+3.52,None,n=(0,0,-1))
        for y in np.arange(YR+1,YJ,3.6):bar('zw_steel',(float(e(y))+s*1.05,y,Z0+3.5),(float(e(y))+s*1.05,y,Z0+4.35),.03,.03)
    tubes(WE,EE,YR,YJ,cut=p['SN'].buffer(1.15))
# ---- 7·8번선의 도로 밑: 흰 평천장, 에스컬레이터 위는 잔구멍 회색 판
use('p78');p=PL['p78'];oW,oE=sh(WE,.30),sh(EE,-.30);R_=RS(oW,oE,YR,YJ,Z0+CE,Z0+CE,False,.16);PG_=strip(oW,oE,YR,YJ).difference(p['SN'])
IN_=strip(sh(WE,2.6),sh(EE,-3.0),-28.,-9.).difference(p['SN']);R_.put('zw_ceil',PG_.difference(IN_),1.6);R_.put('zw_louv2',IN_,.5);tubes(WE,EE,YR,YJ,z=CE-.09,cut=p['SN'].buffer(.2))
for e,s in((oW,-1),(oE,1)):rib('zw_white',e,e,YR,YJ,Z0+CE-.03,Z0+CE+.55,.4,n=(s,0,0))
for y in np.arange(-26.,-10.,3.2):
    for x in(-1.1,.9):q=WF.p((x,-(y+14.),0));B.box('zw_white',(q[0],q[1],Z0+CE-.09),(.07,0),(0,1.1),.06,bottom=True);B.tube('tube',[(q[0],q[1]-1.05,Z0+CE-.11),(q[0],q[1]+1.05,Z0+CE-.11)],.018,8);lamp(q[0],q[1],Z0+CE-.14)
# ---- 신남쪽 콩코스 밑: 흰 살 천장(FujzL 사진)
for k,p in PL.items():
    use(k);y0=p['y0'];oW,oE=sh(WE,.35),sh(EE,-.35);R_=RS(oW,oE,y0,YR,Z0+CE,Z0+CE,False,.16);P_=strip(oW,oE,y0,YR).difference(p['SS']);R_.put('zw_ceil',P_,1.6)
    for e,s in((oW,-1),(oE,1)):rib('zw_white',e,e,y0,YR,Z0+CE-.05,Z0+CE+.45,.4,n=(s,0,0))
    a,b=float(oW(YR)),float(oE(YR));B.quad('zw_white',(b,YR+.01,Z0+CE),(a-b,0,0),(0,0,1.6),res=.3);tubes(WE,EE,y0,YR,z=CE-.09,cut=p['SS'].buffer(.25))
    for y in np.arange(y0+2.,YR,8.9):across_=[(float(oW(y))+.1,y),(float(oE(y))-.1,y)];[bar('zw_iron',(*q,Z0+CE+.02),(*q,SLB-.5),.10,.10) for q in across_]
# ---- 8번선과 9번선 사이의 콘크리트 턱과 크림색 문형 기둥(b6RP, -2Q9 사진)
M89=lambda y:(TC['9'](y)+TC['8'](y))/2;PB=(-54.,17.);bs,be=sh(M89,-.62),sh(M89,.62);rib('zw_conc',bs,be,*PB,ZB+1.25,ZB+1.25,.3,uvm=1.6)
for f,s in((bs,-1),(be,1)):rib('zw_conc',f,f,*PB,ZB,ZB+1.25,.3,n=(s,0,0),uvm=1.6)
for y,s in((PB[0],-1),(PB[1],1)):a,b=float(bs(y)),float(be(y));B.quad('zw_conc',((a if s<0 else b),y,ZB),((b-a)*-s,0,0),(0,0,1.25),res=.3,uvm=1.6)
PY=np.arange(PB[0]+1.4,PB[1]-.5,7.2);zt=ZB+1.25
use('p910')
for y in PY:
    d=DR(y);n=np.array([d[1],-d[0]]);x=float(M89(y));q=np.array([x,y])
    for a,b,c in((.16,.30,.24),):
        B.box('zw_box',(x,y,zt),n*.17,d*.24,SLB-.9-zt,res=.3)
    for s in(-1,1):
        for i in range(5):t0,t1=i/5*np.pi/2,(i+1)/5*np.pi/2;A_=q+d*s*(.24+1.0*(1-np.cos(t0)));B_=q+d*s*(.24+1.0*(1-np.cos(t1)));bar('zw_box',(*A_,Z0+2.65+.95*np.sin(t0)),(*B_,Z0+2.65+.95*np.sin(t1)),.26,.12)
        for t in(-1,1):bar('zw_box',(*(q+n*t*.15),SLB-2.0),(*(q+n*t*1.3),SLB-.9),.2,.2)
along(M89,'zw_box',list(PY),Z0+4.35,.34,.70,Polygon())
for o in(-.21,.21):along(sh(M89,o),'zw_box',list(PY),Z0+4.36,.06,.05,Polygon());along(sh(M89,o),'zw_box',list(PY),Z0+3.66,.06,.05,Polygon())
# ---- 콩코스 밑 선로 사이의 네모난 철골 기둥(5·6번선 구역과 같은 줄, 추정)
for i in range(14):
    y=-61.7-8.9*i
    for a,b in(('16','15'),('14','13'),('12','11'),('10','9'),('8','7')):
        kk='p'+a.replace('10','9').replace('16','15') if 0 else dict(zip(('16','14','12','10','8'),PL))[a];use(kk)
        if y>PL[kk]['y0']+1:continue
        x=float(M15(y));q=Point(x,y)
        if SBA.buffer(.6).contains(q):continue
        d=DR(y);n=np.array([d[1],-d[0]]);B.box('zw_beam',(x,y,ZB),n*.30,d*.30,SLB-.85-ZB,res=.35)
# ---- 계단 상자
RAISEDZ=[]
for k,p in PL.items():
    use(k);southbox(p['SN'],'zw_greyw' if k in('p78',) else 'zw_cream',True);southbox(p['SS'],'zw_cream',True)
    RAISEDZ.append((Z0,False,strip(sh(WE,-.02),sh(EE,.02),p['y0'],YJ)))      # 외곽선 위의 칸이 검사에서 빠지지 않게 2cm 넓힘
RAISEDZ.append((Z0,True,HW_))
OUTZ=unary_union([strip(p['WE'],p['EE'],p['y0']+.02,YJ-.02) for p in PL.values()]+[strip(PL[a]['M'],PL[b]['M'],-39.9869,-39.9839) for a,b in zip(list(PL),list(PL)[1:])])      # 승강장들은 다른 구역을 거쳐야 오갈 수 있다. 외곽이 하나여야 해서 폭 3mm 띠로 잇는다
for f in('dress','back'):exec(compile(open(f'{ZDIR}/{f}.py').read(),f'{ZDIR}/{f}.py','exec'))
json.dump([dict(w=p['w'],e=p['e'],foot=float(p['s'][0][1]),west=k not in('p1314','p910'),box=float(p['n'][3][1])-1.,s=[float((p['s'][0][0]+p['s'][1][0])/2-.15),float(p['s'][1][1])+.8]) for k,p in PL.items()],open(os.environ.get('WORK','/tmp/w')+'/feet.json','w'))      # 걷기 경로(route.py)가 읽는다
