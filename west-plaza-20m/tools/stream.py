"""구역 파일(game/data/*.bin)을 스트리밍과 가림에 맞게 다시 묶어 game/stream/에 둔다. 합치기의 맨 마지막(굽기 -> split.py -> lift.py -> surf/place.py -> 이것)에 돌린다.
쓰는 법: python3 tools/stream.py game [구역...]      구역을 적지 않으면 바뀐 구역만 찾아서 다시 만든다
환경 변수 GODOT(기본 godot): 텍스처와 라이트맵 압축에 쓴다. SKIP=tex,lm,pvs,inst 로 단계를 뺄 수 있다.
하는 일
 0. 반복 소품을 묶은 사본을 stream/inst/에 만든다(tools/instance.py).
 1. 구역마다 모형을 CELL(24m) 칸 x 층 x 재질로 자른다. 화면 밖이나 벽 뒤의 칸은 그리지 않는다. 구역 둘레 30m 밖의 배경은 400m 칸으로 따로 묶는다.
 2. 높이표(lift.bin)로 옮긴 뒤의 상자를 적고, 큰 벽·바닥·천장에서 가림 벽을 뽑는다. 충돌면은 옮긴 높이로 넣는다.
 3. 라이트맵과 주변 그림은 BC6H로, 텍스처는 BC7(노멀맵은 BC5)로 압축한다(tools/pack.gd).
 4. 걸을 수 있는 곳 3m마다 눈높이에서 사방으로 광선을 쏘아 어느 구역이 보이는지 적는다(pvs.json). 게임은 가까이 있는 자리들에서 보이는 구역만 올려 둔다.
원본 .bin은 고치지 않는다. stream/ 자료가 없거나 원본보다 낡은 구역은 게임이 .bin을 통째로 읽는다."""
import os,sys,json,hashlib,subprocess,time,numpy as np
from multiprocessing import Pool,get_context
G=sys.argv[1].rstrip('/')+'/' if len(sys.argv)>1 else 'game/'
D,S=G+'data/',G+'stream/'
BD=S+'inst/'
VER=3                                                  # 형식이 바뀌면 올린다(모두 다시 만든다)
CELL,FAR,CORE=24.,400.,30.                              # 칸 한 변, 배경 칸 한 변, 배경으로 보는 거리(m). CELL은 world.gd의 CELL과 같아야 한다
SEE_THROUGH={'kglasst'}                                # 비치는 재질: 가림 벽도 아니고 광선도 막지 않는다
OCC_AREA,OCC_PUSH=.5,.04                               # 가림 벽으로 쓸 세모의 넓이(m2), 면 안쪽으로 미는 길이(m)
NEAR,DRAW,PC=45.,12.,[6.,2.,6.]                      # 미리 올려 둘 걷는 거리(m), 그릴 칸을 모을 걷는 거리(m), 자리 칸
LEAK=1e-5                                              # 둘레의 자리들에서 본 온 방향 가운데 이보다 작게 보이는 구역은 올리지 않는다(지름 약 0.6도)
FMT=1<<35|1|2|8|16|32|4096                             # Godot 메시 형식: 점, 법선, 색, UV, UV2, 번호
def units():
    p=json.load(open(D+'plaza.json'));z=json.load(open(D+'zones.json')) if os.path.exists(D+'zones.json') else [];return [q for n in ['plaza']+p['parts']+z for q in json.load(open(D+n+'.json')).get('units',[n])]      # split.py가 나눈 구역은 작업 구역마다
