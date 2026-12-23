"""저장된 구역 .bin에서 네모 안에 든 벽을 잘라 낸다. 다시 굽지 않는다. 네모 안의 세모는 빼고, 걸친 세모는 네모 바깥 부분만 남긴다(색과 그림 자리는 이어서 계산). 두 번 돌려도 된다.
run(원본 폴더, 저장할 폴더, 구역, 원점, a축 방향, 네모 목록). 네모는 (a0,a1,n0,n1,z0,z1)이고 a축은 동쪽 쪽, n축은 a축에서 왼쪽(북쪽 쪽), 높이는 지은 높이"""
import json,os
import numpy as np
def P6(b):a0,a1,n0,n1,z0,z1=b;return [((1,0,0),a0),((-1,0,0),-a1),((0,1,0),n0),((0,-1,0),-n1),((0,0,1),z0),((0,0,-1),-z1)]
def split(P,A,b):
    """다각형 P(좌표와 딸린 값 A)를 네모 b의 바깥 조각들로 나눈다. 안쪽 조각은 버린다"""
    out=[]
    for nn,d in P6(b):
        s=P@np.array(nn,float)-d;I=[];J=[];n=len(P)
        for i in range(n):
            j=(i+1)%n
            (I if s[i]>=0 else J).append((P[i],A[i]))
            if (s[i]>=0)!=(s[j]>=0):t=s[i]/(s[i]-s[j]);q=(P[i]+(P[j]-P[i])*t,A[i]+(A[j]-A[i])*t);I.append(q);J.append(q)
        if len(J)>2:out.append((np.array([p for p,_ in J]),np.array([a for _,a in J])))
        if len(I)<3:return out,False
        P=np.array([p for p,_ in I]);A=np.array([a for _,a in I])
    return out,True
def loc(V,O,EX,EN):q=np.stack([V[...,0]-120,200-V[...,2]],-1)-O;return np.stack([q@EX,q@EN,V[...,1]],-1)
def back(L,O,EX,EN):q=O+L[...,:1]*EX+L[...,1:2]*EN;return np.stack([q[...,0]+120,L[...,2],200-q[...,1]],-1)
def touch(L,b):lo,hi=L.min(1),L.max(1);return (hi[:,0]>b[0]+1e-4)&(lo[:,0]<b[1]-1e-4)&(hi[:,1]>b[2]+1e-4)&(lo[:,1]<b[3]-1e-4)&(hi[:,2]>b[4]+1e-4)&(lo[:,2]<b[5]-1e-4)
def cut(L,A,BOX):
    """세모 목록 L(n,3,3)과 딸린 값 A(n,3,k). 돌려주는 값: 남길 것, 새 세모"""
    keep=np.ones(len(L),bool);NL,NA=[],[]
    for b in BOX:
        for i in np.where(touch(L,b)&keep)[0]:
            o,hit=split(L[i],A[i],b)
            if not hit:continue
            keep[i]=False
            for p,a in o:
                for k in range(1,len(p)-1):
                    t=p[[0,k,k+1]]
                    if np.linalg.norm(np.cross(t[1]-t[0],t[2]-t[0]))>1e-5:NL.append(t);NA.append(a[[0,k,k+1]])
    return keep,NL,NA
def run(src,dst,z,O,EX,BOX):
    O=np.array(O,float);EX=np.array(EX,float)/np.hypot(*EX);FR=(O,EX,np.array([-EX[1],EX[0]]));j=json.load(open(f'{src}/{z}.json'));b=open(f'{src}/{z}.bin','rb').read();buf=bytearray();g=lambda v,t:np.frombuffer(b,t,v[1]//np.dtype(t).itemsize,v[0])
    def put(a):o=len(buf);buf.extend(a.tobytes());return [o,a.nbytes]
    for s in j['surfaces']:
        V=g(s['v'],'<f4').reshape(-1,3);N=g(s['nm'],'<f4').reshape(-1,3);U=g(s['uv'],'<f4').reshape(-1,2);W=g(s['uv2'],'<f4').reshape(-1,2);C=g(s['c'],'u1').reshape(-1,4);I=g(s['i'],'<i4').reshape(-1,3)
        keep,NL,NA=cut(loc(V[I],*FR),np.concatenate([N[I],U[I],W[I],C[I].astype('f4')],-1).astype(float),BOX)
        if not keep.all():
            n0=len(V);print(s['name'],'뺀 세모',int((~keep).sum()),'새 세모',len(NL));I=I[keep]
            if NL:
                P=back(np.concatenate(NL),*FR).astype('f4');A=np.concatenate(NA).astype('f4');V=np.concatenate([V,P]);N=np.concatenate([N,A[:,:3]]);U=np.concatenate([U,A[:,3:5]]);W=np.concatenate([W,A[:,5:7]]);C=np.concatenate([C,np.clip(np.round(A[:,7:]),0,255).astype('u1')]);I=np.concatenate([I,np.arange(n0,len(V)).reshape(-1,3)])
            s['n']=len(V)
        s.update(v=put(V.astype('<f4')),nm=put(N.astype('<f4')),uv=put(U.astype('<f4')),uv2=put(W.astype('<f4')),c=put(C),i=put(I.astype('<i4')))
    C=g(j['collision'],'<f4').reshape(-1,3,3);keep,NL,_=cut(loc(C,*FR),np.zeros((len(C),3,1)),BOX);print('충돌','뺀 세모',int((~keep).sum()),'새 세모',len(NL));C=np.concatenate([C[keep]]+([back(np.array(NL),*FR).astype('f4')] if NL else []));j['collision']=put(C.astype('<f4'))
    j['lightmap']['d']=put(g(j['lightmap']['d'],'u1'));j['env']['d']=put(g(j['env']['d'],'u1'))
    os.makedirs(dst,exist_ok=True);open(f'{dst}/{z}.bin','wb').write(buf);json.dump(j,open(f'{dst}/{z}.json','w'))
