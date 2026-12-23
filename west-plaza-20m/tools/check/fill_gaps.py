"""눈에 보이는 바닥의 틈 메우기. 걸을 수는 있지만 그림이 비어 있는 좁은 띠에, 옆 바닥의 재질과 빛을 이어서 바닥을 더한다.
python3 fill_gaps.py <game/data> gaps.json [--dry]
gaps.json: 틈 한가운데의 자리 목록 [x, 높이, z](Godot 좌표). 이미 메워진 자리는 건너뛰므로 여러 번 돌려도 된다. 충돌면은 바꾸지 않는다.
바뀌는 것은 옆 바닥이 들어 있는 구역의 .bin과 .json. 링크로 연결된 파일은 복사본으로 바꾼 뒤 고친다."""
import json,sys,os,shutil,numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
D=sys.argv[1].rstrip('/')+'/';SEED=json.load(open(sys.argv[2]));DRY='--dry' in sys.argv
ks=['plaza']+json.load(open(D+'plaza.json'))['parts']+json.load(open(D+'zones.json'))
P=[];SI=[];TI=[];SF=[]
for k in ks:
    j=json.load(open(D+k+'.json'));b=np.memmap(D+k+'.bin','u1','r')
    for n_,s in enumerate(j['surfaces']):
        rd=lambda q,t,w:np.frombuffer(b[s[q][0]:sum(s[q])].tobytes(),t).reshape(-1,w)
        v=rd('v','<f4',3);ix=rd('i','<u4',3);T=v[ix];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);m=np.where(np.abs(n[:,1])>.5*np.linalg.norm(n,axis=1)+1e-12)[0]
        P.append(T[m]);SI.append(np.full(len(m),len(SF)));TI.append(m);SF.append((k,n_,s['name']))
P=np.concatenate(P).astype('f4');SI=np.concatenate(SI);TI=np.concatenate(TI);sc=rs.EmbreeScene();TriangleMesh(sc,P)
def ray(q,y):
    q=np.atleast_2d(q);o=np.stack([q[:,0],np.full(len(q),y+.32),q[:,1]],1).astype('f4');r=sc.run(o,np.tile(np.array([[1e-6,-1,1e-6]],'f4'),(len(q),1)),output=1);t=np.where(r['primID']<0,99.,r['tfar']);return t,r['primID']
def hole(q,y):return ray(q,y)[0]>.75
def attr(p,q,ex):
    """삼각형 p의 uv, uv2, 색을 자리 q에서. ex면 바깥까지 이어 계산"""
    k,n_,_=SF[SI[p]];j=json.load(open(D+k+'.json'));s=j['surfaces'][n_];b=np.memmap(D+k+'.bin','u1','r');rd=lambda a,t,w:np.frombuffer(b[s[a][0]:sum(s[a])].tobytes(),t).reshape(-1,w)
    i=rd('i','<u4',3)[TI[p]];A=P[p][:,[0,2]].astype(float);w=np.linalg.solve(np.vstack([A.T,np.ones(3)]),[q[0],q[1],1.])
    return w@rd('uv','<f4',2)[i],w@rd('uv2','<f4',2)[i],rd('c','u1',4)[i[int(np.argmax(w))]]
