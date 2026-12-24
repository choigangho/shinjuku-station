"""새로 구운 바닥에서, 빛 점이 바닥 밑에 묻혀 까맣게 나온 정점을 둘레의 밝은 값으로 메운다. 모양은 바꾸지 않는다.
쓰는 법: python3 fix_black.py <data 폴더> <구역> <재질,재질...>"""
import json,sys,numpy as np
from scipy.spatial import cKDTree
D,UN,MT=sys.argv[1].rstrip('/')+'/',sys.argv[2],sys.argv[3].split(',');J=json.load(open(D+UN+'.json'));b=np.fromfile(D+UN+'.bin','u1');P,E,at=[],[],[]
g=lambda a,t,k:b[a[0]:a[0]+a[1]].view(t).reshape(-1,k)
for i,s in enumerate(J['surfaces']):
    if s['name'] not in MT:continue
    v,n,u,c=g(s['v'],'<f4',3),g(s['nm'],'<f4',3),g(s['uv2'],'<f4',2),g(s['c'],'u1',4);k=np.where((u[:,0]<-.5)&(n[:,1]>.8))[0];P.append(v[k]);E.append((c[k,:3]/255.)**2*16);at+=[(i,j) for j in k]
P,E=np.concatenate(P),np.concatenate(E);l=E.mean(1);T=cKDTree(P);m=0
for q,(i,j) in enumerate(at):
    if l[q]>.35:continue
    k=np.array(T.query_ball_point(P[q],2.2));r=l[k];ok=r>.35
    if ok.sum()<4 or l[q]>.22*np.median(r[ok]):continue
    s=J['surfaces'][i];e=np.median(E[k[ok]],0);b[s['c'][0]+4*j:s['c'][0]+4*j+3]=np.round(np.sqrt(np.clip(e,0,16)/16)*255).astype('u1');m+=1
L=J['lightmap'];W,H=L['w'],L['h'];lm=b[L['d'][0]:sum(L['d'])].view('<f2').reshape(H,W,4);C,U,A=[],[],[]          # 라이트맵을 쓰는 세모: 거의 빛이 없는 작은 세모의 텍셀을 메움
for s in J['surfaces']:
    if s['name'] not in MT:continue
    v,n,u,f=g(s['v'],'<f4',3),g(s['nm'],'<f4',3),g(s['uv2'],'<f4',2),g(s['i'],'<i4',3);f=f[(u[f[:,0],0]>-.5)&(n[f[:,0],1]>.8)];C.append(v[f]);U.append(u[f]*[W,H])
if C:
    C,U=np.concatenate(C),np.concatenate(U);ar=np.linalg.norm(np.cross(C[:,1]-C[:,0],C[:,2]-C[:,0]),axis=1)/2;w=np.array([[1,1,1],[4,1,1],[1,4,1],[1,1,4]],float);w/=w.sum(1,keepdims=True)
    q=np.einsum('ab,nbk->nak',w,U);e=lm[np.clip(q[...,1].astype(int),0,H-1),np.clip(q[...,0].astype(int),0,W-1),:3].astype('f4');l=e.mean(2).max(1);c=C.mean(1);T=cKDTree(c);m2=0
    for t in np.where((ar<9)&(l<np.where(ar<.8,.8,.3))&(ar>.002))[0]:
        k=np.array(T.query_ball_point(c[t],5.));k=k[l[k]>.35]
        if len(k)<3 or l[t]>(.35 if ar[t]<.8 else .12)*np.median(l[k]):continue
        r=np.median(e[k].reshape(-1,3),0);a=U[t];x0,y0=np.floor(a.min(0)-1.5).astype(int);x1,y1=np.ceil(a.max(0)+1.5).astype(int);yy,xx=np.mgrid[max(y0,0):min(y1,H),max(x0,0):min(x1,W)];d=np.inf*np.ones(xx.shape)
        o=np.sign(np.cross(np.r_[a[1]-a[0],0],np.r_[a[2]-a[0],0])[2]);d=np.min([o*((b_[0]-a_[0])*(yy+.5-a_[1])-(b_[1]-a_[1])*(xx+.5-a_[0]))/max(np.hypot(*(b_-a_)),1e-6) for a_,b_ in((a[0],a[1]),(a[1],a[2]),(a[2],a[0]))],0);z=(d>-1.2)&(lm[yy,xx,:3].astype('f4').mean(-1)<.35*r.mean());lm[yy[z],xx[z],:3]=r;m2+=1
    print(UN,'라이트맵 세모',len(ar),'메운 것',m2)
b.tofile(D+UN+'.bin');print(UN,'바닥 정점',len(l),'메운 것',m)
