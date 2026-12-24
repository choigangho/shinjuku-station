"""큰 구역 파일 하나를 작업 구역 여러 개로 자른다. 겉모습은 바꾸지 않는다(구운 빛은 텍셀 그대로 새 라이트맵으로 옮긴다).
쓰는 법: python3 tools/split.py game/data [구역...]      구역을 적지 않으면 아직 안 자른 구역을 모두
  z_ogado:N5 처럼 적으면 그 작업 구역의 파일만 바꾸고 나머지 작업 구역(다른 스레드가 고친 것)은 그대로 둔다
굽기 -> split.py -> lift.py(또는 lift.py split) -> instance.py -> surf/place.py -> stream.py
 z_jrp15.json      묶음의 머리: 길, 등, 기둥, 외곽과 units(작업 구역 파일 이름들). 모형은 없다
 z_jrp15_P1.json/.bin  작업 구역 하나. 스스로 온전한 구역 파일이고 group에 묶음 이름이 있다. 거울, 걷기 검사, look은 묶음이 함께 쓴다
 z_ogado_far       걷는 곳에서 멀리 있는 배경. 그 묶음의 작업 구역이 함께 쓴다
자르는 선은 아래 CUT. 좌표는 지도 좌표(x 동쪽, y 북쪽, 원점 JR 신주쿠역), 지은 높이.
크기가 SMALL보다 작은 덩어리(기둥, 소품)는 자르지 않고 가운데가 있는 쪽에 통째로 둔다. 선에 걸친 큰 면만 선을 따라 둘로 나눈다."""
import os,sys,json,numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
SMALL=3.                                                # m
CORE=30.                                                # 묶음의 외곽에서 이보다 먼 것은 배경(stream.py의 CORE와 같다)
FAR_MIN=4000                                            # 배경이 이보다 적으면 따로 떼지 않는다
MID={"z_jrp15": [[[-43.7, 21.3], [-48.1, 57.3], [-50.0, 77.3], [-52.4, 105.3], [-54.4, 157.3], [-54.5, 173.3]], [[-28.0, 21.3], [-31.3, 57.3], [-32.9, 77.3], [-35.1, 105.3], [-38.4, 157.3], [-39.1, 173.3]], [[-12.5, 21.3], [-13.9, 57.3], [-16.8, 77.3], [-19.0, 105.3], [-23.0, 157.3], [-24.2, 173.3]], [[4.5, 21.3], [2.8, 57.3], [-0.1, 77.3], [-2.4, 105.3], [-7.3, 157.3], [-9.1, 173.3]]], "z_jrp7s": [[[-25.7, -78.0], [-29.8, -58.0], [-33.0, -42.0], [-36.1, -26.0], [-39.0, -10.0], [-43.3, 18.0]], [[-12.3, -78.0], [-16.4, -58.0], [-19.3, -42.0], [-22.0, -26.0], [-24.3, -10.0], [-27.7, 18.0]], [[0.4, -78.0], [-3.4, -58.0], [-5.9, -42.0], [-8.0, -26.0], [-9.8, -10.0], [-12.6, 18.0]], [[14.9, -78.0], [11.9, -58.0], [9.9, -42.0], [8.2, -26.0], [6.7, -10.0], [4.4, 18.0]]]}                       # JR 승강장 사이(두 선로의 가운데)를 지나는 선
def jr(f):
    m=[np.array(q) for q in MID[f]];return lambda x,y:sum((x>np.interp(y,q[:,1],q[:,0])).astype(int) for q in m)