new={};S=.02;done=[]
for g in SEED:
    x,y,z=g[:3];c=np.array([x,z])
    if not hole(c,y)[0]:print(g,'이미 메워짐');continue
    N=25;gx=np.array([(x+i*S,z+k*S) for i in range(-N,N+1) for k in range(-N,N+1)]);h=hole(gx,y).reshape(2*N+1,-1)
    if any(abs(y-o[1])<.4 and np.hypot(*(o[0]-c).T).min()<.15 for o in done):print(g,'앞의 틈과 같은 띠');continue
    # 틈을 가로지르는 방향: 빈 폭이 가장 좁은 방향
    best=None
    for a in np.radians(np.arange(0,180,1.)):
        e=np.array([np.cos(a),np.sin(a)]);t=np.arange(-60,61)*.01;m=hole(c+t[:,None]*e,y);f=np.where(~m)[0];lo=f[f<60];hi=f[f>60]
        if len(lo) and len(hi):
            w=(hi[0]-lo[-1])*.01
            if best is None or w<best[0]-1e-9:best=[w,[a]]
            elif abs(w-best[0])<1e-9:best[1].append(a)
    if best is None:print(g,'폭이 넓어 못 메움');continue
    a=np.array(best[1]);a=np.angle(np.exp(2j*a).mean())/2;e=np.array([np.cos(a),np.sin(a)]);f=np.array([-e[1],e[0]])
    def col(q,wmax=.7):
        t=np.arange(-int(wmax/.005),int(wmax/.005)+1)*.005;m=hole(q+t[:,None]*e,y);o=len(t)//2
        v=np.flatnonzero(np.diff(np.r_[1,m.astype(int),1]))                  # 계단코처럼 틈 가운데 떠 있는 5cm 이하의 가는 띠는 틈으로 본다
        for i0,i1 in zip(v[::2],v[1::2]):
            if i1-i0<=10 and i0>0 and i1<len(m):m[i0:i1]=True
        if not m[o]:
            near=np.where(m)[0]
            if not len(near) or abs(near-o).min()*.005>.03:return None
            o=near[abs(near-o).argmin()]
        l=np.where(~m[:o])[0];r=np.where(~m[o:])[0]
        return (t[l[-1]],t[o+r[0]]) if len(l) and len(r) else None
    w0=col(c)
    if w0 is None:print(g,'폭이 넓어 못 메움');continue
    W=w0[1]-w0[0];cols=[]
    for sg in(1,-1):
        q=c+e*(sum(w0)/2);r=0
        while r<1500:
            w=col(q)
            if w is None or w[1]-w[0]>W*1.6+.05:break
            q=q+e*(sum(w)/2);cols.append((sg*r*S,q-e*(w[1]-w[0])/2,q+e*(w[1]-w[0])/2));q=q+f*sg*S;r+=1
    cols.sort(key=lambda v:v[0]);L=cols[-1][0]-cols[0][0]
    if L<.3:print(g,'길이 %.2f, 띠가 아님'%L);continue
    mid=cols[len(cols)//2];side=[]
    for sg,q in((-1,mid[1]),(1,mid[2])):
        t,p=ray(q+e*sg*.03,y);side.append((y+.32-float(t[0]),SF[SI[p[0]]][2],int(p[0]),sg))
    st=[any(w in s[1] for w in('step','nose','stair','tread','ymark')) for s in side]
    if st[0]==st[1]:fl=side[int(np.argmax([sum(ray(np.array([m[1+i] for m in cols])+e*(2*i-1)*.03,y)[0]<.75) for i in(0,1)]))] if not st[0] else side[int(np.argmax([s[0] for s in side]))]
    else:fl=side[0 if st[1] else 1]
    done.append((np.array([(m[1]+m[2])/2 for m in cols]),y));sg=fl[3];zf=fl[0];V=[];UV=[];U2=[];CO=[];own=None
    idx=sorted(set(list(range(0,len(cols),10))+[len(cols)-1]))
    ed=(cols[0][0],cols[-1][0])
    for i in idx:
        r,a0,b0=cols[i];ed2=f*(-.01 if i==0 else .01 if i==len(cols)-1 else 0);F_,G_=(a0,b0) if sg<0 else (b0,a0);G_=G_-e*sg*.006+ed2;F_=F_+ed2
        q=F_+e*sg*.04+(f*.05 if i==0 else -f*.05 if i==len(cols)-1 else 0);t,p=ray(q,y);p=int(p[0])
        if p<0 or SF[SI[p]][:2]!=SF[SI[fl[2]]][:2] and own:p=pl
        pl=p;own=own or SF[SI[p]]
        for Q in(F_,G_):
            u,_,co=attr(p,Q,1);_,u2,_=attr(p,q,0);V.append([Q[0],zf,Q[1]]);UV.append(u);U2.append(u2);CO.append(co)
    I=[]
    for i in range(len(idx)-1):
        for t in((0,1,2),(1,3,2)):
            t=[2*i+v for v in t];p=[np.array(V[v]) for v in t];n=np.cross(p[1]-p[0],p[2]-p[0]);I+=t if n[1]<0 else t[::-1]
    print(g,'폭 %.2f 길이 %.2f 높이 %.2f'%(np.mean([np.hypot(*(c_[2]-c_[1])) for c_ in cols]),L,zf),'재질',own,'양쪽',[(round(s[0],2),s[1]) for s in side])
    new.setdefault(own,[]).append((np.array(V,'<f4'),np.array(UV,'<f4'),np.array(U2,'<f4'),np.array(CO,'u1'),np.array(I,'<u4')))
if DRY:sys.exit()
for k in sorted({o[0] for o in new}):
    for x in('.bin','.json'):
        p=D+k+x
        if os.path.islink(p):s=os.path.realpath(p);os.remove(p);shutil.copy(s,p)
    j=json.load(open(D+k+'.json'));f=open(D+k+'.bin','ab')
    for (k_,n_,nm),L in new.items():
        if k_!=k:continue
        for V,UV,U2,CO,I in L:
            e={'name':nm,'n':len(V)}
            for q,a in(('v',V),('nm',np.tile(np.array([[0,1,0]],'<f4'),(len(V),1))),('uv',UV),('uv2',U2),('c',CO),('i',I)):
                while f.tell()%4:f.write(b'\0')
                e[q]=[f.tell(),a.nbytes];f.write(a.tobytes())
            j['surfaces'].append(e)
            if 'tris' in j:j['tris'][0]+=len(I)//3
    f.close();json.dump(j,open(D+k+'.json','w'),ensure_ascii=False,separators=(',',':'));print('고침',k)
