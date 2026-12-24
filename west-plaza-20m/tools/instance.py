"""반복되는 모양을 한 번만 두고 자리와 구운 빛만 남긴다(인스턴싱).
python3 instance.py <읽을 game/data> <쓸 폴더> [소품 npz 폴더]
tools/stream.py가 알아서 부른다(결과는 game/stream/inst/). 원본은 고치지 않는다.
쓰는 것: inst_lib.bin/.json(모양), 반복을 뺀 구역 .bin/.json(json에 inst), lift.json(split의 세모 번호를 다시 맞춤)
찾는 차례: 1) 소품 npz와 UV가 똑같은 묶음 2) 같은 재질에서 되풀이되는 묶음(열차의 의자, 손잡이, 등, 점자 블록 …)
자리는 모두 수직축 회전 + 이동이고, 모든 정점이 TOL 안에서 겹칠 때만 바꾼다. 라이트맵을 쓰는 면은 그대로 둔다."""
import json,os,re,sys,glob,time
import numpy as np
from collections import defaultdict
TOL=6e-5;NTOL=.004;UTOL=1e-3      # 정점(m), 법선, UV의 허용 오차
MIN_TRI=100                       # 되풀이 묶음 하나의 최소 삼각형
CELL=24.                          # 불러오는 칸(world.gd의 PlazaWorld.CELL과 같게)
MIN_CELL,MIN_FEW=(int(x) for x in os.environ.get('MIN','1500,4000').split(','))        # 칸 하나에서 빠지는 삼각형이 이만큼은 되어야 바꾼다(뒤의 것은 칸에 3개 미만일 때). MultiMesh가 칸마다 하나라 그리기 호출이 하나 는다
SRC,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
NPZ=(sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../props/npz')).rstrip('/')+'/'
os.makedirs(OUT,exist_ok=True)
_w=os.path.join(SRC,'../world.gd');_x=json.load(open(SRC+'mats.json'))
SKIP={'kglasst'}|{k for k,v in _x.items() if 'planar' in v}|(set(re.findall(r'^\t"(\w+)":\["\w*",Color\([^)]*\)(?:,[\d.]+){4},[12],',open(_w).read(),re.M)) if os.path.exists(_w) else set())      # 이 셰이더를 쓰지 않는 유리와, 거울을 켜고 끄는 바닥·천장
def cell(zone,xf):
    """칸 번호. 층은 zone.levels를 낮은 순으로 놓고 높이 >= 바닥-0.5인 마지막"""
    lv=sorted((zone or {}).get('levels') or [0.]);return int(xf[0]//CELL),int(xf[2]//CELL),max(0,sum(xf[1]>=l-.5 for l in lv)-1)
gv=lambda v:np.stack([v[:,0],v[:,2],-v[:,1]],-1)          # 지도(z 위) -> Godot(y 위)

def fit(pv,pn,qv,qn):
    """수직축 회전 a와 이동 t: q = R(a)p + t. 맞지 않으면 None"""
    cp,cq=pv.mean(0),qv.mean(0);A=pv-cp;B=qv-cq
    s=(A[:,2]*B[:,0]-A[:,0]*B[:,2]).sum()+(pn[:,2]*qn[:,0]-pn[:,0]*qn[:,2]).sum()*.1
    c=(A[:,0]*B[:,0]+A[:,2]*B[:,2]).sum()+(pn[:,0]*qn[:,0]+pn[:,2]*qn[:,2]).sum()*.1
    a=np.arctan2(s,c);ca,sa=np.cos(a),np.sin(a);R=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])
    if abs(A@R.T-B).max()>TOL or abs(pn@R.T-qn).max()>NTOL:return None
    t=cq-R@cp;return t[0],t[1],t[2],a

