"""버스터미널 3·4층 안으로 튀어나온 앞면 기둥(u 13, 안쪽 0.9m)과 유리판(u -24)을 앞면 바깥으로 당김. 구워진 z_southgate.bin을 다시 굽지 않고 꼭짓점만 옮김.
쓰는 법: python3 fix_fin.py <game/data>   (road.py에도 같은 고침이 있어, BUS=1로 다시 구우면 필요 없음)"""
import sys,json,math,numpy as np
f=sys.argv[1]+'/z_southgate';M=json.load(open(f+'.json'));b=np.memmap(f+'.bin','u1',mode='r+');a=math.radians(11.87);c,s=math.cos(a),math.sin(a);FV=-70.4;n=0
for S in M['surfaces']:
    if S['name'].split('|')[0] not in('zu_white','zu_glassa'):continue
    o,l=S['v'];v=np.frombuffer(b[o:o+l].tobytes(),'<f4').reshape(-1,3).copy();x=v[:,0]-120-7.4;y=200-v[:,2]+9.4;U=x*c+y*s;V=-x*s+y*c
    if S['name'].startswith('zu_white'):k=(abs(U-13.)<.42)&(V>FV-.95)&(V<FV+.19)&(v[:,1]>16.);to=FV+.2
    else:k=(abs(U+24.)<.02)&(V>FV-1.05)&(V<FV+.29);to=FV+.3
    if k.any():V[k]=to;v[k,0]=(7.4+U*c-V*s+120)[k];v[k,2]=(200-(-9.4+U*s+V*c))[k];b[o:o+l]=np.frombuffer(v.astype('<f4').tobytes(),'u1');n+=int(k.sum())
b.flush();print('옮긴 꼭짓점',n)
