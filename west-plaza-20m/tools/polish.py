"""어색한 곳을 고치는 공용 도우미. build.py가 hall.py 앞에서 한 번 부른다.
door: 문틀·문짝·손잡이가 있는 문 / wallseams: 큰 민무늬 벽과 기둥의 판 이음매와 걸레받이 / lay: 끊기지 않는 점자블록
fbox: 둥근 경보등이 달린 소화전 / mannequin: 입체 마네킹
이음매 간격, 문틀 폭, 손잡이 높이 같은 값은 모두 추정(흔한 치수)."""
from shapely.geometry import LineString as _LS,Point as _PT
# ---------- 문
def pdisc(F,mat,x,z,r,y,seg=20):
    """벽에 붙은 둥근 판(앞면)"""
    t=np.linspace(0,2*np.pi,seg+1)[:-1];V=[F.p((x,y,z))]+[F.p((x+r*np.cos(q),y,z+r*np.sin(q))) for q in t]
    F.B.addfix(mat,V,np.tile(F.d((0,-1,0)),(seg+1,1)),np.zeros((seg+1,2)),[[0,i+1,(i+1)%seg+1] for i in range(seg)])
def pdome(F,mat,x,z,r,y,d,seg=20):
    """벽에서 볼록하게 나온 등"""
    P=[(1,0),(.92,.45),(.7,.75),(.38,.94),(0,1.)];t=np.linspace(0,2*np.pi,seg+1);V=[];N=[];f=[]
    for k,h in P:
        for q in t:V.append(F.p((x+r*k*np.cos(q),y-d*h,z+r*k*np.sin(q))));n=np.array([k*np.cos(q)/r,-h/d,k*np.sin(q)/r]);N.append(F.d(n/np.linalg.norm(n)))
    for i in range(len(P)-1):
        for k in range(seg):a=i*(seg+1)+k;f+=[[a,a+1,a+seg+2],[a,a+seg+2,a+seg+1]]
    F.B.addfix(mat,V,N,np.zeros((len(V),2)),f)
def door(F,x0,x1,z0,h,leaf='jdoor',pair=False,frame='msteel',plate=True,kick=True,hinge=1):
    """벽 좌표틀 F에 여닫이문을 단다. x0~x1은 문틀 바깥, h는 문틀 높이, hinge=1이면 경첩이 오른쪽"""
    f=.055;x0,x1=min(x0,x1),max(x0,x1)
    for a,b in((x0,x0+f),(x1-f,x1)):F.box(frame,a,b,-.060,0,z0,z0+h,'xXy')
    F.box(frame,x0,x1,-.060,0,z0+h-f,z0+h,'xXyzZ');F.box('steel',x0+f,x1-f,-.055,0,z0,z0+.012,'yZ')
    F.quad('blackm',(x0+f,-.016,z0),(x1-x0-2*f,0,0),(0,0,h-f))                          # 문짝 둘레의 틈
    m=(x0+x1)/2;L=[(x0+f,m,-1),(m,x1-f,1)] if pair else [(x0+f,x1-f,hinge)]
    for a,b,s in L:
        a+=.004;b-=.004;t=z0+h-f-.005;F.box(leaf,a,b,-.034,-.010,z0+.014,t,'xXyzZ');F.quad(leaf,(a,-.0345,z0+.014),(b-a,0,0),(0,0,t-z0-.014),sub=(2,5))
        k=a+.075 if s>0 else b-.075;F.box('steel',k-.021,k+.021,-.040,-.0345,z0+.93,z0+1.12,'xXyzZ');F.tube('steel',[(k,-.036,z0+1.055),(k,-.088,z0+1.055),(k+s*.115,-.088,z0+1.055)],.0095,8);pdisc(F,'blackm',k,z0+.965,.007,-.041,8)
        g=b if s>0 else a
        for q in(.18,h*.5,h-.28):F.box('steel',g-.010,g+.010,-.046,-.030,z0+q,z0+q+.11,'xXyzZ')
        if kick:F.quad('steel',(a+.03,-.0375,z0+.045),(b-a-.06,0,0),(0,0,.20),sub=(2,1))
        c=g-s*.20;F.box(frame,c-.11,c+.11,-.085,-.034,t-.085,t-.030,'xXyzZ');F.tube('steel',[(c-s*.06,-.075,t-.02),(c-s*.30,-.095,t-.02),(c-s*.42,-.050,t-.02)],.008,6)     # 도어 체크
    if plate:
        c=(L[0][0]+L[0][1])/2;F.box('white',c-.12,c+.12,-.039,-.0345,z0+1.46,z0+1.54,'xXyzZ');[F.quad('mbase',(c-.09,-.0405,z0+q),(w,0,0),(0,0,.014)) for q,w in((1.507,.18),(1.478,.11))]
