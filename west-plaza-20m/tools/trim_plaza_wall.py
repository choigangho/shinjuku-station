"""JR 북쪽 통로 서쪽의 벽(지도 x -56, y 168~236)이 천장(3.8m)보다 1.2m 높아 지상 승강장 선로 위로 까맣게 솟는다. 벽 윗부분만 3.8m로 낮춘다. 다시 굽지 않는다.
쓰는 법: python3 tools/trim_plaza_wall.py <game/data 폴더>   여러 번 돌려도 결과가 같다. 충돌면은 건드리지 않는다"""
import sys,json,numpy as np
D=sys.argv[1].rstrip('/');T=3.8;b=bytearray(open(D+'/plaza.bin','rb').read());N=0
for s in json.load(open(D+'/plaza.json'))['surfaces']:
    if s['name'] not in('white','mbase'):continue
    A={k:np.frombuffer(bytes(b[s[k][0]:sum(s[k])]),'<f4').reshape(s['n'],-1).copy() for k in('v','uv','uv2')};v=A['v']
    w=(abs(v[:,0]-64)<.06)&(v[:,2]<32.1)&(v[:,2]>-36.1);top=np.where(w&(v[:,1]>T+.01))[0];low=np.where(w&(v[:,1]<T-.01))[0]
    F=np.frombuffer(bytes(b[s['i'][0]:sum(s['i'])]),'<u4').reshape(-1,3);nb={}
    for f in F[np.isin(F,top).any(1)]:
        for i in f:nb.setdefault(int(i),set()).update(map(int,f))
    old=v.copy();new={}
    for i in top:                                                          # 같은 판의 바로 아래 꼭짓점과 이어 무늬와 빛을 비례로 옮김
        c=[j for j in nb.get(int(i),()) if abs(old[j,2]-old[i,2])<.02 and old[j,1]<T-.0]
        t=(T-old[c[0],1])/(old[i,1]-old[c[0],1]) if c else None
        if c:new[i]={k:A[k][c[0]]+(A[k][i]-A[k][c[0]])*max(t,0) for k in('uv','uv2')}
    for i in top:
        v[i,1]=T
        for k,q in new.get(i,{}).items():A[k][i]=q
    N+=len(top)
    for k in A:b[s[k][0]:sum(s[k])]=A[k].astype('<f4').tobytes()
open(D+'/plaza.bin','wb').write(b);print('낮춘 꼭짓점',N)
