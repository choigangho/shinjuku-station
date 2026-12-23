# 승강장의 모양. 공개 지도(OSM)의 승강장 외곽을 동쪽으로 3.4m 옮겨 실내지도와 맞춘 것. 끝선의 굽은 정도와 폭은 여기서 나온다
import numpy as np
from scipy.interpolate import PchipInterpolator as PC
TS,TN=23.6,161.0
_W=PC([14,23.4,37.7,56.3,95.,128.,160.6,172],[-9.5,-8.8,-7.9,-6.5,-4.65,-3.85,-3.3,-3.2]);_E=PC([14,22.5,36.9,55.4,75.,95.1,115.,138.,161.2,172],[-4.2,-2.7,-.1,2.5,5.2,7.0,7.15,6.4,4.9,4.1])
fW=lambda t:float(_W(t));fE=lambda t:float(_E(t));mid=lambda t:(fW(t)+fE(t))/2
class Edge:
    """승강장 끝선. s는 남쪽 끝에서 잰 길이, x는 끝선에서 선로 쪽으로 나간 거리"""
    def __init__(e,f,side):
        e.side=side;T=np.linspace(15,171,1561);U=np.array([f(t) for t in T]);k=np.ones(61)/61;U=np.convolve(np.pad(U,30,mode='edge'),k,'valid');d=np.hypot(np.diff(U),np.diff(T));S=np.r_[0,np.cumsum(d)];S-=np.interp(TS,T,S);e.S,e.U,e.T=S,U,T;e.L=float(np.interp(TN,T,S))
    def c(e,s):return np.array([np.interp(s,e.S,e.U),np.interp(s,e.S,e.T)])
    def d(e,s):v=e.c(s+.6)-e.c(s-.6);return v/np.hypot(*v)                          # 북쪽 방향
    def n(e,s):v=e.d(s);return np.array([v[1],-v[0]])*e.side                            # 선로 쪽 방향
    def p(e,s,x):return e.c(s)+e.n(s)*x
    def at(e,t):return float(np.interp(t,e.T,e.S))
EW,EE=Edge(_W,-1),Edge(_E,1)
# 막힌 덩어리: (입구 t, 오르는 방향, 반폭). 가운데 선은 두 끝선의 가운데
BANK=dict(A=(52.5,1,2.2),B=(88.5,-1,2.2),C=(125.5,-1,2.6));DEP=13.6;TOPY=11.6                  # 덩어리 길이, 계단이 끝나고 위층이 시작되는 곳
def bank(k):
    t,s,hw=BANK[k];a=np.array([mid(t),t]);b=np.array([mid(t+s*DEP),t+s*DEP]);d=(b-a)/np.hypot(*(b-a));return a,d,hw
ELV=(98.6,104.2,1.7)                                                         # 엘리베이터 덩어리