def fbox(F,x,z0=0.,w=.80,h=1.38):
    """붙박이 소화전: 문틀, 문짝, 당기는 손잡이, 둥근 붉은 표시등, 누름 단추, 소리 구멍. 겉 크기는 전에 만든 것과 같음"""
    a,b=x-w/2,x+w/2;F.box('msteel',a,b,-.05,0,z0+.02,z0+h,'xXyZ',res=.1);s=z0+h-.31;y=-.052
    for q in(a+.02,b-.026):F.quad('blackm',(q,y,z0+.05),(.006,0,0),(0,0,h-.08))
    for q in(z0+.05,s,z0+h-.036):F.quad('blackm',(a+.02,y,q),(w-.04,0,0),(0,0,.006))
    F.box('steel',b-.13,b-.07,-.056,-.05,z0+.58,z0+.72,'xXyzZ');F.box('blackm',b-.118,b-.082,-.060,-.056,z0+.60,z0+.70,'xXyzZ');F.box('steel',b-.110,b-.090,-.074,-.060,z0+.61,z0+.69,'xXyzZ')
    for q in(z0+.16,s-.20):F.box('steel',a+.012,a+.030,-.060,-.05,q,q+.10,'xXyzZ')
    F.quad('redm',(a+.13,-.053,z0+.80),(w-.40,0,0),(0,0,.10));[F.quad('white',(a+.16+i*.095,-.0545,z0+.822),(.066,0,0),(0,0,.056)) for i in range(int((w-.44)/.095))]     # 글자판(글자 없는 흰 칸)
    c=s+.15;pdisc(F,'steel',a+.20,c,.075,-.054);pdome(F,'redm',a+.20,c,.062,-.054,.055)
    pdisc(F,'steel',a+.38,c,.052,-.054);pdisc(F,'redm',a+.38,c,.043,-.056);pdisc(F,'white',a+.38,c,.020,-.058)
    for i in range(5):F.quad('blackm',(b-.27,-.053,c-.055+i*.024),(.18,0,0),(0,0,.010))
