"""서쪽 지상 광장 G2의 콘크리트 벽(x -157.35, y 180~189)이 옛 굽기에서 벽 속으로 잘못 잡혀 까맣다. 광장에서 정면으로 보이므로, 그 벽의 까만 칸만 둘레의 밝기로 메운다.
쓰는 법: python3 fix_g2light.py <data 폴더>. 두 번 돌려도 같다."""
import json,sys,gzip,os
import numpy as np
p=sys.argv[1].rstrip('/')+'/z_westground_G2';j=json.load(open(p+'.json'));l=j['lightmap'];b=bytearray(open(p+'.bin','rb').read());o,n=l['d'];m=np.frombuffer(bytes(b[o:o+n]),'<f2').reshape(l['h'],l['w'],4).astype('f4')
r=(slice(0,30),slice(1114,1146));c=m[r][...,:3].copy();y=c.max(-1);bad=y[:12]<.6*np.median(y[14:])
print('벽 칸',y.size,'메운 칸',bad.sum(),'둘레 밝기',c[12:16].mean((0,1)).round(2))
b0=c[13:19].mean(0)                                                                             # 까만 칸 바로 위의 밝기. 바닥 쪽으로 조금씩 어둡게
for k in range(12):c[k]=b0*(.72+.28*(k+1)/13)
m[r][...,:3]=c;b[o:o+n]=m.astype('<f2').tobytes();open(p+'.bin','wb').write(b)
if os.path.exists(p+'.bin.gz'):open(p+'.bin.gz','wb').write(gzip.compress(bytes(b),6,mtime=0))
