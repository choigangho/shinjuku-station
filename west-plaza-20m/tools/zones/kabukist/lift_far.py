"""북쪽 먼 건물(y 560 너머, 걸어서 갈 수 없음)의 벽 가운데 다른 덩어리와 겹치는 꼭짓점이 '벽 속'으로 계산돼 까맣게 나온 것을 밝힌다. 다시 굽지 않는다.
쓰는 법: python3 lift_far.py <game/data 폴더>   (open_ogado.py 뒤에. 여러 번 돌려도 결과가 같다)"""
import sys,json,numpy as np
G=sys.argv[1].rstrip('/')+'/z_kabukist';J=json.load(open(G+'.json'));b=bytearray(open(G+'.bin','rb').read());n=0
for s in J['surfaces']:
    if s['name'][:5]!='zkb_f':continue
    g=lambda k,t,w:np.frombuffer(bytes(b[s[k][0]:sum(s[k])]),t).reshape(-1,w)
    v=g('v','<f4',3);u=g('uv2','<f4',2);c=g('c','u1',4).copy();m=(200-v[:,2]>560)&(u[:,0]<0)&(c[:,:3].max(1)<100)
    if m.any():c[m,:3]=(100,102,106);b[s['c'][0]:sum(s['c'])]=c.tobytes();n+=int(m.sum())
open(G+'.bin','wb').write(b);print('밝힌 꼭짓점',n)