class Lift:                                            # game/world.gd의 lift와 같은 셈
    def __init__(s):
        s.ok=os.path.exists(D+'lift.json');f=BD+'lift.json' if os.path.exists(BD+'lift.json') else D+'lift.json'
        if not s.ok:s.i={};return
        s.i=json.load(open(f));n=len(s.i['knots']);b=np.fromfile(D+'lift.bin','<f2').astype('f4');s.t=b.reshape(-1,n,s.i['ny'],s.i['nx']);s.k=np.array(s.i['knots'],float)
    def __call__(s,p,jr):
        """p: (n,3) Godot 좌표의 지은 자리 -> 옮긴 자리"""
        p=np.array(p,'f8').reshape(-1,3)
        if not s.ok or not len(p):return p.astype('f4')
        T=s.t[1 if jr and len(s.t)>1 else 0];k=s.k;x=np.clip(p[:,0]-120-s.i['x0'],0,s.i['nx']-1.001);y=np.clip(200-p[:,2]-s.i['y0'],0,s.i['ny']-1.001);i=x.astype(int);j=y.astype(int);a=x-i;b=y-j
        q=np.clip(np.searchsorted(k,p[:,1],side='right')-1,0,len(k)-2);t=(p[:,1]-k[q])/(k[q+1]-k[q])
        f=lambda m:(T[m,j,i]*(1-a)+T[m,j,i+1]*a)*(1-b)+(T[m,j+1,i]*(1-a)+T[m,j+1,i+1]*a)*b
        h=f(q)*(1-t)+f(q+1)*t;p[:,1]+=np.where((p[:,1]<=k[0])|(p[:,1]>=k[-1]),0,h);return p.astype('f4')
def split(v,I,sp):
    """lift.json의 split: 표의 굽은 곳에 걸친 큰 세모를 한 변 m칸으로 나눈다. v: 점마다의 배열들, 첫째가 자리, 둘째가 법선"""
    v=[a.astype('f8') if a.dtype.kind=='f' else a.astype('f8') for a in v];I=I.copy();add=[[] for _ in v];new=[];o=len(v[0])
    for t,m in sp:
        A,B,C=I[t];g=[(i,j) for i in range(m+1) for j in range(m+1-i)];u=np.array(g,float)/m;w=np.c_[1-u.sum(1),u]
        for q,a in enumerate(v):add[q].append(np.repeat(a[A][None],len(g),0) if q==1 else w@a[[A,B,C]])
        at=lambda i,j:o+i*(m+1)-i*(i-1)//2+j
        for i in range(m):
            for j in range(m-i):
                new.append((at(i,j),at(i+1,j),at(i,j+1)))
                if j<m-i-1:new.append((at(i+1,j),at(i+1,j+1),at(i,j+1)))
        I[t]=A;o+=len(g)
    I=np.r_[I,np.array(new,int).reshape(-1,3)];return [np.concatenate([a]+b) for a,b in zip(v,add)],I[(I[:,0]!=I[:,1])|(I[:,1]!=I[:,2])]
def oct16(n):                                          # Godot의 법선 압축(4바이트)
    n=n/np.maximum(np.abs(n).sum(1,keepdims=True),1e-9);o=n[:,:2].copy();s=np.where(o>=0,1.,-1.);m=n[:,2]<0;o[m]=((1-np.abs(n[:,1::-1]))*s)[m];return np.clip((o*.5+.5)*65535,0,65535).astype('<u2')
def stamp(n):                                          # 원본이 바뀌었는지: 크기와 앞뒤, 그리고 높이표
    f=D+n+'.bin';h=hashlib.md5(open(D+n+'.json','rb').read());z=os.path.getsize(f)
    with open(f,'rb') as b:
        for o in np.linspace(0,max(z-65536,0),33).astype(int):b.seek(o);h.update(b.read(65536))
    return h.hexdigest(),z
def full(n):                                           # 파일 전체의 지문. stamp는 몇 곳만 읽어서 세모 몇 개만 바뀐 것을 놓친다
    h=hashlib.md5()
    with open(D+n+'.bin','rb') as b:
        while q:=b.read(1<<24):h.update(q)
    return h.hexdigest()
def bstamp(n):                                         # 묶은 소품이 바뀌었는지
    return hashlib.md5(open(BD+n+'.json','rb').read()+open(BD+'inst_lib.json','rb').read()).hexdigest() if os.path.exists(BD+n+'.json') else ''
def bundle():                                          # 반복 소품을 묶은 사본을 stream/inst/에 만든다(tools/instance.py). data/의 원본은 풀어 놓은 그대로 둔다
    os.makedirs(BD,exist_ok=True)
    for f in os.listdir(BD):os.remove(BD+f)
    subprocess.run([sys.executable,os.path.abspath(os.path.dirname(__file__))+'/instance.py',D,BD],check=True,env=dict(os.environ,NOLM='1'))