# ---------- 판 이음매와 걸레받이
SEAMW={'panelw':1.2,'white':1.2,'plaster':1.2,'j11side':1.2,'bbrown':1.0,'concrete':1.8,'walltile':1.8}
FLV=(0.,KZ,PZ,-3.88);BASEW=('panelw','white','plaster')
def wallseams():
    """mesh.py가 적어 둔 큰 세로 면(라이트맵이 있는 것)에 세로 이음매, 높은 곳과 기둥에는 가로 이음매를 붙인다.
    이미 이음매나 걸레받이가 붙어 있는 면은 건너뛴다. 걸레받이는 파트 0과 1만(JR 쪽은 jrn.py가 넣음)."""
    keep=B.part;st=[0,0,0]
    old={}
    for p in(0,1,2):
        V=[np.concatenate(B.v[k]) for k in(f'{m}|{p}' if p else m for m in('mbase','blackm')) if k in B.v];old[p]=np.concatenate(V) if V else np.zeros((0,3))
    for p,mat,o,du,dv in list(B.walls):
        if mat not in SEAMW or abs(du[2])>1e-6 or dv[2]<1.5 and (np.linalg.norm(du)<2.5 or min(abs(o[2]-f) for f in FLV)<.04):continue      # 낮은 면은 천장에서 내려온 긴 벽만
        L,h=np.linalg.norm(du),dv[2];e=du/L;n=np.cross(e,[0,0,1.]);B.part=p;V=old[p];w=V[np.abs((V-o)@n-.006)<.014];u=(w-o)@e;z=w[:,2]-o[2]
        q=lambda x,zz,a,b,m='mbase',y=.003,s=(1,1):B.quad(m,o+e*x+n*y+np.array([0,0,zz]),e*a,(0,0,b),sub=s)
        low=min(abs(o[2]-f) for f in FLV)<.04;sk=low and p<2 and mat in BASEW and not((u>-.05)&(u<L+.05)&(z<.2)&(z>.03)).any();zb=.10 if sk else 0.
        if sk and p==0 and o[2]<.04 and KFLOOR.contains(_PT((o+e*L/2+n*.2)[:2])):zb=KZ+.10                    # 벽은 0m부터 섰지만 바닥이 0.60m인 게이오 쪽
        g=zb-.10
        if sk:q(0,g,L,.10,y=.007,s=(max(1,int(L)),1));q(0,zb,L,.005,'steel',.007);B.quad('mbase',o+np.array([0,0,zb]),n*.007,du);st[0]+=1
        if L<.5 or ((u>.08)&(u<L-.08)&(z>.5)&(z<h-.05)).sum()>7:continue
        dark='blackm' if mat=='bbrown' else 'mbase';t=.006
        if L<=2.2 and h>1.9:                                                        # 기둥: 가로 이음매, 넓으면 가운데 세로 한 줄
            for zz in np.arange(1.25,h-.35,1.25):q(0,zz,L,t,dark);st[1]+=1
            if L>1.45:q(L/2-t/2,zb,t,h-zb,dark,s=(1,4));st[1]+=1
            continue
        k=max(1,int(round(L/SEAMW[mat])));d=L/k
        for i in range(k):q((i+.5)*d-t/2,zb,t,h-zb,dark,s=(1,4));st[1]+=1
        if mat in('concrete','walltile') and h>1.5:                                                            # 거푸집 자국: 가로 줄과 구멍
            for zz in np.arange(.9,h-.2,.9):q(0,zz,L,t*.7,dark,s=(max(1,int(L)),1))
            for i in range(k):
                for a in(-.3,.3):
                    for zz in np.arange(.45,h-.15,.9):
                        x=(i+.5)*d+d*a
                        if 0<x<L:c=o+e*x+n*.0035+np.array([0,0,zz]);r=.017;P=[c]+[c+r*(np.cos(g)*e+np.sin(g)*np.array([0,0,1.])) for g in np.arange(8)*np.pi/4];B.addfix(dark,P,np.tile(n,(9,1)),np.zeros((9,2)),[[0,j+1,(j+1)%8+1] for j in range(8)]);st[2]+=1
        elif h>3.4:q(0,2.45,L,t,dark,s=(max(1,int(L)),1))
    for A,d,L,z0,z1,n in SLW:                                                           # 광장 계단의 비스듬한 옆벽: 높이가 달라지는 만큼만
        B.part=0;top=lambda x:min(H,z0+(z1-z0)*x/L)-.02;e=np.array([*d,0.]);o=np.array([*A,0.])+n*.003;Z=np.array([0,0,1.]);s=1 if np.cross(e,Z)@n>0 else -1
        def bar(x,z,a,b,sub):B.quad('mbase',o+e*(x if s>0 else x+a)+Z*z,e*a*s,Z*b,sub=sub)
        for x in np.arange(.9,L-.1,1.8):bar(x,0,.006,top(x),(1,4));st[1]+=1
        for zz in np.arange(.9,H-.2,.9):
            x=max(0.,(zz+.02-z0)/(z1-z0)*L)
            if x<L-.2:bar(x,zz,L-x,.004,(max(1,int(L-x)),1))
        for x in np.arange(.36,L,.9):
            for zz in np.arange(.45,top(x)-.05,.9):c=o+e*x+Z*zz+n*.0005;P=[c]+[c+.017*(np.cos(g)*e+np.sin(g)*Z) for g in np.arange(8)*np.pi/4];B.addfix('mbase',P,np.tile(n,(9,1)),np.zeros((9,2)),[[0,j+1,(j+1)%8+1] for j in range(8)]);st[2]+=1
    B.part=keep;print('이음매: 걸레받이',st[0],'줄',st[1],'구멍',st[2])
