"""점군과 PLATEAU 건물에서 이 구역이 쓰는 작은 자료(ground.npz, bldg.json)를 만든다. 한 번만 실행.
prep.py <점군 npy(x,y,해발,r,g,b,분류)> <prep_plateau.py가 만든 lod2.json>"""
import numpy as np,json,sys,os
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.stats import binned_statistic_2d
D=os.path.dirname(os.path.abspath(__file__));P=np.load(sys.argv[1]);z=P[:,2]-32.4
x0,x1,y0,y1=-215,-100,125,300;m=(P[:,6]==2)&(z>5.8)&(z<8.2)
for a,b,c,d in((-152,-136.5,164,212),(-192,-130,261,279),(-119,-111,125,157),(-119.5,-106,240,300)):m&=~((P[:,0]>a)&(P[:,0]<b)&(P[:,1]>c)&(P[:,1]<d))          # 화단, 계단 거리, 육교는 뺌
h=binned_statistic_2d(P[m,0],P[m,1],z[m],'median',bins=[np.arange(x0,x1+1),np.arange(y0,y1+1)])[0]
n=np.isnan(h);w=gaussian_filter((~n).astype(float),2.2);s=gaussian_filter(np.where(n,0,h),2.2)/np.maximum(w,1e-9);bad=w<.08;i=distance_transform_edt(bad,return_distances=False,return_indices=True);s=gaussian_filter(s[i[0],i[1]],1.5)
np.savez_compressed(D+'/ground.npz',h=s.astype('f4'),x0=x0+.5,y0=y0+.5);print(s.min(),s.max())
O=[]
for r in json.load(open(sys.argv[2])):
    b=r['box'];hero=r['id'][11:].replace('bldg-','') if 0 else r['id'].split('-')[-1];cx,cy=(b[0]+b[3])/2,(b[1]+b[4])/2
    if hero not in('2725','1843','1280') and (np.hypot(cx+130,cy-205)>330 or b[5]<14 or (b[3]>-104 and b[1]<300)):continue
    O.append(dict(id=hero,P=[[t[0],R] for t,R in r['P'] if t in('WallSurface','RoofSurface')]))
json.dump(O,open(D+'/bldg.json','w'),separators=(',',':'));print(len(O),sum(len(o['P']) for o in O))
