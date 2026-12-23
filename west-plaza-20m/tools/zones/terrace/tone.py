"""자리별 빛 배율. 실내는 사진(2016-12) 평균 밝기와 색에 맞춤, 바깥은 옅게 흐린 낮. 고슈카이도 구역과 같은 방식"""
import numpy as np
O=np.array([7.4,-9.4]);A=np.radians(11.87);X=np.array([np.cos(A),np.sin(A)]);Y=np.array([-np.sin(A),np.cos(A)])
IN=np.array([.70,.72,.74]);OUT=np.array([1.12,1.12,1.12]);COR=np.array([.91,1.03,1.19])
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def tone(P,E,c=.78,pv=2.5):
    d=P[...,:2]-O;u=d@X;v=d@Y;z=P[...,2];mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
    g=np.broadcast_to(OUT,P.shape).astype(float);i=ss((v+168)/16.)*ss((u+59.5)/3.)*(z<4.88)*(u<69)*(v<-109);g=mix(g,IN,i);g=mix(g,COR,((u>52.3)&(u<69)&(z<4.3))*ss((v+146)/8.))
    E=np.asarray(E,float)*g;L=np.maximum(E@np.array([.2126,.7152,.0722]),.02)/pv;return (E*(L**(c-1))[...,None]).astype('f4')