# ---------- 점자블록: 선을 모아 두었다가 만나는 곳에 멈춤 블록을 놓고 사이를 빈틈없이 채운다
def lay(S,strip,dot,ok,hd=.30):
    """S: [(시작, 끝, 줄 수)]. strip(c,d,m,반길이), dot(c,d,m). ok(c)가 거짓이면 놓지 않는다"""
    S=[(np.array(a,float),np.array(b,float),w) for a,b,w in S];S=[s for s in S if np.hypot(*(s[1]-s[0]))>.2];ND=[]
    U=[(b-a)/np.hypot(*(b-a)) for a,b,_ in S];G=[_LS([a,b]) for a,b,_ in S]
    for i in range(len(S)):
        for j in range(i):
            c=U[i][0]*U[j][1]-U[i][1]*U[j][0]
            if abs(c)<.42 or G[i].distance(G[j])>.50:continue
            r=S[j][0]-S[i][0];t=(r[0]*U[j][1]-r[1]*U[j][0])/c;P=S[i][0]+U[i]*t
            if all(np.hypot(*(P-q[0]))>.5 for q in ND) and max(G[i].distance(_PT(P)),G[j].distance(_PT(P)))<.62:ND.append((P,U[i] if G[i].length>G[j].length else U[j]))
    for P,d in ND:
        m=np.array([-d[1],d[0]])
        for a in(-.5,.5):
            for b in(-.5,.5):
                c=P+d*a*hd+m*b*hd
                if ok(c):dot(c,d,m,hd/2)
    for (a,b,w),d in zip(S,U):
        L=np.hypot(*(b-a));m=np.array([-d[1],d[0]]);cut=[]
        for P,g in ND:
            t=(P-a)@d;o=abs((P-a)@m)
            if o<.35 and -.7<t<L+.7:r=hd*(1.+.30*abs(np.sin(2*np.arctan2(d[0]*g[1]-d[1]*g[0],d@g))));cut.append((t-r,t+r))
        cut.sort();t0=0.;iv=[]
        if cut and -.1<cut[0][0]<.5 and False:pass
        for p,q in cut:
            if p-t0>.12:iv.append((t0,p))
            t0=max(t0,q)
        if L-t0>.12:iv.append((t0,L))
        # 선 끝이 만나는 자리에 조금 못 미치면 거기까지 늘인다
        for k,(p,q) in enumerate(iv):
            if k==len(iv)-1 and q==L:
                x=[c[0] for c in cut if 0<c[0]-L<.6];q=x[0] if x else q
            if k==0 and p==0.:
                x=[c[1] for c in cut if 0<-c[1]<.6];p=-abs(x[-1]) if x else p
            n=max(1,int(round((q-p)/.3)));h=(q-p)/n/2
            for i in range(n):
                for j in range(w):
                    c=a+d*(p+(2*i+1)*h)+m*(j-(w-1)/2)*.3
                    if ok(c) and not any(abs((c-P)@g)<hd-.02 and abs((c-P)@np.array([-g[1],g[0]]))<hd-.02 for P,g in ND):strip(c,d,m,h-.002)
    return len(ND)
