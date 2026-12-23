"""자리별 빛 배율. 실내는 사진(2016-12) 평균 밝기와 색에 맞춤, 바깥은 옅게 흐린 낮"""
import numpy as np
O=np.array([7.4,-9.4]);A=np.radians(11.87);X=np.array([np.cos(A),np.sin(A)]);Y=np.array([-np.sin(A),np.cos(A)])
IN=np.array([.52,.59,.68]);HALL=np.array([.46,.49,.52]);SHAFT=np.array([.60,.64,.68]);OUT=np.array([1.12,1.12,1.12]);CAN=np.array([.92,.92,.94])
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def tone(P,E,c=.78,pv=2.5):
    d=P[...,:2]-O;u=d@X;v=d@Y;z=P[...,2];mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
    g=np.broadcast_to(OUT,P.shape).astype(float);can=ss((-69.5-v)/2.5)*(z<4.8);g=mix(g,CAN,can)
    east=(u>53.4)&(u<67.9)&(z<4.3);g=mix(g,IN*1.75,np.where(east,ss((-75.-v)/8.),0.))
    ins=(u>-57.4)&(u<53.7)&(z<4.8)&(v>-142);g=mix(g,HALL,np.where(ins,ss((-77.6-v)/3.),0.));g=mix(g,IN,np.where(ins,ss((-87.-v)/4.),0.));g=mix(g,SHAFT,((z<-1.9)&(z>-7.4)&(u>-57.4)&(u<53.7)&(v<-70)|(z<-.2)&(v<-79)&(u<53.7)).astype(float))
    E=np.asarray(E,float)*g;L=np.maximum(E@np.array([.2126,.7152,.0722]),.02)/pv;return (E*(L**(c-1))[...,None]).astype('f4')
