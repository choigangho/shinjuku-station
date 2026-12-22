# 북쪽 지하철 서쪽 개찰구 층의 평면. 외곽·기둥·계단·개찰구 선은 실내지도 B2(확인).
# 층 높이 차 2.10m는 계산: 두 층 도면에서 계단의 위 끝과 아래 끝이 3.6m 떨어져 있어 12칸 x 0.30m, 13단 x 0.1615m로 봄.
# 천장 높이 2.73m는 사진 네 곳(카메라 높이 1.8m)의 올려본 각도와 내려본 각도의 비로 계산(오차 약 0.1m)
MZ=-2.10;MH=2.73;MC=MZ+MH
_b2=[(c,[np.array(p) for p in ps]) for c,ps in load('Space','B2') if ps]
_big=max((ps for c,ps in _b2 if c=='B019' and ps[0][:,0].min()<-200 and any((abs(ps[0]-np.array([-97.97,231.76])).sum(1)<.1))),key=lambda ps:len(ps[0]))
MBOX=box(-124,228,-50,300.4)
MPAID=next(Polygon(r) for r in _big[1:] if Polygon(r).contains(Point(-82,282)))
_holes=[Polygon(r).buffer(0) for r in _big[1:] if not Polygon(r).contains(Point(-82,282))]
from shapely.affinity import translate
_holes=[translate(q,2.80,-.55) if q.contains(Point(-83.6,264.6)) else q for q in _holes]                # 매점 덩어리: 기둥 네 개로 맞춘 사진 위치에서는 도면보다 2.9m 동쪽
MBLK=unary_union(_holes).buffer(.65,join_style=2).buffer(-.65,join_style=2)                 # 가게 덩어리 사이의 좁은 틈은 막힌 것으로 봄
_free=Polygon(_big[0]).buffer(0).intersection(MBOX)
MFLOOR=max(polys(unary_union([_free,MPAID]).buffer(.05,join_style=2).buffer(-.05,join_style=2).difference(MBLK)),key=lambda q:q.area)
MS=np.array([.19095,.98160]);ME=np.array([MS[1],-MS[0]])            # 통로 방향(북), 그 오른쪽(동)
MD=np.array([.9931,.1172]);MN=np.array([-MD[1],MD[0]])              # 개찰구 앞 동서 통로 방향
MO=np.array([-97.97,231.76]);MO1=np.array([-83.80,229.0]);MRUN=3.60  # 계단 아래 끝 선
MSTAIR=Polygon([MO,MO1,MO1-MS*MRUN,MO-MS*MRUN])
MUPS=Polygon([(-101.75,228.98),(-98.85,228.42),(-97.95,233.0),(-100.85,233.6)])              # 식당가로 오르는 옆 계단(사진: 광장 쪽에서 위로 올라감)
MREG=unary_union([MFLOOR,MSTAIR.buffer(.02,join_style=2)]).buffer(.03,join_style=2).buffer(-.03,join_style=2);MREG=max(polys(MREG),key=lambda q:q.area)
MCUT=unary_union([MREG,MUPS])
MM=('mfloor','mapron','mceil','mceil2');EWL=Polygon([(-140,268.2),(-96.9,268.2),(-93.6,269.6),(-72.0,271.6),(-40,275.5),(-40,310),(-140,310)])   # 동서 통로의 바닥·천장 결이 바뀌는 곳(추정)
def mv(v,mat):
    if mat=='mceil':return np.c_[(v-MO)@ME,(v-MO)@MS]
    if mat=='mfloor':
        p=Point(np.mean(v,0));return np.c_[(v-MO)@MD,(v-MO)@MN] if _ew[0] else np.c_[(v-MO)@ME,(v-MO)@MS]
    return np.c_[(v-MO)@MD,(v-MO)@MN]
_ew=[False]
