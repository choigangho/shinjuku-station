"""메트로 서쪽 통로(plaza)의 북쪽 끝(y 300.4)을 막던 벽을 뺀다. 다시 굽지 않고 저장된 .bin만 고침.
쓰는 법: python3 open_metro.py <plaza가 있는 data 폴더> <저장할 폴더>"""
import json,sys,os,shutil
import numpy as np
src,out=sys.argv[1:3];assert os.path.realpath(src)!=os.path.realpath(out);J=json.load(open(src+'/plaza.json'));b=bytearray(open(src+'/plaza.bin','rb').read())
X0,X1,Z=-117.62+120,-106.40+120,200-300.4                                        # Godot 좌표
def hit(P):return ((np.abs(P[...,2]-Z)<.06)&(P[...,0]>X0)&(P[...,0]<X1)&(P[...,1]<.7)).all(1)      # 세 점이 모두 막음 벽 위에 있는 삼각형
n=0
for s in J['surfaces']:
    v=np.frombuffer(b,'<f4',s['v'][1]//4,s['v'][0]).reshape(-1,3);i=np.frombuffer(b,'<i4',s['i'][1]//4,s['i'][0]).reshape(-1,3).copy();k=hit(v[i])
    if k.any():print(s['name'],int(k.sum()));i[k]=0;b[s['i'][0]:s['i'][0]+s['i'][1]]=i.tobytes();n+=int(k.sum())   # 넓이 0인 삼각형으로 바꿔 파일 모양은 그대로
o,l=J['collision'];c=np.frombuffer(b,'<f4',l//4,o).reshape(-1,3,3).copy();k=hit(c);print('충돌',int(k.sum()));c[k]=c[k][:,:1]+np.array([[0,0,0],[.001,0,0],[0,0,.001]],'f4')-np.array([0,9.,0],'f4');b[o:o+l]=c.tobytes()
os.makedirs(out,exist_ok=True);open(out+'/plaza.bin','wb').write(b);shutil.copy(src+'/plaza.json',out+'/plaza.json');print('뺀 삼각형',n)
