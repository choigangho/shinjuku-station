"""점군에서 땅 높이 ground.npz를 만든다. 한 번만 실행. prep.py <점군 npy(x,y,해발,r,g,b,분류)...>. 다리 밑과 철길 둑은 양쪽 땅에서 이어 채우고, 서쪽 광장·가부키초 구역과 맞닿는 줄은 그 구역의 높이를 그대로 쓴다"""
import numpy as np,sys,os
from scipy.ndimage import gaussian_filter,median_filter
from scipy.interpolate import griddata,NearestNDInterpolator
from scipy.stats import binned_statistic_2d as BS
D=os.path.dirname(os.path.abspath(__file__));x0,x1,y0,y1=-262,28,250,566;ex,ey=np.arange(x0,x1+1),np.arange(y0,y1+1)
P=np.concatenate([q[(q[:,0]>(-1e9 if i==0 else 9.5))&(q[:,0]>x0)&(q[:,0]<x1)&(q[:,1]>y0)&(q[:,1]<y1)&(q[:,6]==2)] for i,q in enumerate(np.load(p) for p in sys.argv[1:])]);z=P[:,2]-32.4
X,Y=np.meshgrid(ex[:-1]+.5,ey[:-1]+.5,indexing='ij');yy=Y
bank=np.zeros_like(X,bool);W=np.array([(-64,250),(-64,309),(-65.5,322),(-67,335),(-71.5,342),(-74,355),(-77,372),(-80,385),(-83.5,405),(-82,420),(-85,435),(-88,450),(-92,470),(-100,520),(-110,566)]);Ee=np.array([(1,250),(-5,292),(-8,308),(-9,315),(-15,322),(-20,340),(-25,358),(-29,372),(-33,390),(-36,404),(-39.5,413),(-43,430),(-47,447),(-50,468),(-53,500),(-62,566)])
bank=(X>np.interp(Y,W[:,1],W[:,0])-.6)&(X<np.interp(Y,Ee[:,1],Ee[:,0])+.6)
h=BS(P[:,0],P[:,1],z,'median',bins=[ex,ey])[0];c=BS(P[:,0],P[:,1],z,'count',bins=[ex,ey])[0];h[(c<4)|bank]=np.nan
f=NearestNDInterpolator(np.c_[X[~np.isnan(h)],Y[~np.isnan(h)]],h[~np.isnan(h)])(X,Y);low=((np.abs(X+3)<8)&(np.abs(Y-311)<6))|((np.abs(X+67)<7)&(np.abs(Y-316)<12));h=np.where((np.abs(h-median_filter(f,15))>.6)&~low,np.nan,h);k=~np.isnan(h)
f=griddata(np.c_[X[k],Y[k]],h[k],(X,Y),'linear');n=np.isnan(f);f[n]=NearestNDInterpolator(np.c_[X[k],Y[k]],h[k])(X,Y)[n]
s=gaussian_filter(f,1.6);TW,TE=2.22,2.02                                       # 철길 밑 보행 굴의 바닥: 양쪽 어귀 높이를 곧게 이음
t=np.clip((X+66)/59,0,1);m=(np.abs(Y-(311.4+.6*t))<6.5)&(X>-65)&(X<-8.5);s=np.where(m,TW+(TE-TW)*t,s)
sys.path[:0]=[D+'/../westground',D+'/../kabukist'];o=dict(h=s.astype('f4'),x0=x0+.5,y0=y0+.5)
from zg_plan import Ground as GW
w=GW(D+'/../westground/ground.npz');o.update(wx=w.X,wy=w.Y,wg=w.g)
from zkb_plan import Ground as GK,XG,YG
g=GK(D+'/../kabukist/ground.npz',XG,YG);o.update(kx=g.X,ky=g.Y,kg=g.g);np.savez_compressed(D+'/ground.npz',**o)
for n,p in dict(서쪽=(-108,300),건널목=(-119,341),모퉁이=(-114,428),서쪽어귀=(-88,426),다리밑=(-62,426),다리밑북=(-62,440),동쪽어귀=(-38,412),굴서=(-68,312),굴가운데=(-36,312),굴동=(-6,312),굴밖=(2,311),이음=(14,328),이음북=(3.5,440)).items():print(n,p,s[int(p[0]-x0),int(p[1]-y0)].round(2),'서',float(w(*p)).__round__(2),'가',float(g(*p)).__round__(2))