class Surf:
    def __init__(s,zone,k,man,buf):
        s.zone,s.k,s.d,s.name=zone,k,man,man['name'];g=lambda a,t,w:np.frombuffer(buf[a[0]:a[0]+a[1]],t).reshape(-1,w)
        s.v,s.nm,s.uv,s.uv2,s.c,s.f=g(man['v'],'<f4',3),g(man['nm'],'<f4',3),g(man['uv'],'<f4',2),g(man['uv2'],'<f4',2),g(man['c'],'u1',4),g(man['i'],'<i4',3)
        lo,hi=s.f.min(1),s.f.max(1);n=len(s.v);d=np.zeros(n+1,int);np.add.at(d,lo,1);np.add.at(d,hi,-1)
        s.st=np.where(np.r_[True,np.cumsum(d)[:n-1]==0])[0];s.en=np.r_[s.st[1:],n]                   # 번호가 이어진 정점 묶음
        s.u=np.searchsorted(s.st,lo,'right')-1;s.nt=np.bincount(s.u,minlength=len(s.st))
        s.free=np.maximum.reduceat(s.uv2[:,0],s.st)<-.5                                             # 정점 조명만
        s.order=np.argsort(s.u,kind='stable');s.fo=np.r_[0,np.cumsum(s.nt)]
        s.drop=np.zeros(n,bool);s.key=None
    def joined(s,a,b):
        """묶음 a..b-1이 같은 표면의 다른 묶음과 꼭짓점을 나누나. 이어진 면을 떼면 아주 가는 틈이 보인다"""
        if s.key is None:
            k=np.unique(np.round(s.v.astype(float)*2000).astype(np.int64),axis=0,return_inverse=True)[1].ravel();s.key=k;w=np.repeat(np.arange(len(s.st)),s.en-s.st)
            s.k0=np.full(k.max()+1,1<<40);np.minimum.at(s.k0,k,w);s.k1=np.full(k.max()+1,-1);np.maximum.at(s.k1,k,w)
        k=s.key[s.st[a]:s.en[b-1]];return bool((s.k0[k]<a).any() or (s.k1[k]>=b).any())
    def tris(s,a,b):
        """묶음 a..b-1의 삼각형(첫 정점을 0으로)"""
        return s.f[s.order[s.fo[a]:s.fo[b]]]-s.st[a]
    def take(s,a,b):s.drop[s.st[a]:s.en[b-1]]=True;s.free[a:b]=False

