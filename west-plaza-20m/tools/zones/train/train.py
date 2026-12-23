"""서 있는 열차 한 편성. 구역 폴더(tr12 등)의 zone.py가 부른다. zone.json의 train에 선로, 자리, 색을 적는다.
주변 승강장은 이미 저장된 구역 파일(game/data)을 읽어 빛 계산에만 쓴다(재질 이름 뒤의 |99는 저장되지 않는다)."""
import json,os,importlib,numpy as np
from scipy.interpolate import CubicSpline
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
TD=os.path.join(ZDIR,'../train');sys.path.insert(0,TD);import car as CAR
TR=ZJ['train'];STY=json.load(open(TD+'/styles.json'));ST=STY[TR['style']];AT_=json.load(open(TD+('/atlas2.json' if 'body' in ST else '/atlas.json')))
BD=CAR.shape(ST);PT=BD['pitch'];HW=BD['width']/2+.015;PLAT=None
if 'path' in TR:                                                             # paths.json의 선로 가운데 선. s가 늘어나는 쪽이 heading N
    pj=json.load(open(TD+'/paths.json'))[TR['path']];Q=np.array(pj['pts']);ss=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];cx_,cy_=CubicSpline(ss,Q[:,0]),CubicSpline(ss,Q[:,1])
    P_=lambda s:np.array([float(cx_(s)),float(cy_(s))]);ZR=float(pj['rail_z']);PLAT=pj['platform_z']-ZR
    MID=TR['mid'] if 'mid' in TR else [np.mean(pj['door_u'][i*len(BD['doors']):(i+1)*len(BD['doors'])]) for i in range(TR['cars'])] if 'door_u' in pj else [pj['start']+PT*(i+.5) for i in range(TR['cars'])]
else:
    t_=[json.load(open(os.path.join(ZDIR,'..',f))) for f in TR['tracks']];YS=np.arange(TR['y'][0]-30.,TR['y'][0]+TR['cars']*20.+30.,1.)
    def X_(y):
        for t in t_:
            if t['y'][0]-.01<=y<=t['y'][-1]+.01:return float(CubicSpline(t['y'],t[str(TR['track'])])(y))
        raise ValueError(y)
    ZR=float(TR['rail_z']);fx=CubicSpline(YS,[X_(y) for y in YS]);S_=np.r_[0,np.cumsum(np.hypot(np.diff(fx(YS)),np.diff(YS)))];ys_=CubicSpline(S_,YS);s0=float(np.interp(TR['y'][0],YS,S_))
    P_=lambda s:np.array([float(fx(ys_(s))),float(ys_(s))]);MID=[s0+20.*i+10. for i in range(TR['cars'])]
S0,S1=MID[0]-PT/2,MID[-1]+PT/2
n=TR['cars'];HULL=[];cache={};FLOORS=[]
for i in range(n):
    c=MID[i];a,b=P_(c-BD['bogie']),P_(c+BD['bogie']);d=(b-a)/np.linalg.norm(b-a);m=(a+b)/2;l=np.array([-d[1],d[0]])
    first,last=i==0,i==n-1;flip=first;north=TR['heading']=='N'                # 남쪽 끝 차는 뒤집어 운전실이 남쪽을 본다
    no=(i+1) if TR.get('no_from','S')=='S' else n-i
    side=TR.get('open',0)*(-1 if flip else 1)                                   # open: 1 서쪽 문, -1 동쪽 문, 0 모두 닫힘
    C,LL=CAR.car(ST,TR['style'],AT_,no,cab=first or last,panto=i%4==2 and not(first or last),openy=(side,) if side else (),light='zy_head' if last==north else 'zy_tail')
    G,tq=CAR.fit(C.done(),ST,PLAT);LL=[tq(q) for q in LL];dd=-d if flip else d;ll=-l if flip else l;R=np.array([[dd[0],ll[0],0],[dd[1],ll[1],0],[0,0,1.]]);T=np.array([m[0],m[1],ZR])
    for k,g in G.items():B.add(k,g['v']@R.T+T,g['n']@R.T,g['uv'],None,g['f'])
    for q in LL:
        w=R@np.array(q)+T;LAMPS.append((float(w[0]),float(w[1]),float(w[2]),TR.get('lamp',8)))
    hl=PT/2-.1;h=[m+d*u+l*v for u,v in((-hl,-HW),(hl,-HW),(hl,HW),(-hl,HW))];HULL.append(Polygon(h))
    for p,q in zip(h,h[1:]+h[:1]):p0,q0=np.r_[p,ZR],np.r_[q,ZR];z=np.array([0,0,3.7]);B.col.append(np.array([[p0,q0,q0+z],[p0,q0+z,p0+z]]))
    for v in(-1.25,-.95,-.5,0.,.5,.95,1.25):                                   # 속이 빈 상자 안에 설 수 없게 가르는 면
        p0,q0=np.r_[m-d*hl+l*v,ZR],np.r_[m+d*hl+l*v,ZR];z=np.array([0,0,3.7]);B.col.append(np.array([[p0,q0,q0+z],[p0,q0+z,p0+z]]))
    SOLIDZ.append(np.array(h))
