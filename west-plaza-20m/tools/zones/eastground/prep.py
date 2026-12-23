"""점군과 PLATEAU 건물에서 이 구역이 쓰는 작은 자료(ground.npz, bldg.json)를 만든다. 한 번만 실행.
prep.py <점군 npy(x,y,해발,r,g,b,분류)> <prep_plateau.py가 만든 lodE.json>"""
import numpy as np,json,sys,os
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.stats import binned_statistic_2d
D=os.path.dirname(os.path.abspath(__file__));P=np.load(sys.argv[1]);z=P[:,2]-32.4
x0,x1,y0,y1=5,140,95,330;m=(P[:,6]==2)&(z>2.)&(z<7.6)
near=np.hypot(P[:,0]-71.2,P[:,1]-266.8)<12.5
for a,b,c,d in((66,83.5,200,248.5),(55.5,63,258,279),(82,96,262,285),(69,81,254,262),(34,45,281,295),(50,61,282,293),(16,28,240,300)):m&=~((P[:,0]>a)&(P[:,0]<b)&(P[:,1]>c)&(P[:,1]<d))      # 높은 주차장, 화단, 공사장은 뺌
m&=~near;h=binned_statistic_2d(P[m,0],P[m,1],z[m],'median',bins=[np.arange(x0,x1+1),np.arange(y0,y1+1)])[0]
n=np.isnan(h);w=gaussian_filter((~n).astype(float),2.2);s=gaussian_filter(np.where(n,0,h),2.2)/np.maximum(w,1e-9);bad=w<.08;i=distance_transform_edt(bad,return_distances=False,return_indices=True);s=gaussian_filter(s[i[0],i[1]],2.)
np.savez_compressed(D+'/ground.npz',h=s.astype('f4'),x0=x0+.5,y0=y0+.5);print(s.min(),s.max())
O=[]
for r in json.load(open(sys.argv[2])):
    b=r['box'];k=r['id'].split('-')[-1];cx,cy=(b[0]+b[3])/2,(b[1]+b[4])/2;d=np.hypot(cx-85,cy-215)
    if k in('1199','416','3448','1787','3492') or d>265 or (d>150 and b[5]<16) or b[5]<8 or cx<28 and cy<330:continue
    if cx<60 and cy>330 and b[5]<14:continue
    O.append(dict(id=k,P=[[t[0],R] for t,R in r['P'] if t in('WallSurface','RoofSurface')]))
json.dump(O,open(D+'/bldg.json','w'),separators=(',',':'));print(len(O),sum(len(o['P']) for o in O))