# 묶음: (작업 구역 이름들, 자리 -> 몇째 구역, 자르는 선들 [a,b,c]: ax+by=c, 뒤의 넷은 선이 쓰이는 범위 x0,x1,y0,y1)
X=lambda c,y0=-1e4,y1=1e4:(1,0,c,-1e4,1e4,y0,y1)
Y=lambda c,x0=-1e4,x1=1e4:(0,1,c,x0,x1,-1e4,1e4)
def S(*c):return lambda x,y:np.select(c_(c,x,y),range(len(c)),len(c))
def c_(c,x,y):return [f(x,y) for f in c]
PN=[('P1','JR 15·16번선 승강장'),('P2','JR 13·14번선 승강장'),('P3','JR 11·12번선 승강장'),('P4','JR 9·10번선 승강장'),('P5','JR 7·8번선 승강장')]
BL=lambda y:-148.404+.1816*y                            # 서쪽 광장과 역 콘코스를 가르는 건물선
CUT={
'plaza':([('W1','메트로 서쪽 개찰구와 광장 쪽 통로'),('W3','서쪽 지하광장 북쪽'),('W4','서쪽 지하광장 남쪽'),('W5','JR 서쪽 개찰구 앞'),('W6','오다큐 지하 개찰구'),('W7','게이오 서쪽 출구 통로'),('W8','게이오 콩코스')],
  S(lambda x,y:(y>=270)|((y>=231)&(x>-104)),lambda x,y:(x<=BL(y))&(y>=196),lambda x,y:(x<=BL(y))&(y>=160),lambda x,y:(x>BL(y))&(y>=160),lambda x,y:(x>-112)&(y>=80),lambda x,y:(x<=-112)&(y>=108)),
  [Y(270,x1=-104),X(-104,231,270),Y(231,x0=-104),Y(196,x1=-98),(1,-.1816,-148.404,-1e4,1e4,160,231),Y(160),X(-112,80,160),Y(108,x1=-112),Y(80,x0=-112)]),
'keio_b2':([('K1','게이오 승강장 북쪽'),('K2','게이오 승강장 남쪽과 남쪽 홀')],S(lambda x,y:y>=45),[Y(45)]),
'jr_north':([('J1','JR 북쪽 통로'),('J2','동쪽 개찰구와 동쪽 콘코스'),('J3','JR 중앙 통로'),('J4','JR 서쪽 통로와 중앙 서쪽 홀')],
  S(lambda x,y:(y>=160)&(x<27),lambda x,y:((y>=160)&(x>=27))|((x>=39)&(y>=122)),lambda x,y:(y<160)&(x>=2)),[X(27,160),Y(160,x1=39),X(39,122,160),Y(122,x0=39),X(2,-1e4,160)]),
'z_jrp15':(PN,jr('z_jrp15'),[]),'z_jrp7s':(PN,jr('z_jrp7s'),[]),
'z_jrsouth':([('S1','JR 남쪽 콩코스'),('S2','JR 남쪽 출구 개찰구 바깥'),('S3','JR 남쪽 동쪽 콩코스와 개찰구')],S(lambda x,y:(x<20)&(y>=-19),lambda x,y:x<20),[X(20),Y(-19,x1=20)]),
'z_southgate':([('S4','고슈카이도 서쪽'),('S5','고슈카이도 동쪽'),('S6','신남쪽 개찰구 서쪽 갑판'),('S7','신남쪽 개찰구 홀')],
  S(lambda x,y:(y-.22*x>-84)&(x<15),lambda x,y:y-.22*x>-84,lambda x,y:x<22),[(-.22,1,-84,-1e4,1e4,-1e4,1e4),X(15,-81),X(22,y1=-79)]),
'z_terrace':([('T1','신남쪽 바깥 갑판 서쪽'),('T5','신남쪽 바깥 갑판 동쪽'),('T2','서던테라스 북쪽'),('T3','서던테라스 남쪽과 다리'),('T4','다리 건너 동쪽 산책로')],
  S(lambda x,y:(x>-22)&(x<=40)&(y>-215),lambda x,y:(x>40)&(x<=104)&(y>-215),lambda x,y:(x<=60)&(y>-270),lambda x,y:(y<=-270)&(x<118)),[X(-22,-215),X(40,-215),X(104,-215),Y(-215,x1=104),X(60,-270,-215),Y(-270),X(118,y1=-270)]),
'z_busterm3':([('B1','버스터미널 3층 북쪽'),('B2','버스터미널 3층 남쪽')],S(lambda x,y:y>=-128),[Y(-128)]),
'z_eastground':([('E1','동쪽 출구 광장 북쪽과 입구 홀'),('E2','동쪽 출구 가운데 길'),('E3','동쪽 출구 광장 남쪽')],S(lambda x,y:y>=245,lambda x,y:y>=190),[Y(245),Y(190)]),
'z_shindori':([('E4','신주쿠도리 서쪽'),('E5','신주쿠도리 가운데'),('E6','신주쿠도리 동쪽'),('E7','신주쿠산초메 교차로')],S(lambda x,y:x<185,lambda x,y:x<275,lambda x,y:x<355),[X(185),X(275),X(355)]),
'z_kabukist':([('N1','가부키초로 가는 거리 남쪽'),('N2','야스쿠니도리 건널목'),('N3','가부키초 입구')],S(lambda x,y:y<402,lambda x,y:y<462),[Y(402),Y(462)]),
'z_ogado':([('N4','서쪽 출구 북쪽 길'),('N5','오모이데요코초'),('N6','철길 밑 굴다리')],S(lambda x,y:x<-127,lambda x,y:x<-60),[X(-127),X(-60)]),
'z_westground':([('G1','서쪽 지상 버스 광장'),('G2','서쪽 지상 동쪽 보도'),('G3','서쪽 지상 남쪽과 지상 개찰구')],S(lambda x,y:(y>=212)&(x<-124),lambda x,y:y>=180),[Y(212,x1=-124),X(-124,212),Y(180)]),
'z_odakyu_1f':([('O1','오다큐 지상 개찰구 안쪽'),('O2','오다큐 지상 승강장 북쪽'),('O3','오다큐 지상 승강장 남쪽')],S(lambda x,y:y>=100,lambda x,y:y>=10),[Y(100),Y(10)]),
'z_odakyu':([('O4','오다큐 지하 콩코스와 승강장 북쪽'),('O5','오다큐 지하 승강장 남쪽')],S(lambda x,y:y>=0),[Y(0)]),
'z_keiomall':([('M1','게이오몰 북쪽'),('M2','게이오몰 가운데'),('M3','게이오몰 남쪽 광장')],S(lambda x,y:y>=38,lambda x,y:y>=-73),[Y(38),Y(-73)]),
'z_tochowalk':([('M4','도청 보행로 동쪽'),('M5','도청 보행로 가운데'),('M6','도청 보행로 서쪽')],S(lambda x,y:x>=-238,lambda x,y:x>=-395),[X(-238),X(-395)]),
'z_subnade':([('D1','서브나드 서쪽'),('D2','서브나드 가운데'),('D3','서브나드 동쪽'),('D4','계단 광장과 연결 통로')],
  S(lambda x,y:(x<45)&(y>=385),lambda x,y:(x<150)&(y>=385),lambda x,y:((x>=150)&(y>=365))|(x>=195)),[X(45,385),X(150,365),Y(385,x1=150),Y(365,150,195),X(195,y1=365)]),
'z_marunouchi_up':([('U1','마루노우치 동서 통로 서쪽'),('U2','마루노우치 개찰구와 동쪽 계단')],S(lambda x,y:x<26),[X(26)]),
'z_sanchome_up':([('U4','산초메 지하 통로 서쪽'),('U5','산초메 개찰층 서쪽'),('U12','산초메 개찰층 동쪽')],S(lambda x,y:x<235,lambda x,y:x<318),[X(235),X(318)]),
'z_s3fuku_up':([('U7','후쿠토신선 개찰층 북쪽'),('U8','후쿠토신선 통로 남쪽과 서쪽')],S(lambda x,y:y>=20),[Y(20)]),
}
def inside(P,poly):                                     # 점이 다각형 안인가
    r=np.zeros(len(P),bool);q=np.array(poly);p=np.roll(q,1,0)
    for (x0,y0),(x1,y1) in zip(p,q):
        m=(y0>P[:,1])!=(y1>P[:,1]);r^=m&(P[:,0]<(x1-x0)*(P[:,1]-y0)/((y1-y0) or 1e-12)+x0)
    return r
