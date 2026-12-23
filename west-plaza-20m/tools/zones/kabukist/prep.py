"""점군에서 땅 높이 ground.npz를 만든다. 한 번만 실행. prep.py <점군 npy(x,y,해발,r,g,b,분류)>. bldg.json은 동쪽 광장 구역의 prep_plateau.py가 만든 목록에서 중심이 y 322 북쪽인 건물만 고른 것"""
import numpy as np,sys,os
from scipy.ndimage import gaussian_filter,distance_transform_edt,median_filter
from scipy.stats import binned_statistic_2d
D=os.path.dirname(os.path.abspath(__file__));P=np.load(sys.argv[1]);z=P[:,2]-32.4;x0,x1,y0,y1=-60,184,292,570
m=(P[:,6]==2)&(z<4.6)&(z>-2.4);h=binned_statistic_2d(P[m,0],P[m,1],z[m],'median',bins=[np.arange(x0,x1+1),np.arange(y0,y1+1)])[0]
c=binned_statistic_2d(P[m,0],P[m,1],z[m],'count',bins=[np.arange(x0,x1+1),np.arange(y0,y1+1)])[0];h[c<5]=np.nan
n=np.isnan(h);f=h[tuple(distance_transform_edt(n,return_distances=False,return_indices=True))];h=np.where(np.abs(h-median_filter(f,15))>.45,np.nan,h);n=np.isnan(h)
w=gaussian_filter((~n).astype(float),2.);s=gaussian_filter(np.where(n,0,h),2.)/np.maximum(w,1e-9);bad=w<.08;i=distance_transform_edt(bad,return_distances=False,return_indices=True);s=gaussian_filter(s[i[0],i[1]],2.)
np.savez_compressed(D+'/ground.npz',h=s.astype('f4'),x0=x0+.5,y0=y0+.5);print(s.min(),s.max())
sys.path.insert(0,D+'/../eastground');from zg_plan import Ground as GE                          # 남쪽 끝 두 줄의 마디는 동쪽 광장 구역의 땅과 같게 맞춤
e=GE(D+'/../eastground/ground.npz');np.savez_compressed(D+'/ground.npz',h=s.astype('f4'),x0=x0+.5,y0=y0+.5,ex=e.X,ey=e.Y,eg=e.g)
