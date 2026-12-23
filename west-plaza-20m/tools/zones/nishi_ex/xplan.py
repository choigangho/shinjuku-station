"""출구 네 곳의 자리와 문턱 높이. 땅 높이는 도쿄도 점군(해발 - 32.4m)이고, 지상 거리 구역(z_ogado)과 같은 4m 칸의 면에서 읽는다"""
import os,json
import numpy as np
C=np.array([-110.,340.]);N=np.array([-.2166,.9763]);E=np.array([.9763,.2166]);D=os.path.dirname(os.path.abspath(__file__));ZB=-7.
KN=json.load(open(D+'/ground_nodes.json'))                                       # 문턱 둘레의 4m 마디 높이 {"i,j": 높이}
def G(x,y):
    """세계 좌표의 땅 높이"""
    a,b=(x+.17)/4,(y-3.83)/4;i,j=int(np.floor(a)),int(np.floor(b));u,v=a-i,b-j;h=lambda p,q:KN[f'{p},{q}'];return h(i,j)*(1-u)*(1-v)+h(i+1,j)*u*(1-v)+h(i,j+1)*(1-u)*v+h(i+1,j+1)*u*v
def g(q):p=C+E*q[0]+N*q[1];return G(*p)-ZB                                      # (u,t) -> 지하 1층 바닥에서 잰 높이
def pt(o,d,x,y):o,d=np.array(o,float),np.array(d,float);return o+np.array([d[1],-d[0]])*x+d*y
un=lambda a,b:(lambda v:v/np.hypot(*v))(np.array([a,b],float))
DE=un(.9957,-.0925)                                                              # 건물과 통로에 직각인 동쪽
# D1: 큰 건물의 지하에서 동쪽으로 두 번, 돌아서 서쪽으로 두 번 오른다(자리는 추정)
A1,A2=(5.6,-9.4),None;L1=12.;X2=7.0;A2=pt(A1,DE,X2,L1);OUT1=2.85;H1=g(pt(A2,-DE,0,L1+OUT1));R1=H1/72
# D2: 건물 안에서 서쪽으로 오른 뒤 남쪽 앞면으로 나감(자리는 추정)
H20=24*.162;DW=un(-.987,.16);L3=14.2;A3=(-21.14+.9871*2.85,24.4-.16*2.85);F2=un(-.93,.36);S2=np.array([F2[1],-F2[0]]);S2=S2 if S2[1]<0 else -S2;O2=np.array([-35.,21.8]);H2=g(O2);R2_=(H2-H20)/44
# D3: 실내지도의 두 줄을 오른 뒤 남쪽으로 꺾어 큰길 모퉁이로 나감
U3=un(.0787,.9969);DOOR3=np.array([5.9,70.5]);H3=g(DOOR3);R3=H3/50;A4=(13.03,80.85);A5=(17.1,77.62);A6=pt(DOOR3,U3,0,6.6)
# D4: 서쪽으로 난 통로 끝에서 세 번 올라 큰길 남쪽 보도로 나감
D4=un(-.9908,.1354);A7=(-24.75,99.05);L4=18.5;H4=g(pt(A7,D4,0,L4));R4=H4/51
if __name__=='__main__':print('높이',[round(float(v),3) for v in(H1,R1,H2,R2_,H3,R3,H4,R4)])
