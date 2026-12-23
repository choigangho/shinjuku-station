"""자리별 빛 배율. 대합실과 3층 안쪽은 사진 평균 밝기에 맞춤, 바깥은 옅게 흐린 낮. 서던테라스 구역과 같은 방식"""
import numpy as np,os
O=np.array([7.4,-9.4]);A=np.radians(11.87);X=np.array([np.cos(A),np.sin(A)]);Y=np.array([-np.sin(A),np.cos(A)]);F4=os.environ.get('FLOOR','4')=='4'
OUT=np.array([1.12,1.12,1.12]);IN=np.array([1.42,1.48,1.62]);ARR=np.array([1.32,1.31,1.28])
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def tone(P,E,c=.78,pv=2.5):
    d=P[...,:2]-O;u=d@X;v=d@Y;mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
    g=np.broadcast_to(OUT,P.shape).astype(float);g=mix(g,IN,ss((u-32.2)/.6)*(v>-145.1)*(v<-74.2)*(u<55)) if F4 else mix(g,ARR,ss((v+146)/3.)*ss((u+58)/2.))
    E=np.asarray(E,float)*g;L=np.maximum(E@np.array([.2126,.7152,.0722]),.02)/pv;return (E*(L**(c-1))[...,None]).astype('f4')