def unpack():                                          # 저장소에서 새로 받으면 .bin.gz만 있다
    import gzip,shutil
    for f in sorted(os.listdir(D)):
        if f.endswith('.bin.gz') and not os.path.exists(D+f[:-3]):
            with gzip.open(D+f) as a,open(D+f[:-3]+'.tmp','wb') as b:shutil.copyfileobj(a,b)
            os.replace(D+f[:-3]+'.tmp',D+f[:-3])
def lift_stamp():return hashlib.md5(open(D+'lift.bin','rb').read()+open(D+'lift.json','rb').read()).hexdigest() if os.path.exists(D+'lift.json') else ''
def occluder(P,I):
    """P: 옮긴 점, I: 세모. 큰 세모만 골라 면 안쪽으로 조금 밀어 넣는다(그 벽 자신이 가려지지 않게). 모서리의 점은 닿은 면 모두에서 물러나게 해 틈을 막는다"""
    n=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]).astype(float);a=np.linalg.norm(n,axis=1);m=a>2*OCC_AREA
    if not m.any():return np.zeros((0,3),'f4'),np.zeros((0,3),'i4')
    I=I[m];n=-n[m]/a[m][:,None]                        # 시계 방향이 앞면이라 뒤집는다
    q,k=np.unique(np.round(P[I.ravel()],3),axis=0,return_inverse=True);k=k.reshape(-1,3);M=np.zeros((len(q),3,3));r=np.zeros((len(q),3))
    for c in range(3):np.add.at(M,k[:,c],n[:,:,None]*n[:,None,:]);np.add.at(r,k[:,c],-OCC_PUSH*n)
    d=np.einsum('nij,nj->ni',np.linalg.pinv(M,rcond=.02),r);l=np.linalg.norm(d,axis=1,keepdims=True);d*=np.minimum(1,3*OCC_PUSH/np.maximum(l,1e-9));return (q+d).astype('f4'),k.astype('i4')
