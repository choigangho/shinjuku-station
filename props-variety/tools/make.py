"""소품을 만들어 npz로 저장. python3 make.py [이름 ...]"""
import sys,json,csv,zlib,glob,importlib
from pv import *
for m in('alley1','alley2','alley3','plaza1','street1','jr1','alley4','cars1','street2'):
    if os.path.exists(os.path.dirname(os.path.abspath(__file__))+f'/{m}.py'):importlib.import_module(m)
def build(k):
    p=Q(zlib.crc32(k.encode()));p.sub=k[:3] not in('pv_','pl_');PROPS[k]['fn'](p);return p.out()
def check(k,d):
    e=[]
    for q in d:
        if not q.endswith('/v'):continue
        m=q[:-2];V,N,U,F=d[q],d[m+'/n'],d[m+'/uv'],d[m+'/f']
        if m not in('prop_pv','prop_pvg','prop_pve','prop_pw','prop_pwe','prop_carglass','prop_headlamp','prop_paint_white','prop_paint_black','prop_gate'):e.append('재질 '+m)
        if not all(np.isfinite(a).all() for a in(V,N,U)):e.append('NaN')
        if (np.linalg.norm(N,axis=1)<.5).any():e.append('빈 법선')
        g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);b=int(((g*N[F].mean(1)).sum(1)<0).sum())
        if b:e.append(f'뒤집힘 {b}')
        if m[:7] in('prop_pv','prop_pw') and (U.min()<0 or U.max()>1):e.append('그림 밖')
    return e
if __name__=='__main__':
    O=H+'npz/';only=sys.argv[1:];man={}
    for k,q in PROPS.items():
        if only and k not in only:continue
        d=build(k);np.savez_compressed(O+k+'.npz',**d);V=np.concatenate([d[a] for a in d if a.endswith('/v')]);t=sum(len(d[a]) for a in d if a.endswith('/f'));lo,hi=V.min(0),V.max(0);e=check(k,d)
        if q['kind']=='floor' and(lo[2]<-.012 or lo[2]>.02):e.append(f'바닥 {lo[2]:.3f}')
        if q['kind']=='wall' and hi[1]>.03:e.append(f'벽 속 {hi[1]:.3f}')
        man[k]=dict(kind=q['kind'],kin=q['kin'],note=q['note'],basis=q['basis'],tris=int(t),min=np.round(lo,3).tolist(),max=np.round(hi,3).tolist(),mats=sorted({a[:-2] for a in d if a.endswith('/v')}));print(f'{k:20s}{q["kin"]:8s}{t:7d}',np.round(hi-lo,2),*e,flush=True)
    if not only:json.dump(man,open(H+'props_add.json','w'),ensure_ascii=False,indent=1);print(len(man),'종',sum(q['tris'] for q in man.values()))