# ---------- 입체 마네킹
def loft(F,mat,sec,seg=14):
    """sec: [(z, x중심, y중심, x반지름, y반지름)]. 타원 단면을 잇는다"""
    t=np.linspace(0,2*np.pi,seg+1);V=[];N=[];f=[]
    for i,(z,cx,cy,rx,ry) in enumerate(sec):
        a,b=sec[max(i-1,0)],sec[min(i+1,len(sec)-1)];sl=-(b[3]-a[3])/max(1e-6,abs(b[0]-a[0]))*np.sign(b[0]-a[0] or 1)
        for q in t:V.append(F.p((cx+rx*np.cos(q),cy+ry*np.sin(q),z)));n=np.array([np.cos(q)/max(rx,.01)*.1,np.sin(q)/max(ry,.01)*.1,np.clip(sl,-2,2)]);N.append(F.d(n/np.linalg.norm(n)))
    for i in range(len(sec)-1):
        for k in range(seg):a=i*(seg+1)+k;f+=[[a,a+1,a+seg+2],[a,a+seg+2,a+seg+1]]
    F.B.addfix(mat,V,N,np.zeros((len(V),2)),f)
def mannequin(F,x,y,z,top,bot,coat=False,pose=0,skin='lampw'):
    """키 1.72m(추정). 받침, 다리, 치마나 바지, 웃옷, 팔, 목과 머리"""
    q=lambda S:[(z+a,x+b,y+c,r,s) for a,b,c,r,s in S];s=1 if pose%2 else -1
    F.lathe('steel',x,y,[(.0,z+.012),(.15,z+.012),(.15,z)],20);skirt=bot!='trousers'
    for k in(-1,1):loft(F,skin if skirt else 'slate',q([(.02,k*.075,-.03,.035,.085),(.07,k*.075,0,.032,.042),(.30,k*.080,.0,.050,.055),(.48,k*.083,0,.048,.052),(.84,k*.085,0,.082,.088)]),10);loft(F,'blackm',q([(.012,k*.075,-.04,.040,.105),(.05,k*.075,-.03,.038,.09),(.075,k*.075,-.0,.036,.048)]),10)
    if skirt:loft(F,bot,q([(.50 if pose%3 else .40,0,0,.225,.18),(.70,0,0,.195,.15),(.90,0,0,.172,.125),(1.02,0,0,.135,.10)]))
    e=.60 if coat else .86;loft(F,top,q([(e,0,0,.215 if coat else .178,.165 if coat else .132),(.95,0,0,.180,.135),(1.06,0,0,.150,.115),(1.22,0,0,.175,.125),(1.36,0,0,.190,.110),(1.43,0,0,.150,.085),(1.475,0,0,.066,.060)]))
    if coat:F.box('blackm',x-.155,x+.155,y-.125,y+.0,z+1.045,z+1.08,'y');[F.lathe('jbrass',x+.03,y-.128+.01*abs(i-1),[(0,z+1.0+i*.11+.012),(.012,z+1.0+i*.11+.006),(.012,z+1.0+i*.11-.006),(0,z+1.0+i*.11-.012)],8) for i in range(3)]
    else:loft(F,bot if skirt else top,q([(1.435,0,-.0,.085,.075),(1.50,0,.0,.062,.062)]),12)
    for k in(-1,1):
        bend=k==s;P=[(k*.150,0,1.395),(k*.195,0,1.35),(k*.235,.01,1.20),(k*.255,.0,1.08)]+([(k*.215,-.12,1.02),(k*.13,-.20,1.05)] if bend else [(k*.265,-.02,.95),(k*.262,-.045,.84)])
        F.tube(top,[(x+a[0],y+a[1],z+a[2]) for a in P],.041,12)
        a=P[-1];F.lathe(skin,x+a[0],y+a[1],[(0,z+a[2]+.05),(.028,z+a[2]+.03),(.030,z+a[2]-.03),(.016,z+a[2]-.085),(0,z+a[2]-.09)],10)
        if not bend and pose%2:F.box('jbrass' if pose%4==1 else 'dback',x+a[0]-.055,x+a[0]+.055,y+a[1]-.14,y+a[1]+.14,z+.46,z+.70);F.tube('blackm',[(x+a[0],y+a[1]-.07,z+.70),(x+a[0],y+a[1],z+a[2]-.06),(x+a[0],y+a[1]+.07,z+.70)],.006,6)
    loft(F,skin,q([(1.47,0,0,.046,.048),(1.55,0,-.005,.043,.046),(1.575,0,-.02,.055,.070),(1.62,0,-.015,.070,.088),(1.68,0,-.005,.076,.094),(1.735,0,.0,.066,.082),(1.775,0,.0,.036,.046),(1.785,0,0,.004,.004)]))