def clip(V,T,L):
    """V: (n,k) 점마다의 값(앞의 셋은 Godot 자리), T: 자를 세모. 선 L로 나눈 세모를 돌려준다"""
    a,b,c,x0,x1,y0,y1=L;P=V[T];x,y=P[...,0]-120,200-P[...,2];d=a*x+b*y-c;d=np.where(abs(d)<2e-3,0,d);m=(d.min(1)<0)&(d.max(1)>0)&(x.max(1)>x0)&(x.min(1)<x1)&(y.max(1)>y0)&(y.min(1)<y1)
    if not m.any():return V,T,np.arange(len(T))
    new=[];tri=[];own=[];n=len(V);seen={}
    def at(i,j,di,dj):                                  # 변 하나는 한 번만 자른다(옆 세모와 같은 점)
        nonlocal n
        k=(min(i,j),max(i,j))
        if k not in seen:t=di/(di-dj);new.append(V[i]*(1-t)+V[j]*t);seen[k]=n;n+=1
        return seen[k]
    for t in np.flatnonzero(m):
        I,D=T[t],d[t];s=np.sign(D);z=np.flatnonzero(s==0)
        if len(z):k=z[0];i,j,l=I[k],I[(k+1)%3],I[(k+2)%3];q=at(j,l,D[(k+1)%3],D[(k+2)%3]);tri+=[(i,j,q),(i,q,l)];own+=[t,t]
        else:
            k=int(np.flatnonzero(s!=np.sign(s.sum()))[0]);i,j,l=I[k],I[(k+1)%3],I[(k+2)%3];p,q=at(i,j,D[k],D[(k+1)%3]),at(i,l,D[k],D[(k+2)%3]);tri+=[(i,p,q),(p,j,l),(p,l,q)];own+=[t]*3
    k=np.flatnonzero(~m);return np.r_[V,np.array(new)],np.r_[T[k],np.array(tri,int)],np.r_[k,np.array(own,int)]