def main():
    zl=json.load(open(SRC+'plaza.json')).get('parts',[]);zones=[q for n in ['plaza']+zl+json.load(open(SRC+'zones.json')) for q in json.load(open(SRC+n+'.json')).get('units',[n])]      # split.py가 나눈 구역은 작업 구역마다
    lift=json.load(open(SRC+'lift.json')) if os.path.exists(SRC+'lift.json') else {};split=lift.get('split',{})
    J={};B={};S=defaultdict(list);allS=defaultdict(list)
    for z in zones:
        J[z]=json.load(open(SRC+z+'.json'));B[z]=memoryview(open(SRC+z+'.bin','rb').read())
        for k,m in enumerate(J[z]['surfaces']):
            s=Surf(z,k,m,B[z]);allS[z].append(s)
            for t,_ in split.get(z,{}).get(str(k),[]):s.free[s.u[t]]=False                          # 높이표 때문에 나누는 큰 세모는 그대로
            if s.name not in SKIP:S[s.name].append(s)
    draws=defaultdict(int);lib=[];items=defaultdict(list)             # items[구역]=[(lib 번호, xf, 빛, surf, a, b)]
    def commit(name,pv,pn,pu,pf,mat,occ):
        """occ: [(surf,a,b,xf)]. 칸마다 이득이 있을 때만 받아들인다"""
        by=defaultdict(list)
        for o in occ:z=o[0].zone;by[z,cell(J[z].get('zone'),o[3])].append(o)
        ok=[k for k in by if len(by[k])*len(pf)>=(MIN_CELL if len(by[k])>2 else MIN_FEW)]
        if sum(len(by[k]) for k in ok)<2:return 0
        i=len(lib);lib.append((name,mat,pv.astype('<f4'),pn.astype('<f4'),pu.astype('<f4'),pf.astype('<i4')));g=0
        for k in ok:
            draws[k[0]]+=1
            for s,a,b,xf in by[k]:
                p=s.st[a];items[k[0]].append((i,xf,s.c[p:p+len(pv),:3]));s.take(a,b);g+=len(pf)
        return g
    # 1) 소품
    gp=0
    for f in sorted(glob.glob(NPZ+'*.npz'),key=lambda f:-os.path.getsize(f)):
        z=np.load(f);nm=os.path.basename(f)[:-4]
        for key in z.files:
            if not key.endswith('/v'):continue
            mat=key[:-2];pv,pn,pu,pf=gv(z[key].astype(float)),gv(z[mat+'/n'].astype(float)),z[mat+'/uv'].astype('<f4'),z[mat+'/f'][:,::-1].astype(int);L=len(pv);occ=[]
            for s in S.get(mat,[]):
                if len(s.uv)<L:continue
                for o in np.where((s.uv[:len(s.uv)-L+1]==pu[0]).all(1)&(s.uv[L-1:]==pu[-1]).all(1))[0]:
                    a=np.searchsorted(s.st,o);b=np.searchsorted(s.st,o+L)
                    if a>=len(s.st) or s.st[a]!=o or (b<len(s.st) and s.st[b]!=o+L) or not s.free[a:b].all() or not (s.uv[o:o+L]==pu).all():continue
                    if occ and occ[-1][0] is s and occ[-1][2]>a:continue
                    t=s.tris(a,b)
                    if len(t)!=len(pf) or not (np.sort(t,1).sum(0)==np.sort(pf,1).sum(0)).all():continue
                    x=fit(pv,pn,s.v[o:o+L].astype(float),s.nm[o:o+L].astype(float))
                    if x:occ.append((s,a,b,x))
            if occ:gp+=commit(nm,pv,pn,pu,pf,mat,occ)
    print('소품',gp,'삼각형',len(lib),'모양',flush=True)
    # 2) 되풀이되는 묶음
    gg=0
    for mat,ss in S.items():
        ids={};sig=[];own=[];lk=[];free=[];nt=[]
        for si,s in enumerate(ss):
            m=s.en-s.st;w=np.arange(len(s.v))-np.repeat(s.st,m);q=np.round(s.uv*500).astype(np.int64);h=np.add.reduceat((q[:,0]*1000003+q[:,1]*7919)*(1+w),s.st)
            c=np.add.reduceat(s.v.astype(float),s.st)/m[:,None];r=np.round(np.maximum.reduceat(((s.v-np.repeat(c,m,0))**2).sum(1),s.st)**.5*100).astype(int)
            for x in zip(m.tolist(),s.nt.tolist(),h.tolist(),r.tolist()):sig.append(ids.setdefault(x,len(ids)+1))
            d=np.diff(c,axis=0,prepend=c[:1]);lk+=list(zip(np.round(np.hypot(d[:,0],d[:,2])*50).astype(int).tolist(),np.round(d[:,1]*50).astype(int).tolist()))
            own+=[(si,k) for k in range(len(m))];free+=s.free.tolist();nt+=s.nt.tolist()
            sig.append(-si-1);lk.append((0,0));own.append(None);free.append(False);nt.append(0)      # 표면 사이의 칸막이
        free=np.array(free);cn=np.r_[0,np.cumsum(nt)];N=len(sig)
        if cn[-1]<MIN_CELL:continue
        for W in (256,64,16,4,1):
            bad=np.r_[0,np.cumsum(~free)];occ=defaultdict(list)
            for i in range(N-W+1):
                if bad[i+W]==bad[i]:occ[(tuple(sig[i:i+W]),tuple(lk[i+1:i+W]))].append(i)
            for o in sorted((o for o in occ.values() if len(o)>1),key=lambda o:-(cn[o[0]+W]-cn[o[0]])*len(o)):
                p=[];e=-1
                for i in o:
                    if i>=e and free[i:i+W].all():p.append(i);e=i+W
                L=W
                while len(p)>1:                                             # 모두 같은 동안 오른쪽으로 늘린다
                    nx=[i+L for i in p]
                    if any(b>=c for b,c in zip(nx,p[1:])) or nx[-1]>=N or not free[nx].all() or len({(sig[k],lk[k]) for k in nx})>1:break
                    L+=1
                if len(p)<2 or cn[p[0]+L]-cn[p[0]]<MIN_TRI:continue
                # 첫째 것을 본으로 삼아 정점을 하나하나 견준다
                si,a=own[p[0]];s=ss[si];x,y=s.st[a],s.en[a+L-1];org=s.v[x:y].astype(float).mean(0);org[1]=s.v[x:y,1].min()
                pv=s.v[x:y].astype(float)-org;pn=s.nm[x:y].astype(float);pu=s.uv[x:y];pf=s.tris(a,a+L);got=[]
                for i in p:
                    si,a=own[i];s=ss[si];x=s.st[a];n=s.en[a+L-1]-x
                    if n!=len(pv) or abs(s.uv[x:x+n]-pu).max()>UTOL:continue
                    if s.joined(a,a+L):continue
                    t=s.tris(a,a+L)
                    if t.shape!=pf.shape or (t!=pf).any():continue
                    xf=fit(pv,pn,s.v[x:x+n].astype(float),s.nm[x:x+n].astype(float))
                    if xf:got.append((s,a,a+L,xf))
                if len(got)<2:continue
                g=commit('r%d'%len(lib),pv,pn,pu,pf,mat,got);gg+=g
                if g:
                    for i in p:
                        si,a=own[i];free[i:i+L]=ss[si].free[a:a+L]
    print('되풀이',gg,'삼각형',len(lib),'모양',flush=True)
    # 쓰기
    buf=bytearray()
    def put(a):
        o=len(buf);buf.extend(a.tobytes());return [o,a.nbytes]
    lj=[dict(name=n,mat=m,n=len(v),v=put(v),nm=put(nn),uv=put(u),i=put(f)) for n,m,v,nn,u,f in lib]
    open(OUT+'inst_lib.bin','wb').write(buf);json.dump({'meshes':lj},open(OUT+'inst_lib.json','w'));lb=len(buf);T=[0]*4
    for z in zones:
        if z not in items:continue
        buf=bytearray();man=dict(J[z]);src=B[z];cp=lambda a:put(np.frombuffer(src[a[0]:a[0]+a[1]],'u1'));surf=[];sp={}
        for s in allS[z]:
            d=dict(s.d);old=split.get(z,{}).get(str(s.k))
            if s.drop.any():
                keep=~s.drop;new=np.cumsum(keep)-1;ft=keep[s.f[:,0]];tn=np.cumsum(ft)-1
                if not keep.any():
                    assert not old;continue
                d.update(n=int(keep.sum()),v=put(s.v[keep]),nm=put(s.nm[keep]),uv=put(s.uv[keep]),uv2=put(s.uv2[keep]),c=put(s.c[keep]),i=put(new[s.f[ft]].astype('<i4')))
                if old:assert ft[[t for t,_ in old]].all();old=[[int(tn[t]),m] for t,m in old]
            else:
                for k in('v','nm','uv','uv2','c','i'):d[k]=cp(d[k])
            if old:sp[str(len(surf))]=old
            surf.append(d)
        by=defaultdict(list)
        for i,xf,c in items[z]:by[i].append((xf,c))
        man['surfaces']=surf;man['inst']=[dict(mesh=i,count=len(o),xf=put(np.array([x for x,_ in o],'<f4')),light=put(np.concatenate([c for _,c in o]))) for i,o in sorted(by.items())]
        man['collision']=cp(man['collision']);
        if not os.environ.get('NOLM'):man['lightmap']=dict(man['lightmap'],d=cp(man['lightmap']['d']));man['env']=dict(man['env'],d=cp(man['env']['d']))      # NOLM: stream.py가 부를 때는 빛 그림을 원본에서 읽으므로 뺀다
        open(OUT+z+'.bin','wb').write(buf);json.dump(man,open(OUT+z+'.json','w'))
        if z in split:
            if 'collision' in split[z]:sp['collision']=split[z]['collision']
            split[z]=sp
        n0=sum(len(s.f) for s in allS[z]);n1=sum(d['i'][1]//12 for d in surf);r=(n0-n1,n0,len(src),len(buf));T=[a+b for a,b in zip(T,r)]
        print(f'{z:16s} 삼각형 {n0:8d} 중 {n0-n1:7d} 인스턴스, {len(src)/1e6:6.1f} -> {len(buf)/1e6:6.1f} MB, 표면 {len(allS[z])} -> {len(surf)}+{len(by)} (칸으로 나누면 {draws[z]})')
    if lift:json.dump(lift,open(OUT+'lift.json','w'))
    print('모두: 삼각형',T[1],'중',T[0],'| 파일',round(T[2]/1e6),'->',round(T[3]/1e6),'MB + 모양',round(lb/1e6,1),'MB, 모양의 삼각형',sum(len(l[5]) for l in lib),'그리기',sum(draws.values()))
main()
