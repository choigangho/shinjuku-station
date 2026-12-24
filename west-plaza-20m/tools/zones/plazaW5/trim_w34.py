"""이웃 plaza_W3, W4에서 건물선(bl) 동쪽을 잘라 낸다. 그 자리는 새 plaza_W5가 갖는다. 구운 빛과 나머지 모양은 그대로다. 옛 파일에서 읽으므로 여러 번 돌려도 같다.
쓰는 법: python3 trim_w34.py <쓸 data 폴더> <옛 plaza_W3, W4가 있는 폴더>"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../..')
from split import clip
O,OLD=sys.argv[1:3];LN=(1,-.1816,-148.404,-1e4,1e4,150,231);LY=(0,1,231.,-1e4,1e4,-1e4,1e4);DT=dict(v=('<f4',3),nm=('<f4',3),uv=('<f4',2),uv2=('<f4',2),c=('u1',4))
for u in('plaza_W3','plaza_W4'):
    J=json.load(open(f'{OLD}/{u}.json'));b=np.fromfile(f'{OLD}/{u}.bin','u1');g=lambda a,t,k:np.frombuffer(b[a[0]:sum(a)].tobytes(),t).reshape(-1,k);buf=bytearray();S=[];n0=n1=0;lo,hi=np.full(3,1e9),np.full(3,-1e9)
    def put(q):o=len(buf);buf.extend(np.ascontiguousarray(q).tobytes());return [o,len(buf)-o]
    keep=lambda c:west(c)|(200-c[:,2]>231.)                                                    # y 231 북쪽의 쐐기꼴 자리는 W5가 짓지 않으므로 남긴다
    west=lambda c:(c[:,0]-120)-.1816*(200-c[:,2])+148.404<=0
    for s in J['surfaces']:
        A=np.concatenate([g(s[k],*DT[k]).astype('f8') for k in DT],1);T=g(s['i'],'<i4',3);n0+=len(T);V,T,_=clip(A,T,LN);V,T,_=clip(V,T,LY);T=T[keep(V[T][...,:3].mean(1))]
        if not len(T):continue
        q,r=np.unique(T,return_inverse=True);V=V[q];o=0;N=dict(name=s['name'],n=len(q))
        for k,(t,w) in DT.items():x=V[:,o:o+w];o+=w;N[k]=put((np.round(x) if t=='u1' else x).astype(t))
        N['i']=put(r.reshape(-1,3).astype('<i4'));S.append(N);n1+=len(T);lo=np.minimum(lo,V[:,:3].min(0));hi=np.maximum(hi,V[:,:3].max(0))
    C=g(J['collision'],'<f4',9).reshape(-1,3).astype('f8');V,T,_=clip(C,np.arange(len(C)).reshape(-1,3),LN);V,T,_=clip(V,T,LY);T=T[keep(V[T].mean(1))]
    mine=lambda x,z:(x-120)-.1816*(200-z)+148.404<=0 or 200-z>231
    J.update(surfaces=S,collision=put(V[T].reshape(-1,3).astype('<f4')),tris=[n1,J['tris'][1]],box=[float(lo[0]),float(lo[2]),float(hi[0]),float(hi[2])],lamps=[l for l in J['lamps'] if mine(l[0],l[2])],columns=[c for c in J['columns'] if mine(c[0],c[1])])
    L=J['lightmap'];L['d']=put(b[L['d'][0]:sum(L['d'])]);J['env']['d']=put(b[J['env']['d'][0]:sum(J['env']['d'])])
    J['solids']=[q for q in J['solids'] if mine(*np.mean(q,0))]
    open(f'{O}/{u}.bin','wb').write(buf);json.dump(J,open(f'{O}/{u}.json','w'));gz=f'{O}/{u}.bin.gz';os.path.exists(gz) and os.remove(gz);print(u,'세모',n0,'->',n1,round(len(buf)/1e6,1),'MB')