OUTZ=unary_union([h.buffer(.15 if 'body' not in ST else .6) for h in HULL]).buffer(0 if 'body' not in ST else -.45);OUTZ=Polygon(OUTZ.exterior);RAISEDZ.append((ZR,False,OUTZ))
# 주변(빛 계산에만)
line=LineString([P_(s) for s in np.arange(S0-14,S1+14.1,5.)]);x0,y0,x1,y1=line.buffer(9).bounds;GD=os.path.join(ZDIR,'../../../game/data/');B.part=99;ntr=0;import shapely
for z in TR['around']:
    J=json.load(open(GD+z+'.json'));raw=np.memmap(GD+z+'.bin','u1','r');cut=lambda a,t:np.frombuffer(raw[a[0]:a[0]+a[1]].tobytes(),t)
    for s in J['surfaces']:
        v=cut(s['v'],'<f4').reshape(-1,3);v=np.c_[v[:,0]-120,200-v[:,2],v[:,1]];f=cut(s['i'],'<i4').reshape(-1,3)[:,::-1];c=v[f].mean(1);lo,hi=v[f].min(1),v[f].max(1)
        k=(hi[:,0]>x0)&(lo[:,0]<x1)&(hi[:,1]>y0)&(lo[:,1]<y1);k[k]=shapely.distance(line,shapely.points(np.clip(c[k][:,:2],lo[k][:,:2],hi[k][:,:2])))<9
        if not k.any():continue
        f=f[k];u,inv=np.unique(f,return_inverse=True);nm=cut(s['nm'],'<f4').reshape(-1,3)[u];nm=np.c_[nm[:,0],-nm[:,2],nm[:,1]];B.add(s['name'],v[u],nm,np.zeros((len(u),2)),None,inv.reshape(-1,3));ntr+=len(f)
    for a,b,c in(J['lamps'] if 'lamps' in J else json.load(open(GD+'plaza.json'))['lamps']):
        p=(a-120,200-c)
        if x0<p[0]<x1 and y0<p[1]<y1 and line.distance(shapely.points(p))<10 and abs(b-ZR-3)<4:LAMPS.append((float(p[0]),float(p[1]),float(b),3))
w,l=x1-x0+300,y1-y0+300;sk=lambda *a:B.quad('sky',*a)
sk((x0-150,y1+150,75),(w,0,0),(0,-l,0));sk((x0-150,y0-150,-5),(0,l,0),(0,0,80));sk((x1+150,y1+150,-5),(0,-l,0),(0,0,80));sk((x1+150,y0-150,-5),(-w,0,0),(0,0,80));sk((x0-150,y1+150,-5),(w,0,0),(0,0,80))
B.part=0;B.quad('zy_under',(*P_(S0+5),ZR+.02),(.4,0,0),(0,.4,0),res=.1)      # bake.py는 라이트맵 조각이 하나는 있어야 돈다
B.part=99;B.quad('zy_under',(x0-150,y0-150,ZR-.3),(w,0,0),(0,l,0),sub=(8,12));B.part=0
print('열차',TR.get('track',TR.get('path')),n,'량, 시작 끝',P_(S0).round(2),'나중 끝',P_(S1).round(2),'주변 삼각형',ntr,'조명',len(LAMPS))