def cut(n):
    t0=time.time();q=BD if os.path.exists(BD+n+'.bin') else D;J=json.load(open(q+n+'.json'));b=np.memmap(q+n+'.bin','u1','r');L=Lift();jr=n in L.i.get('jr',[]);sp=L.i.get('split',{}).get(n,{});z=J.get('zone');g=lambda a,t,m:np.frombuffer(b[int(a[0]):int(a[0])+int(a[1])].tobytes(),t).reshape(-1,m)
    o=np.array(J['outline'],float);core=np.r_[o.min(0)-CORE,o.max(0)+CORE];lv=np.array(sorted(z.get('levels') or [z['floor']]) if z else [0.]);out=[];blob=[];pos=0
    def put(a):
        nonlocal pos
        r=np.ascontiguousarray(a).tobytes();e=[pos,len(r)];r+=b'\0'*(-len(r)%16);blob.append(r);pos+=len(r);return e
    for si,s in enumerate(J['surfaces']):
        v=[g(s['v'],'<f4',3),g(s['nm'],'<f4',3),g(s['uv'],'<f4',2),g(s['uv2'],'<f4',2),g(s['c'],'u1',4)];I=g(s['i'],'<i4',3).astype(int)
        if str(si) in sp:v,I=split(v,I,sp[str(si)])
        if not len(I):continue
        P=L(v[0],jr);T=v[0][I];c=T.mean(1);e=np.ptp(T[...,[0,2]],axis=1).max(1);far=(e>2*CELL)|(c[:,0]<core[0])|(c[:,2]<core[1])|(c[:,0]>core[2])|(c[:,2]>core[3])
        w=np.where(far,FAR,CELL);key=np.c_[far,np.floor(c[:,0]/w),np.floor(c[:,2]/w),np.where(far,0,np.clip(np.searchsorted(lv,c[:,1]+.5,side='right')-1,0,None))].astype(int)
        nm=v[1] if len(v[1])==len(v[0]) else np.zeros_like(v[0]);ks,kk=np.unique(key,axis=0,return_inverse=True);kk=kk.ravel();order=np.argsort(kk,kind='stable');cnt=np.bincount(kk);h=0
        for q,k in enumerate(ks):
            t=I[order[h:h+cnt[q]]];h+=cnt[q];u,r=np.unique(t.ravel(),return_inverse=True);u=np.asarray(u);r=r.ravel()
            # 처음 쓰인 순서로 점을 놓는다(그래픽카드의 점 캐시에 유리)
            f=np.full(len(u),1<<40);np.minimum.at(f,r,np.arange(len(r)));f=np.argsort(f);back=np.empty(len(u),int);back[f]=np.arange(len(u));u=u[f];r=back[r]
            X=(P if s['name'] in SEE_THROUGH else v[0])[u].astype('<f4');A=np.zeros(len(u),[('c','u1',4),('u','<f4',4)]);A['c']=np.clip(np.round(v[4][u]),0,255);A['c'][:,3]=255;A['u']=np.c_[v[2][u],v[3][u]]
            lo,hi=P[u].min(0),P[u].max(0);out.append(dict(m=s['name'],k=[int(x) for x in k],n=len(u),t=len(t),v=put(np.frombuffer(X.tobytes()+oct16(nm[u].astype(float)).tobytes(),'u1')),a=put(A),i=put(r.astype('<u2' if len(u)<=65535 else '<u4')),box=[round(float(x),4) for x in np.r_[lo-.001,hi-lo+.002]]))
    cf=g(J['collision'],'<f4',3)
    if 'collision' in sp:
        F=cf.reshape(-1,3,3).copy();new=[]                # world.gd의 _split_faces와 자릿수까지 같은 셈(길이 1mm 안팎의 턱에 걸리고 안 걸리는 것이 갈린다)
        for t,m in sp['collision']:
            A,B,C=F[t].copy();q=lambda i,j:A+(B-A)*np.float32(i/m)+(C-A)*np.float32(j/m);l=[]
            for i in range(m):
                for j in range(m-i):
                    l.append((q(i,j),q(i+1,j),q(i,j+1)))
                    if j<m-i-1:l.append((q(i+1,j),q(i+1,j+1),q(i,j+1)))
            F[t]=l[0];new+=l[1:]
        cf=np.concatenate([F,np.array(new,'f4').reshape(-1,3,3)]).reshape(-1,3)
    inst=None
    if J.get('inst'):                                  # 반복 소품(tools/instance.py): 자리와 빛만 따로 모아, 게임이 큰 .bin을 읽지 않게 한다
        q=[];o_=0;l=[]
        for e in J['inst']:
            e=dict(e)
            for k in('xf','light'):r=b[int(e[k][0]):int(e[k][0])+int(e[k][1])].tobytes();e[k]=[o_,len(r)];o_+=len(r);q.append(r)
            l.append(e)
        inst=dict(d=put(np.frombuffer(b''.join(q),'u1')),list=l)
    H=dict(ver=VER,bundle=bstamp(n),inst=inst,fmt=FMT,stamp=stamp(n),chunks=out,collision=put(L(cf,jr)),core=[float(x) for x in core])
    open(S+n+'.tmp','wb').write(b''.join(blob));os.replace(S+n+'.tmp',S+n+'.bin');H['lift']=lift_stamp();H['full']=full(n);json.dump(H,open(S+n+'.json','w'),separators=(',',':'))
    print(f"{n}: 덩어리 {len(out)}, 세모 {sum(c['t'] for c in out)}, {pos>>20}MB, {time.time()-t0:.1f}s",flush=True)
def fresh(n):
    try:h=json.load(open(S+n+'.json'));return h['ver']==VER and h['bundle']==bstamp(n) and tuple(h['stamp'])==stamp(n) and h['lift']==lift_stamp() and os.path.exists(S+n+'.bin') and h.get('full') in(None,full(n))
    except (OSError,KeyError,ValueError):return False
