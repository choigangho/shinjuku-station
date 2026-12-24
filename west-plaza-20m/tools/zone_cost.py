"""구역마다 무게와, 걷는 자리마다 올라가고 그려지는 양을 표로 낸다. 쓰는 법: zone_cost.py <game> [구역 ...]
stream.py를 돌린 뒤에 쓴다. 가림(오클루전)으로 더 빠지는 몫은 넣지 않은 값이라 실제로 그리는 양은 이보다 적다."""
import json,os,sys
import numpy as np
G=sys.argv[1].rstrip('/')+'/';S=G+'stream/';p=json.load(open(S+'pvs.json'));U=p['units'];CK=[tuple(k) for k in p['ck']];ix={k:i for i,k in enumerate(CK)}
T=np.zeros(len(CK));N=np.zeros(len(CK));Z={}
lib=json.load(open(G+'stream/inst/inst_lib.json'))['meshes'] if os.path.exists(G+'stream/inst/inst_lib.json') else []
for a,n in enumerate(U):
    h=json.load(open(S+n+'.json'));t=0
    for c in h['chunks']:
        t+=c['t'];i=ix.get((a,*c['k']))
        if i is not None:T[i]+=c['t'];N[i]+=1
    q=sum(e['count']*lib[e['mesh']]['i'][1]/12 for e in h['inst']['list']) if h.get('inst') else 0
    Z[n]=[t+q,len(h['chunks']),os.path.getsize(S+n+'.bin')/2**20,os.path.getsize(S+n+'.lm')/2**20 if os.path.exists(S+n+'.lm') else 0,len({c['m'] for c in h['chunks']})]
mb=np.array([Z[n][2]+Z[n][3] for n in U]);zt=np.array([Z[n][0] for n in U]);R=[];K=list(p['cells'])
for k in K:
    u=[e[0] for e in p['cells'][k]];d=p['draw'][k];R.append([len(u),zt[u].sum(),mb[u].sum(),T[d].sum(),N[d].sum()])
R=np.array(R)
print(f"{'구역':16}{'삼각형':>10}{'덩어리':>7}{'모형MB':>8}{'빛MB':>6}{'재질':>5}")
for n in (sys.argv[2:] or sorted(U,key=lambda n:-Z[n][0])):t,c,m,l,k=Z[n];print(f'{n:16}{t:10.0f}{c:7d}{m:8.1f}{l:6.1f}{k:5d}')
print(f'\n걷는 자리 {len(K)}칸     보통      열에 하나       최대   (최대인 자리: 실제 높이, x,y,z m)')
for i,t in enumerate(['올려 둔 구역','올려 둔 삼각형','올려 둔 모형+빛 MB','그릴 삼각형','그릴 덩어리']):
    v=R[:,i];w=np.array(K[int(v.argmax())].split(','),int)*p['cell'];print(f'{t:14}{np.median(v):12.0f}{np.percentile(v,90):12.0f}{v.max():12.0f}   {w[0]:.0f},{w[1]:.0f},{w[2]:.0f}')