def comps(n,T):
    return connected_components(csr_matrix((np.ones(2*len(T),bool),(np.r_[T[:,0],T[:,0]],np.r_[T[:,1],T[:,2]])),shape=(n,n)),False)[1]
def pack(w,h):                                          # 네모들을 가로 4096에 줄지어 놓는다
    W=4096;o=np.argsort(-h,kind='stable');X_=np.zeros(len(w),int);Y_=np.zeros(len(w),int);x=y=r=0
    for i in o:
        if x+w[i]>W:y+=r;x=r=0
        r=max(r,h[i]);X_[i],Y_[i]=x,y;x+=w[i]
    H=max(64,-(-(y+r)//4)*4);return X_,Y_,W,H
def split(D,f,only=()):
    names,who,lines=CUT[f];J=json.load(open(D+f+'.json'));b=np.memmap(D+f+'.bin','u1','r');g=lambda a,t,k:np.frombuffer(b[a[0]:sum(a)].tobytes(),t).reshape(-1,k)
    M,ID,TT=len(names),[f+'_'+a for a,_ in names],[t for _,t in names];L=J['lightmap'];lw,lh=L['w'],L['h'];lm=g(L['d'],'<u2',4).reshape(lh,lw,4)
    ol=np.array(J['outline'],float);cx=np.r_[ol.min(0)-CORE,ol.max(0)+CORE]
    def owner(V,T,cp,small,far):                        # 세모마다의 주인. M은 배경
        c=V[:,:3][T].mean(1);q=c.copy();k=cp[T[:,0]];cen=np.zeros((cp.max()+1,3));n=np.bincount(k,minlength=len(cen));
        for i in range(3):cen[:,i]=np.bincount(k,c[:,i],len(cen))/np.maximum(n,1)
        s=small[k];q[s]=cen[k[s]];w=who(q[:,0]-120,200-q[:,2]);w=np.asarray(w).astype(int)
        if far is not None:w=np.where(far,M,w)
        return w
    SF=[];nf=0
    for s in J['surfaces']:
        V=np.c_[g(s['v'],'<f4',3),g(s['nm'],'<f4',3),g(s['uv'],'<f4',2),g(s['uv2'],'<f4',2),g(s['c'],'u1',4)].astype(float);T=g(s['i'],'<i4',3).astype(int)
        cp=comps(len(V),T) if len(T) else np.zeros(len(V),int);k=cp;lo=np.full((cp.max()+1,2),1e9);hi=-lo;np.minimum.at(lo,k,V[:,[0,2]]);np.maximum.at(hi,k,V[:,[0,2]]);small=(hi-lo).max(1)<=SMALL
        c=V[T].mean(1)[:,[0,2]];e=np.ptp(V[T][...,[0,2]],axis=1).max(1);far=(e>48)|(c<cx[:2]).any(1)|(c>cx[2:]).any(1);SF.append([s['name'],V,T,cp,small,far]);nf+=far.sum()
    far_on=nf>=FAR_MIN;nm=ID+([f+'_far'] if far_on else []);out=[[] for _ in nm]
    for name,V,T,cp,small,far in SF:
        if not len(T):continue
        for l in lines:
            big=~small[cp[T[:,0]]]&~(far if far_on else np.zeros(len(T),bool));V2,B,own=clip(V,T[big],l)
            if len(V2)>len(V):
                add=np.zeros(len(V2)-len(V),int);R=np.flatnonzero(big)[own];cp=np.r_[cp,add]          # 새 점의 덩어리는 그 점을 쓰는 세모에서
                q=B>=len(V);cp[B[q]]=cp[np.repeat(T[R][:,:1],3,1)[q]];T,far=np.r_[T[~big],B],np.r_[far[~big],far[R]];V=V2
        w=owner(V,T,cp,small,far if far_on else None)
        for i in range(len(nm)):
            t=T[w==i]
            if len(t):u,r=np.unique(t.ravel(),return_inverse=True);out[i].append((name,V[u],r.reshape(-1,3)))
    C=g(J['collision'],'<f4',3).astype(float);T=np.arange(len(C)).reshape(-1,3)
    big=np.ptp(C[T][...,[0,2]],axis=1).max(1)>.6;A,Bt=T[~big],T[big];V=C
    for l in lines:V,Bt,_=clip(V,Bt,l)
    T=np.r_[A,Bt];c=V[T].mean(1);cw=np.asarray(who(c[:,0]-120,200-c[:,2])).astype(int);tot=0
    for i,n in enumerate(nm):
        buf=bytearray();ds=[];ch=[];off=[]
        for name,V1,T1 in out[i]:                       # 라이트맵: 이어진 덩어리마다 쓰는 네모를 떠서 새로 놓는다
            use=V1[:,8]>-.5;px=V1[:,8:10]*[lw,lh];k=comps(len(V1),T1);m=k.max()+1;lo=np.full((m,2),1e9);hi=-lo;np.minimum.at(lo,k[use],px[use]);np.maximum.at(hi,k[use],px[use]);on=lo[:,0]<1e8
            a=np.maximum(np.floor(lo-.5).astype(float),0);z=np.minimum(np.ceil(hi+.5),[lw,lh]);a[~on]=0;z[~on]=0;ch.append((a.astype(int),z.astype(int),k,use))
        a=np.concatenate([c[0] for c in ch]);z=np.concatenate([c[1] for c in ch]);wh=z-a
        uq,iv=np.unique(np.c_[a,wh],axis=0,return_inverse=True);iv=iv.ravel();px,py,W,H=pack(uq[:,2],uq[:,3])      # 같은 네모를 쓰는 덩어리는 하나로
        assert H<=16384,(n,H);nl=np.zeros((H,W,4),'<u2');nl[...,3]=0x3c00
        for (x,y,w_,h_),X1,Y1 in zip(uq,px,py):nl[Y1:Y1+h_,X1:X1+w_]=lm[y:y+h_,x:x+w_]
        def put(q):o=len(buf);buf.extend(np.ascontiguousarray(q).tobytes());return [o,len(buf)-o]
        o=0
        for (name,V1,T1),(a1,z1,k,use) in zip(out[i],ch):
            j=iv[o:o+len(a1)][k];o+=len(a1);uv2=V1[:,8:10].copy();sh=np.stack([px[j],py[j]],1)-uq[j,:2];uv2[use]=((V1[:,8:10]*[lw,lh]+sh)/[W,H])[use];F=lambda q:q.astype('<f4')
            ds.append(dict(name=name,n=len(V1),v=put(F(V1[:,:3])),nm=put(F(V1[:,3:6])),uv=put(F(V1[:,6:8])),uv2=put(F(uv2)),c=put(np.clip(np.round(V1[:,10:]),0,255).astype('u1')),i=put(T1.astype('<i4'))));tot+=len(T1)
        P=np.concatenate([v[:,[0,2]] for _,v,_ in out[i]]);P=np.clip(P,cx[:2],cx[2:]);mine=lambda q:len(q)>0 and int(who(np.array([q[0]-120]),np.array([200-q[1]]))[0])==i
        N=dict(group=f,title=(names[i][1] if i<M else (J.get('zone') or {}).get('title',f)+'의 먼 배경'),parts=[],zone=J.get('zone'),route=J.get('route',[]),lamps=[q for q in J.get('lamps',[]) if mine([q[0],q[2]])],columns=[q for q in J.get('columns',[]) if mine(q)],raised=J.get('raised',[]),
            solids=[q for q in J.get('solids',[]) if mine(np.mean(q,0).tolist())],outline=J['outline'],extra=J.get('extra',[]),box=[float(q) for q in np.r_[P.min(0),P.max(0)]],tris=[int(sum(len(t) for *_,t in out[i])),0],surfaces=ds)
        N['collision']=put(V[T[cw==i]].reshape(-1,3).astype('<f4'));N['lightmap']=dict(w=int(W),h=int(H),d=put(nl));N['env']=dict(J['env'],d=put(g(J['env']['d'],'u1',1)))
        key=n.split(f+'_')[1]
        if only and key not in only:continue
        open(D+n+'.bin','wb').write(buf);json.dump(N,open(D+n+'.json','w'),ensure_ascii=False);print(f"{n:22s} 세모 {N['tris'][0]:7d} 충돌 {int((cw==i).sum()):6d} 라이트맵 {W}x{H} {len(buf)/1e6:6.1f}MB",flush=True)
    n0=sum(s['i'][1]//12 for s in J['surfaces']);H_={k:v for k,v in J.items() if k not in('surfaces','collision','lightmap','env')};H_['units']=nm;print(f'{f}: 세모 {n0} -> {tot}, 충돌면 {len(C)//3} -> {len(T)}')
    json.dump(H_,open(D+f+'.json','w'),ensure_ascii=False);surf(D,f,nm,who,M,only);os.remove(D+f+'.bin')
def surf(D,f,nm,who,M,only=()):
    """데칼과 때 띠도 놓인 자리 그대로 나눈다"""
    p=D+'surf/'+f
    if not os.path.exists(p+'.json'):return
    J=json.load(open(p+'.json'));b=np.fromfile(p+'.bin','u1');g=lambda a,t,k:b[a[0]:sum(a)].view(t).reshape(-1,k)
    for i,n in enumerate(nm[:M]):
        if only and n.split(f+'_')[1] not in only:continue
        buf=bytearray();N=dict(decals=[],strips=[],count={})
        def put(q):o=len(buf);buf.extend(np.ascontiguousarray(q).tobytes());return [o,len(buf)-o]
        for d in J['decals']:
            q=g(d['d'],'<f4',20);q=q[np.asarray(who(q[:,3]-120,200-q[:,11]))==i]
            if len(q):N['decals'].append(dict(d,n=len(q),d=put(q)))
        for s in J['strips']:
            v=g(s['v'],'<f4',3);t=g(s['i'],'<i4',6);c=v[t[:,[0,1,2,4]]].mean(1);t=t[np.asarray(who(c[:,0]-120,200-c[:,2]))==i]
            if len(t):u,r=np.unique(t.ravel(),return_inverse=True);N['strips'].append(dict(s,v=put(v[u]),nm=put(g(s['nm'],'<f4',3)[u]),uv=put(g(s['uv'],'<f4',2)[u]),c=put(g(s['c'],'<f4',4)[u]),i=put(r.astype('<i4'))))
        open(D+'surf/'+n+'.bin','wb').write(buf);json.dump(N,open(D+'surf/'+n+'.json','w'),separators=(',',':'))
    os.remove(p+'.bin');os.remove(p+'.json')
if __name__=='__main__':
    D=sys.argv[1].rstrip('/')+'/'
    for f in sys.argv[2:] or CUT:
        f,_,only=f.partition(':')
        if os.path.exists(D+f+'.bin'):split(D,f,only.split(',') if only else ())
        else:print(f,'이미 나뉘어 있음')
