# 이은 자리와 모서리의 틈 메우기: 걷는 길의 눈높이에서 광선을 쏘아 바깥이 보인 자리만 막는다. 크기는 옆 면에 맞춘 것(새 치수 없음)
def dw(m,p,q,z0,z1,res=.12):
    p,q=np.array(p,float),np.array(q,float);d=q-p;k=np.array([d[1],-d[0]])/np.hypot(*d)*.004
    B.quad(m,(*(p+k),z0),(*d,0),(0,0,z1-z0),res);B.quad(m,(*(q-k),z0),(*(-d),0),(0,0,z1-z0),res)
# 백화점 쪽 홀과 만나는 선: 7차 모형의 끝이 비스듬해서(x -149.55~-149.15) 남쪽에 세모난 틈이 남는다
_a,_b,_c=(CRX-.02,45.4),(CRX-.02,41.95),(-149.13,41.95)
_w,_l=_c[0]-_b[0],_a[1]-_b[1];B.quad('zk_brownn',(*_b,ZN-.002),(_w,0,0),(0,_l,0),.08,1.6);B.quad('zk_ceil',(_b[0],_a[1],ZN+CH+.002),(_w,0,0),(0,-_l,0),.08,1.6)      # 겹치는 쪽은 옆 구역의 바닥·천장에 가려진다
dw('zk_tile',(CRX-.05,41.985),(-149.12,42.01),ZN-.02,ZN+CH+.02);dw('zk_tile',(CRX-.25,47.70),(-149.30,47.76),ZN-.02,ZN+CH+.02)
# 남쪽 홀과 상가가 만나는 선: 천장 높이 3cm 차이, 북서쪽 모서리의 세로 틈
for _p,_q in zip(LS,LS[1:]):dw('panelw',_p,_q,ZS_+CHH-.004,ZS_+CH+.004)
dw('panelw',(-163.74,-86.80),(-163.55,-87.62),ZS_+CHH-.004,ZS_+CH+.004)
dw('zk_tile',(-163.247,-86.536),(-163.143,-86.476),ZS_-.05,ZS_+CH+.02)
dw('zk_tile',(-163.33,-86.85),(-163.205,-86.47),ZS_-.05,ZS_+CH+.02);dw('zk_tile',(-163.30,-86.567),(-163.10,-86.451),ZS_-.05,ZS_+CH+.02)
# 바닥이 꺾이는 곳을 지나는 벽: 꼭대기가 곧아서 천장과 벌어진 틈
for nm,p,q in WSEG:
    if nm!='mall':continue
    ta,tb=ut(p)[1],ut(q)[1];ks=sorted((v-ta)/(tb-ta) for v in(-43.,-9.) if min(ta,tb)+.05<v<max(ta,tb)-.05) if abs(tb-ta)>.2 else []
    if ks:
        k=[0.,*ks,1.];d=(q-p)/np.hypot(*(q-p));n=np.array([d[1],-d[0]])*.002
        for a,b in zip(k,k[1:]):wq('zk_tile',p+(q-p)*a+n,p+(q-p)*b+n,CH-.30,CH+.02,uvm=1.6)