def aim(x,y,az,poly=None):
    """(x,y)에서 방위 az(북 0, 동 90)로 본 벽의 자리와 좌표틀. poly는 걷는 곳"""
    d=np.array([np.sin(np.radians(az)),np.cos(np.radians(az))]);o=np.array([x,y],float);best=None
    for r in[poly.exterior]+list(poly.interiors):
        C=np.array(r.coords)
        for a,b in zip(C,C[1:]):
            e=b-a;c=d[0]*e[1]-d[1]*e[0]
            if abs(c)<1e-9:continue
            w=a-o;t=(w[0]*e[1]-w[1]*e[0])/c;u=(w[0]*d[1]-w[1]*d[0])/c
            if t>.05 and 0<=u<=1 and(best is None or t<best[0]):n=np.array([e[1],-e[0]])/np.hypot(*e);best=(t,o+d*t,n if n@d<0 else -n)
    return best[1],best[2]
# ---------- 그 밖의 물건
def cab(F,x0,x1,y,z0,h):
    """붙박이장 앞면: 문 네 짝의 틈, 손잡이, 걸레받이, 윗판"""
    n=4;w=(x1-x0)/n;F.box('mbase',x0,x1,y-.004,y,z0,z0+.08,'y');F.box('stone',x0-.02,x1,y-.02,0,z0+h,z0+h+.03,'xXyzZ')
    for i in range(n):
        if i:F.quad('mbase',(x0+i*w-.003,y-.003,z0+.08),(.006,0,0),(0,0,h-.08))
        k=x0+(i+(.86 if i%2==0 else .14))*w;F.tube('steel',[(k,y,z0+h*.55),(k,y-.03,z0+h*.55),(k,y-.03,z0+h*.55+.14),(k,y,z0+h*.55+.14)],.006,6)
def lift(F,w,h,y):
    """승강기 문: 안으로 들어간 두 짝, 문턱, 위쪽 표시등"""
    a=w/2;F.box('steel',-a-.05,-a,y-.02,y,0,h+.05,'xXy');F.box('steel',a,a+.05,y-.02,y,0,h+.05,'xXy');F.box('steel',-a,a,y-.02,y,h,h+.05,'yzZ');F.box('steel',-a,a,y-.06,y,0,.006,'yZ')
    for s in(-1,1):p,q=sorted((s*.003,s*a));F.quad('msteel',(p,y-.004,.006),(q-p,0,0),(0,0,h-.006),sub=(2,5));F.quad('blackm',(p+.09,y-.006,.95),(q-p-.18,0,0),(0,0,.004))
    F.quad('blackm',(-.003,y-.005,.006),(.006,0,0),(0,0,h-.006));F.box('blackm',-.16,.16,y-.012,y,h+.055,h+.095,'xXyzZ')
def pins(F,w,z0,h):
    """빈 게시판: 고무 자석과 종이 두 장(글자 없음), 세로 이음매"""
    F.quad('mbase',(-.002,-.002,z0),(.004,0,0),(0,0,h),sub=(1,2))
    for x,z,a,b in((-.86,z0+.42,.30,.42),(.52,z0+.52,.42,.30)):
        F.quad('at9',(x,-.004,z),(a,0,0),(0,0,b),uv=A9['note'],sub=(2,2));[pdisc(F,'bluem' if q else 'redm',x+a*q0,z+b-.02,.013,-.008,8) for q,q0 in enumerate((.12,.88))]
