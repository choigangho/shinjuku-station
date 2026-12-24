"""서쪽 지상 광장 G2의 콘크리트 벽(x -157.35, y 180~189)이 옛 굽기에서 벽 속으로 잘못 잡혀 까맣다. 광장에서 정면으로 보이므로, 그 벽의 까만 칸만 둘레의 밝기로 메운다.
그리고 택시 승차장을 둘러싼 벽과 길(x -205~-152, y 172~250, 땅에서 5.5m까지)을 낮 바깥답게 4배 밝힌다 [추정].
쓰는 법: python3 fix_g2light.py <data 폴더>. 두 번 돌려도 같다(한 번 밝힌 파일에는 표시 yard를 남긴다)."""
import json,sys,gzip,os
import numpy as np
p=sys.argv[1].rstrip('/')+'/z_westground_G2';j=json.load(open(p+'.json'));l=j['lightmap'];b=bytearray(open(p+'.bin','rb').read());o,n=l['d'];m=np.frombuffer(bytes(b[o:o+n]),'<f2').reshape(l['h'],l['w'],4).astype('f4').copy()
r=(slice(0,30),slice(1114,1146));c=m[r][...,:3].copy();y=c.max(-1);bad=y[:12]<.6*np.median(y[14:])
print('벽 칸',y.size,'메운 칸',bad.sum(),'둘레 밝기',c[12:16].mean((0,1)).round(2))
b0=c[13:19].mean(0)                                                                             # 까만 칸 바로 위의 밝기. 바닥 쪽으로 조금씩 어둡게
for k in range(12):c[k]=b0*(.72+.28*(k+1)/13)
m[r][...,:3]=c
def gain(x,y,z):                                                                                 # 가운데 4배, 가장자리 6m에서 1배로
    d=np.minimum(np.minimum((x+211)/6,(-149-x)/6),np.minimum((y-166)/6,(256-y)/6));return 1+3.0*np.clip(d,0,1)*np.clip((7.5-z)/2,0,1)
if 'yard' not in j:
    k=np.ones(m.shape[:2],'f4');ga=lambda a,t,w:np.frombuffer(bytes(b[a[0]:a[0]+a[1]]),t).reshape(-1,w)
    for s in j['surfaces']:
        if not s['i'][1]:continue
        v=ga(s['v'],'<f4',3);v=np.c_[v[:,0]-120,200-v[:,2],v[:,1]];g=gain(*v.T);u=ga(s['uv2'],'<f4',2)*(l['w'],l['h']);c=ga(s['c'],'u1',4).copy()
        c[:,:3]=np.clip(np.round(c[:,:3]*np.sqrt(g)[:,None]),0,255);a=s['c'];b[a[0]:a[0]+a[1]]=c.tobytes()
        for f in ga(s['i'],'<i4',3):
            if u[f,0].min()<0:continue
            q=v[f];lo,hi=q.min(0),q.max(0)
            if hi[0]<-211 or lo[0]>-149 or hi[1]<166 or lo[1]>256 or lo[2]>7.5:continue
            t=u[f];A=np.c_[t,np.ones(3)]
            if abs(np.linalg.det(A))<1e-6:continue
            C=np.linalg.solve(A,q);x0,y0=np.maximum(np.floor(t.min(0)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(t.max(0)).astype(int)+2,(l['w'],l['h']));X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
            P=np.stack([X,Y,np.ones_like(X)],-1)@C;I=np.stack([X,Y,np.ones_like(X)],-1)@np.linalg.inv(A);w=(I>-.15).all(-1)&(k[y0:y1,x0:x1]==1);k[y0:y1,x0:x1][w]=gain(P[...,0],P[...,1],P[...,2])[w]
    m[...,:3]*=k[...,None];j['yard']=1;json.dump(j,open(p+'.json','w'));print('밝힌 칸',int((k>1.01).sum()))
b[o:o+n]=m.astype('<f2').tobytes();open(p+'.bin','wb').write(b)
if os.path.exists(p+'.bin.gz'):open(p+'.bin.gz','wb').write(gzip.compress(bytes(b),6,mtime=0))