def _part(q):return _pv(q)
def pvs(U):
    """걸을 수 있는 자리마다 보이는 구역. 앞면만 그리므로 뒷면에 닿은 광선은 지나간다"""
    from embreex import rtcore_scene as rs
    from embreex.mesh_construction import TriangleMesh
    t0=time.time();sc=rs.EmbreeScene();L=Lift();pts=[];CK=[];own=[]                # CK: (구역 번호, 칸) 목록, own: 구역마다 세모 -> 칸 번호
    lib=[];TR=[]                                           # TR: 구역마다 (옮긴 점, 세모, 가림 벽이 될 수 있는가)
    if os.path.exists(BD+'inst_lib.json'):
        b=np.fromfile(BD+'inst_lib.bin','u1')
        for m in json.load(open(BD+'inst_lib.json'))['meshes']:lib.append((b[m['v'][0]:sum(m['v'])].view('<f4').reshape(-1,3),b[m['i'][0]:sum(m['i'])].view('<i4').reshape(-1,3)))
    for n in U:
        h=json.load(open(S+n+'.json'));b=np.memmap(S+n+'.bin','u1','r');jr=n in L.i.get('jr',[]);V=[];F=[];o=0;w=[];oc=[];ix={};f=lambda a,t:np.frombuffer(b[a[0]:sum(a)].tobytes(),t)
        for c in h['chunks']:
            if c['m'] in SEE_THROUGH:continue
            V.append(f(c['v'],'u1')[:12*c['n']].view('<f4').reshape(-1,3));F.append(f(c['i'],'<u2' if c['n']<=65535 else '<u4').astype('i4').reshape(-1,3)+o);o+=c['n'];k=tuple(c['k'])
            if k not in ix:ix[k]=len(CK);CK.append((U.index(n),k))
            w.append(np.full(c['t'],ix[k],'i4'));oc.append(np.full(c['t'],'sky' not in c['m']))
        if h.get('inst'):                              # 묶인 소품도 광선에 넣는다
            q=h['inst'];y=f(q['d'],'u1');lv=np.array(sorted((json.load(open(D+n+'.json')).get('zone') or {}).get('levels',[]) or [0.]))
            for e in q['list']:
                g=lib[e['mesh']];x=y[e['xf'][0]:sum(e['xf'])].view('<f4').reshape(-1,4)
                for a in x:
                    c_,s_=np.cos(a[3]),np.sin(a[3]);V.append((g[0]@np.array([[c_,0,-s_],[0,1,0],[s_,0,c_]])+a[:3]).astype('f4'));F.append(g[1]+o);o+=len(g[0]);k=(0,int(a[0]//CELL),int(a[2]//CELL),int(max(np.searchsorted(lv,a[1]+.5,side='right')-1,0)))
                    if k not in ix:ix[k]=len(CK);CK.append((U.index(n),k))
                    w.append(np.full(len(g[1]),ix[k],'i4'));oc.append(np.zeros(len(g[1]),bool))
        V=L(np.concatenate(V),jr);F=np.concatenate(F);TR.append((V,F,np.concatenate(oc)));TriangleMesh(sc,V,F);own.append(np.concatenate(w))
        # 걸을 수 있는 바닥에 3m 격자로 점을 놓는다
        c=f(h['collision'],'<f4').reshape(-1,3,3).astype(float);q=np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0]);a=np.linalg.norm(q,axis=1)+1e-12;c=c[(abs(q[:,1])/a>.6)&(a>.02)]
        for t in c:
            g=3.;x=np.arange(np.ceil(t[:,0].min()/g),t[:,0].max()/g)*g;y=np.arange(np.ceil(t[:,2].min()/g),t[:,2].max()/g)*g;p=np.stack(np.meshgrid(x,y),-1).reshape(-1,2);p=np.r_[p,t[:,[0,2]].mean(0)[None]];M=np.c_[t[1,[0,2]]-t[0,[0,2]],t[2,[0,2]]-t[0,[0,2]]]
            u=(p-t[0,[0,2]])@np.linalg.inv(M).T;k=(u.min(1)>=0)&(u.sum(1)<=1);p,u=p[k],u[k];pts.append(np.c_[p[:,0],t[0,1]+u@(t[1:,1]-t[0,1]),p[:,1]])
    P=np.concatenate(pts).astype('f4');_,i=np.unique(np.floor(P/[2.5,1.,2.5]),axis=0,return_index=True);P=P[i]
    base=np.r_[0,np.cumsum([len(a) for a in own])];OW=np.concatenate(own);cz=np.array([a for a,_ in CK])
    def shoot(o,d,back=None):                                    # 앞면에 닿을 때까지. 돌려줌: 칸 번호(-1 없음)와 거리
        o=o.astype('f4').copy();r=np.full(len(o),-1);dist=np.full(len(o),1e9,'f4');live=np.arange(len(o));done=np.zeros(len(o),'f4')
        for _ in range(6):
            h=sc.run(o[live],d[live],output=1);hit=h['geomID']>=0;live,hh=live[hit],{k:h[k][hit] for k in('geomID','primID','tfar','Ng')}
            if not len(live):break
            done[live]+=hh['tfar'];front=np.einsum('ij,ij->i',hh['Ng'],d[live])>0;w=live[front];r[w]=base[hh['geomID'][front]]+hh['primID'][front];dist[w]=done[w]
            if _:q=w[(dist[w]>60)&(o[w,1]+d[w,1]*hh['tfar'][front]<3)];r[q]=-1      # 뒷면을 지나 60m 넘게 떨어진 땅속에 닿은 것: 실제로는 땅에 막혀 안 보이는 곳이다
            if back is not None:back[base[hh['geomID'][~front]]+hh['primID'][~front]]=True      # 뒤에서 보이는 면
            live=live[~front];o[live]+=d[live]*(hh['tfar'][~front]+.002)[:,None];done[live]+=.002
        r[r>=0]=OW[r[r>=0]];return r,dist
    up=np.tile(np.array([[0,1,0]],'f4'),(len(P),1));E=P+np.array([0,.1,0],'f4');h=sc.run(E,up,output=1);ok=~((h['geomID']>=0)&(h['tfar']<1.5));P=P[ok];print('광선 장면',f'{time.time()-t0:.0f}s, 자리',len(P),flush=True)
    N=6000;k=np.arange(N)+.5;y=1-2*k/N;th=np.pi*(1+5**.5)*k;R=np.c_[np.sqrt(1-y*y)*np.cos(th),y,np.sqrt(1-y*y)*np.sin(th)].astype('f4');global _pv
    def part(q):                                       # 자리 묶음 하나(프로세스 넷이 나눠 쏜다)
        rng=np.random.default_rng(q);o=[];back=np.zeros(len(OW),bool)
        for a in range(q,len(P),64*W4):
            p=P[a:a+64]+np.array([0,1.6,0],'f4');dirs=[]
            for _ in p:
                t=rng.uniform(0,2*np.pi);c,s=np.cos(t),np.sin(t);dirs.append(R@np.array([[c,0,s],[0,1,0],[-s,0,c]],'f4'))      # 자리마다 돌려 빈 방향이 겹치지 않게
            r,_=shoot(np.repeat(p,N,0),np.concatenate(dirs).astype('f4'),back);r=r.reshape(len(p),N)
            o+=[(a+i,*np.unique(r[i][r[i]>=0],return_counts=True)) for i in range(len(p))]
        return o,np.flatnonzero(back)
    W4=os.cpu_count();_pv=part
    with get_context('fork').Pool(W4) as pool:         # 장면은 갈라진 프로세스가 함께 본다
        C=np.zeros((len(P),len(U)),'i4');SEE=[None]*len(P);back=np.zeros(len(OW),bool)
        for o,k in pool.map(_part,[64*k for k in range(W4)]):
            back[k]=True
            for i,c,m in o:SEE[i]=c;np.add.at(C[i],cz[c],m)
    # 가림 벽. 앞면만 그리므로, 걷는 자리에서 뒷면이 보이는 면은 실제로는 비쳐 보인다. 그런 면은 가림 벽에서 뺀다
    OCC={};tot=0
    for a,n in enumerate(U):
        q,i=occluder(TR[a][0],TR[a][1][TR[a][2]&~back[base[a]:base[a+1]]]);OCC[n]=[len(q),len(i)];tot+=len(i);open(S+n+'.occ','wb').write(q.astype('<f4').tobytes()+i.astype('<i4').tobytes())
    print('가림 벽 세모',tot,'뒤에서 보여 뺀 면',int(back.sum()),flush=True)
    # 걸어서 NEAR(m) 안에 닿는 자리들에서 보이는 구역을 모은다. 벽 너머나 위아래 층은 가까워도 세지 않는다
    from scipy.spatial import cKDTree
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra,connected_components
    E=P+np.array([0,1.2,0],'f4');e=cKDTree(P).query_pairs(4.6,output_type='ndarray');d=E[e[:,1]]-E[e[:,0]];l=np.linalg.norm(d,axis=1);m=(abs(d[:,1])<.9*np.hypot(d[:,0],d[:,2])+.3);e,d,l=e[m],d[m],l[m]
    h=sc.run(E[e[:,0]],(d/l[:,None]).astype('f4'),output=1);m=(h['geomID']<0)|(h['tfar']>l)|(l<1);e,l=e[m],l[m];A=csr_matrix((l,(e[:,0],e[:,1])),shape=(len(P),)*2);k,lab=connected_components(A,False);print('이어진 덩어리',k,'큰 것부터',np.sort(np.bincount(lab))[::-1][:6])
    good=np.bincount(lab)[lab]>=20;P=P[good];A=A[good][:,good];C=C[good];SEE=[x for x,q in zip(SEE,good) if q]      # 물건 위나 벽 속에 떨어져 있는 자리는 뺀다
    key=np.floor(P/PC).astype(int);u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();O=np.zeros((len(u),len(U)),'f4');Q=O.copy();DR=[set() for _ in u]
    for a in range(0,len(P),500):
        w=dijkstra(A,False,indices=np.arange(a,min(a+500,len(P))),limit=NEAR);r,c=np.where(np.isfinite(w))
        np.maximum.at(O,inv[a+r],C[c]/(1+w[r,c][:,None]/8))      # 많이 보일수록, 가까울수록 먼저 올린다
        t=np.zeros((w.shape[0],len(U)),'f4');np.add.at(t,r,C[c]);t/=np.maximum(np.bincount(r,minlength=len(t)),1)[:,None]*N;np.maximum.at(Q,inv[a:a+len(t)],t)
        for i,j in zip(*np.where(w<=DRAW)):DR[inv[a+i]].add(j)
    O[Q<LEAK]=0                                        # 벽의 실금으로 새어 나간 광선 몇 가닥 때문에 엉뚱한 구역을 올리지 않는다
    DR=[np.unique(np.concatenate([SEE[j] for j in q])) for q in DR];DR=[q[O[i][cz[q]]>0] for i,q in enumerate(DR)];fz=[np.array([j for j,(b,k) in enumerate(CK) if b==a and k[0]],int) for a in range(len(U))];isf=np.array([k[0] for _,k in CK],bool)
    DR=[np.unique(np.r_[tuple([q]+[fz[a] for a in np.unique(cz[q[isf[q]]])])]) for q in DR]      # 배경은 한 조각이라도 보이면 그 구역의 배경을 모두 그린다
            # 그 칸에서 그릴 칸: 걸어서 DRAW(m) 안의 자리들에서 한 가닥이라도 닿은 칸. 칸 안의 것은 재질을 가리지 않고 모두 그린다
    json.dump(dict(cell=PC,occ=OCC,units=U,stamps=[json.load(open(S+n+'.json'))['stamp'][0] for n in U],ck=[[a,*k] for a,k in CK],draw={'%d,%d,%d'%tuple(k):q.tolist() for k,q in zip(u,DR)},cells={'%d,%d,%d'%tuple(k):[[int(i),round(float(e[i]),1)] for i in np.argsort(-e) if e[i]] for k,e in zip(u,O)}),open(S+'pvs.json','w'),separators=(',',':'))
    m=(O>0).sum(1);print(f'올려 둘 구역: 칸 {len(u)}, 보통 {np.median(m):.0f}곳, 열에 하나는 {np.percentile(m,90):.0f}곳 넘음, 최대 {m.max()}, 그릴 칸 보통 {np.median([len(q) for q in DR]):.0f}/{len(CK)}, {time.time()-t0:.0f}s')
if __name__=='__main__':
    unpack();os.makedirs(S+'tex',exist_ok=True);open(S+'.gdignore','w').close();U=units();skip=os.environ.get('SKIP','').split(',');old=[n for n in U if not fresh(n)]
    if (old or not os.path.exists(BD+'inst_lib.json')) and 'inst' not in skip:bundle()
    W=[n for n in (sys.argv[2:] or U) if sys.argv[2:] or not fresh(n)]
    if W:
        with Pool(4) as p:p.map(cut,sorted(W,key=lambda n:-os.path.getsize(D+n+'.bin')),chunksize=1)
    if not all(k in skip for k in('tex','lm')):subprocess.run([os.environ.get('GODOT','godot'),'--headless','--path',G,'-s',os.path.abspath(os.path.dirname(__file__))+'/pack.gd','--']+[k for k in('tex','lm') if k not in skip],check=True)
    if 'pvs' not in skip and (W or not os.path.exists(S+'pvs.json')):pvs(U)
