"""게이오몰 구역(z_keiomall)의 북쪽 광장 서쪽 끝(x -175)을 막던 셔터를 뺀다. 다시 굽지 않고 저장된 .bin/.json만 고침.
쓰는 법: python3 open_keiomall.py <z_keiomall이 있는 data 폴더> <저장할 폴더>"""
import json,sys,os
import numpy as np
src,out=sys.argv[1:3];J=json.load(open(src+'/z_keiomall.json'));b=bytearray(open(src+'/z_keiomall.bin','rb').read());assert os.path.realpath(src)!=os.path.realpath(out)
X=-175.+120;Z0,Z1=200-150.05,200-134.3                                          # Godot 좌표
def hit(P):                                                                      # 세 점이 모두 막음 면 가까이에 있는 삼각형
    return ((np.abs(P[...,0]-X)<.16)&(P[...,2]>Z0)&(P[...,2]<Z1)).all(1)
n=0
for s in J['surfaces']:
    v=np.frombuffer(b,'<f4',s['v'][1]//4,s['v'][0]).reshape(-1,3);i=np.frombuffer(b,'<i4',s['i'][1]//4,s['i'][0]).reshape(-1,3).copy();k=hit(v[i])
    if k.any():print(s['name'],int(k.sum()));i[k]=0;b[s['i'][0]:s['i'][0]+s['i'][1]]=i.tobytes();n+=int(k.sum())   # 넓이 0인 삼각형으로 바꿔 파일 모양은 그대로
o,l=J['collision'];c=np.frombuffer(b,'<f4',l//4,o).reshape(-1,3,3).copy();k=hit(c);print('충돌',int(k.sum()),c[k].min((0,1)) if k.any() else '',c[k].max((0,1)) if k.any() else '');c[k]=c[k][:,:1]+np.array([[0,0,0],[.001,0,0],[0,0,.001]],'f4')-np.array([0,9.,0],'f4');b[o:o+l]=c.tobytes()
os.makedirs(out,exist_ok=True);open(out+'/z_keiomall.bin','wb').write(b);json.dump(J,open(out+'/z_keiomall.json','w'));print('뺀 삼각형',n)