def showwin(Q):
    """둥근 진열창: 유리 뒤로 0.85m 깊은 무대에 마네킹을 세운다(깊이·자세·옷 색은 추정). Q: [(왼쪽, 오른쪽, 바깥 방향)]"""
    D=.85;FL=.30;TP=2.40;C=('mnavy','odorange','darkpil','mpink','wooddk','jtan','slate','panelw','j11red','jcounter')
    pt=[(P,o) for P,_,o in Q]+[(Q[-1][1],Q[-1][2])];sm=[]
    for i,(p,o) in enumerate(pt):v=o+(pt[i-1][1] if i else o);sm.append((p,v/np.hypot(*v)))
    if np.hypot(*(Q[0][1]-Q[1][0]))>.01:Q=Q[::-1];pt=[(P,o) for P,_,o in Q]+[(Q[-1][1],Q[-1][2])];sm=[(p,(o+(pt[i-1][1] if i else o))/np.hypot(*(o+(pt[i-1][1] if i else o)))) for i,(p,o) in enumerate(pt)]
    def f4(mat,V,n):B.addfix(mat,V,np.tile(np.array(n,float),(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
    v3=lambda p,z:np.array([*p,z]);run=0.;nxt=.55;k=0
    for (p,a),(q,b) in zip(sm,sm[1:]):
        o=(a+b)/2;P,Q_=p-a*D,q-b*D;e=q-p;L=np.hypot(*e)
        for h in range(4):z0,z1=FL+(TP-FL)*h/4,FL+(TP-FL)*(h+1)/4;f4('slate',[v3(P,z0),v3(Q_,z0),v3(Q_,z1),v3(P,z1)],[*o,0])
        f4('j11red',[v3(p,FL),v3(q,FL),v3(Q_,FL),v3(P,FL)],[0,0,1]);f4('panelw',[v3(p,TP),v3(q,TP),v3(Q_,TP),v3(P,TP)],[0,0,-1])
        f4('kglasst',[v3(p,FL),v3(q,FL),v3(q,TP),v3(p,TP)],[*o,0]);f4('kglasst',[v3(p-a*.01,FL),v3(q-b*.01,FL),v3(q-b*.01,TP),v3(p-a*.01,TP)],[*-o,0])
        for zz,t in((.22,FL),(TP-.05,TP+.01)):f4('msteel',[v3(p+a*.027,zz),v3(q+b*.027,zz),v3(q+b*.027,t),v3(p+a*.027,t)],[*o,0])
        f4('msteel',[v3(p+a*.027,FL),v3(q+b*.027,FL),v3(q-b*.02,FL),v3(p-a*.02,FL)],[0,0,1])
        for t in(.25,.75):c=P+(Q_-P)*t+o*.03;B.tube('mbase',[v3(c,FL),v3(c,TP)],.035,8)                        # 뒤쪽 커튼 주름
        while run+L>=nxt:
            t=(nxt-run)/L;c=p+e*t-o*(.36+.16*(k%2));F=PR.Fr(B,c,o+(e/L)*(.35 if k%3==0 else -.3 if k%3==1 else 0));mannequin(F,0,0,FL,C[(k*3)%10],'trousers' if k%4==3 else C[(k*3+4)%10],k%3==0,k)
            LAMPS.append((*(p+e*t-o*.18),TP-.06,2));B.lathe('blackm',*(p+e*t-o*.18),[(.045,TP-.09),(.045,TP)],12);B.tube('jbrass',[v3(c+e/L*.33-o*.18,FL),v3(c+e/L*.40-o*.12,TP-.02)],.007,6);B.tube('jbrass',[v3(c+e/L*.42-o*.22,FL),v3(c+e/L*.30-o*.15,TP-.02)],.006,6)
            k+=1;nxt+=.86
        run+=L
    for p,a in(sm[0],sm[-1]):                                                             # 양쪽 막이벽
        n=np.array([-a[1],a[0]]);n=n if n@(sm[len(sm)//2][0]-p)>0 else -n;f4('slate',[v3(p,FL),v3(p-a*D,FL),v3(p-a*D,TP),v3(p,TP)],[*n,0])
    print('마네킹',k)
