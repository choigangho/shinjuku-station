"""환승 통로를 잇기 위해 이웃 구역 둘의 막힌 벽을 뺀다. 다시 굽지 않는다. 두 번 돌려도 된다.
  keio_b2: 3번선 승강장 남쪽 끝 벽, 그 남쪽 선로 옆의 임시 콘크리트 벽, 통로가 지나는 자리의 선로 공간 끝 벽
  z_shinsen_b1: 개찰층 홀 북동쪽 벽(s 40, n 2.6~7.5)과 거기 붙은 게시물 둘. 남는 벽 1m는 z_keiotrans가 다시 만든다
쓰는 법: python3 open_transfer.py <data 폴더> [저장할 폴더]"""
import sys,json,os
import numpy as np
src=sys.argv[1];dst=sys.argv[2] if len(sys.argv)>2 else src
an=np.radians(16.35);O=np.array([-85.1,-96.15]);ES=np.array([-np.cos(an),-np.sin(an)]);EN=np.array([-np.sin(an),np.cos(an)])
A,B=np.array([-121.70,-51.02]),np.array([-116.83,-50.54]);L=np.hypot(*(B-A));d=(B-A)/L;n=np.array([-d[1],d[0]])
def keio(name,T):
    q=T[...,:2]-A;t=q@d;h=q@n;end=(np.abs(h)<.035).all(1)&(t>-.06).all(1)&(t<L+.03).all(1)&np.isin(name,('panelw','mbase','steel','충돌'))
    c=T.mean(1)
    if name=='bwall':return end|((T[...,1].max(1)<-50.55)&(T[...,2].min(1)<-4.9)|(T[...,1].max(1)<-50.55)&(np.ptp(T[...,2],axis=1)>1.))&(c[:,0]<-113.5)&(c[:,0]>-117.5)
    if name=='bcave':return (np.ptp(T[...,2],axis=1)>1.)&(c[:,1]<-75.8)&(c[:,0]>-121.5)&(c[:,0]<-116.09)
    return end
def shin(name,T):
    q=T[...,:2]-O;s=q@ES;m=q@EN;return (np.abs(s-40.)<.06).all(1)&(m>2.58).all(1)&(m<7.52).all(1)
def run(zone,fn):
    j=json.load(open(f'{src}/{zone}.json'));b=bytearray(open(f'{src}/{zone}.bin','rb').read());g=lambda v,t:np.frombuffer(b,t,count=v[1]//4,offset=v[0]).copy();mp=lambda V:np.stack([V[...,0]-120,200-V[...,2],V[...,1]],-1)
    for s in j['surfaces']:
        V=g(s['v'],'<f4').reshape(-1,3);I=g(s['i'],'<i4').reshape(-1,3);k=fn(s['name'],mp(V[I]))
        if k.any():I=I[~k];b[s['i'][0]:s['i'][0]+I.nbytes]=I.astype('<i4').tobytes();s['i']=[s['i'][0],I.nbytes];print(zone,s['name'],'뺀 삼각형',int(k.sum()))
    C=g(j['collision'],'<f4').reshape(-1,3,3);k=fn('충돌',mp(C))
    if k.any():C=C[~k];b[j['collision'][0]:j['collision'][0]+C.nbytes]=C.astype('<f4').tobytes();j['collision']=[j['collision'][0],C.nbytes];print(zone,'충돌면 뺀 삼각형',int(k.sum()))
    open(f'{dst}/{zone}.bin','wb').write(b);json.dump(j,open(f'{dst}/{zone}.json','w'))
if __name__=='__main__':run('keio_b2',keio);run('z_shinsen_b1',shin)
