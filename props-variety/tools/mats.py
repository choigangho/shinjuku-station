"""prop_mats_add.json: 새 재질 다섯의 값. albedo와 emit은 실제로 쓰인 그림 부분의 면적 평균(선형값)."""
import numpy as np,json,os,glob
from PIL import Image
Image.MAX_IMAGE_PIXELS=None;H=os.path.dirname(os.path.abspath(__file__))+'/../'
M=dict(prop_pv=('prop_atlas4',0,.30,.04,4.),prop_pvg=('prop_atlas4',0,.80,.05,2.4),prop_pve=('prop_atlas4',1.1,.4,.04,2.5),prop_pw=('prop_atlas5',0,.55,.045,2.8),prop_pwe=('prop_atlas5',1.0,.5,.04,2.5))
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);tx={n:lin(np.asarray(Image.open(H+f'tex/{n}.png').convert('RGB').resize((1024,1024),Image.BOX)).astype('f4')/255) for n in('prop_atlas4','prop_atlas5')};S={}
for f in glob.glob(H+'npz/*.npz'):
    d=np.load(f)
    for k in d.files:
        if k.endswith('/v'):
            m=k[:-2]
            if m not in M:continue          # 차의 칠, 유리, 앞등은 바탕 소품의 prop_mats.json에 이미 있다
            V,U,F=d[k],d[m+'/uv'],d[m+'/f'];a=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2;c=U[F].mean(1);q=(c*1024).astype(int).clip(0,1023);s=S.setdefault(m,[np.zeros(3),0.]);s[0]+=(tx[M[m][0]][q[:,1],q[:,0]]*a[:,None]).sum(0);s[1]+=a.sum()
r=lambda v:[round(float(q),4) for q in v];json.dump({m:dict(tex=M[m][0],tint=[1.,1.,1.],albedo=r(w/a),emission=M[m][1],emit=r(w/a*M[m][1]),gloss=M[m][2],f0=M[m][3],env_blur=M[m][4]) for m,(w,a) in sorted(S.items())},open(H+'prop_mats_add.json','w'),indent=1)
