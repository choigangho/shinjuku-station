"""점군과 PLATEAU 건물에서 이 구역이 쓰는 작은 자료(ground.npz, bldg.json)를 만든다. 한 번만 실행. 좌표는 길에 맞춘 (u 동남동, v 북북동).
prep.py <점군 npy(u,v,z,r,g,b,분류)> <PLATEAU를 읽은 lodE.json> <동쪽 광장 구역이 계속 쓰는 건물 번호 json>"""
import numpy as np,json,sys,os
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.stats import binned_statistic_2d
from shapely.geometry import Polygon
from shapely.ops import unary_union
D=os.path.dirname(os.path.abspath(__file__));Q=np.load(sys.argv[1]);LO=json.load(open(sys.argv[2]));KEEP=set(json.load(open(sys.argv[3]))['keep'])|{'3135'}
def uv(q):q=np.array(q,float);return np.c_[(q[:,0]-240)*.8751-(q[:,1]-220)*.4839,(q[:,0]-240)*.4839+(q[:,1]-220)*.8751,q[:,2]]
F=unary_union([Polygon(uv(R[0])[:,:2]).buffer(0) for b in LO for t,R in b['P'] if t=='GroundSurface' and abs(uv(R[0])[:,1]).min()<60]).buffer(-.3)
from shapely import contains_xy
u,v,z=Q[:,0],Q[:,1],Q[:,2];m=(Q[:,6]==2)&(z>2.5)&(z<6.6)&(abs(v)<56);u,v,z=u[m],v[m],z[m];k=~contains_xy(F,u,v);u,v,z=u[k],v[k],z[k]
x0,x1,y0,y1=-176,232,-56,56;h=binned_statistic_2d(u,v,z,'median',bins=[np.arange(x0,x1+1),np.arange(y0,y1+1)])[0]
n=np.isnan(h);w=gaussian_filter((~n).astype(float),1.);s=gaussian_filter(np.where(n,0,h),1.)/np.maximum(w,1e-9);bad=w<.08;i=distance_transform_edt(bad,return_distances=False,return_indices=True);s=np.where(bad,gaussian_filter(s[i[0],i[1]],3.),s)
np.savez_compressed(D+'/ground.npz',h=s.astype('f4'),x0=x0+.5,y0=y0+.5);print('땅',s.min(),s.max())
FR=set('379 1398 1464 1195 1565 1475 1217 1710 3631 699 2817 1566 1957 613 1317 2771 751 3086 1811 1148 318 2856 1781 3199 3328 739 1541 1583 1263 1087'.split());O=[]
for b in LO:
    k=b['id'].split('-')[-1];x,y=(b['box'][0]+b['box'][3])/2,(b['box'][1]+b['box'][4])/2;c=uv([[x,y,0]])[0];H=b['box'][5]
    if k in KEEP or k=='3235' or (k not in FR and (x<113 or y>=380)):continue
    if k in FR or (-133<c[0]<225 and abs(c[1])<75 and H>9) or (-120<c[0]<470 and H>24 and abs(c[1])<(170 if c[0]<260 else 70)):O.append(dict(id=k,f=k in FR,P=[[t[0],[uv(r).round(2).tolist() for r in R]] for t,R in b['P'] if t in('WallSurface','RoofSurface')]))
json.dump(O,open(D+'/bldg.json','w'),separators=(',',':'));print('건물',len(O),sum(len(o['P']) for o in O),'앞면',sum(o['f'] for o in O))
