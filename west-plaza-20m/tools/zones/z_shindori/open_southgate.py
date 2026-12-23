"""신남쪽 구역(z_southgate)의 먼 배경 가운데 신주쿠도리 거리 자리를 덮는 먼 땅(zu_far)과 그 자리에 걸친 상자 건물(zu_b*)을 뺀다. 다시 굽지 않고 저장된 .bin/.json을 다시 씀. 충돌면은 그대로.
쓰는 법: python3 open_southgate.py <data 폴더> <저장할 폴더>   (kabukist/open_southgate.py를 먼저 돌렸으면 그 결과에 이어서 돌림)"""
import json,sys,os
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from zdo_plan import DU,DV,O0
src,out=sys.argv[1:3];assert os.path.realpath(src)!=os.path.realpath(out);os.makedirs(out,exist_ok=True)
HP=[(1.,0.,110.4),(DU[0],DU[1],O0@DU-158),(-DU[0],-DU[1],-(O0@DU)-206),(DV[0],DV[1],O0@DV-46),(-DV[0],-DV[1],-(O0@DV)-46)]     # 만든 범위: 반평면 nx*x+ny*y>c
def cut(X):
    """삼각형 X(n,3,k)에서 볼록한 범위 안쪽을 잘라 냄"""
    keep=[]
    for P in X:
        n=[]
        for h in HP:
            s=P[:,:2]@np.array(h[:2])-h[2];o,i=[],[]
            for a in range(len(P)):
                b=(a+1)%len(P);(o if s[a]<=0 else i).append(P[a])
                if s[a]*s[b]<0:q=P[a]+(P[b]-P[a])*(s[a]/(s[a]-s[b]));o.append(q);i.append(q)
            if len(o)>2:n+=[np.array([o[0],o[k],o[k+1]]) for k in range(1,len(o)-1)]
            P=np.array(i)
            if len(P)<3:break
        keep+=n
    return np.array(keep)
def boxes(X):
    q,j=np.unique(X[...,:2].reshape(-1,2).round(2),axis=0,return_inverse=True);j=j.ravel().reshape(-1,3);n=len(q);g=connected_components(coo_matrix((np.ones(len(j)*2),(np.r_[j[:,0],j[:,1]],np.r_[j[:,1],j[:,2]])),(n,n)),False)[1][j[:,0]]
    bad=[k for k in np.unique(g) if np.all([(X[g==k][...,:2]@np.array(h[:2])>h[2]).any() for h in HP])];print('상자 건물 뺌',len(bad));return X[~np.isin(g,bad)]
J=json.load(open(f'{src}/z_southgate.json'));b=open(f'{src}/z_southgate.bin','rb').read();O=bytearray();S=[];cnt=0;get=lambda q,t,k:np.frombuffer(b,t,q[1]//np.dtype(t).itemsize,q[0]).reshape(-1,k)
def put(a):o=len(O);O.extend(a.tobytes());return [o,a.nbytes]
for s in J['surfaces']:
    v,nm,uv,uv2,c,i=get(s['v'],'<f4',3),get(s['nm'],'<f4',3),get(s['uv'],'<f4',2),get(s['uv2'],'<f4',2),get(s['c'],'u1',4),get(s['i'],'<i4',3);n=s['name'].split('|')[0];q=(v,nm,uv,uv2,c,i)
    if n=='zu_far' or n[:4]=='zu_b' and n[4:] in '012345':
        X=np.c_[v[:,0]-120,200-v[:,2],v[:,1],nm,uv,uv2,c].astype(float)[i];X=cut(X) if n=='zu_far' else boxes(X);cnt+=len(i)-len(X)
        if not len(X):continue
        X,j=np.unique(X.reshape(-1,X.shape[-1]).round(5),axis=0,return_inverse=True);f=lambda a:a.astype('<f4');q=(f(np.c_[X[:,0]+120,X[:,2],200-X[:,1]]),f(X[:,3:6]),f(X[:,6:8]),f(X[:,8:10]),X[:,10:14].round().clip(0,255).astype('u1'),j.ravel().reshape(-1,3).astype('<i4'))
    S.append(dict(name=s['name'],n=len(q[0]),v=put(q[0]),nm=put(q[1]),uv=put(q[2]),uv2=put(q[3]),c=put(q[4]),i=put(q[5])))
J['surfaces']=S;J['collision']=put(get(J['collision'],'<f4',9))
for k in('lightmap','env'):o,l=J[k]['d'];J[k]['d']=put(np.frombuffer(b,'u1',l,o))
J['tris'][0]-=cnt;open(f'{out}/z_southgate.bin','wb').write(O);json.dump(J,open(f'{out}/z_southgate.json','w'));print('z_southgate 줄어든 삼각형',cnt)
