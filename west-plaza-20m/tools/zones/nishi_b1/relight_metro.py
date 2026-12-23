"""메트로 서쪽 통로(plaza)의 북서쪽 끝만 새 빛으로 바꾼다. 본체를 모두 다시 굽지 않고, 그 자리만 구운 결과를 저장된 plaza.bin에 옮겨 넣음.
먼저: tools/metro.py에 '북서쪽 끝' 등 두 줄이 있는 상태로 build.py를 돌리고, BAKE_FULL=1 BAKE_BOX=-140,-80,266,302 python3 bake.py .5
쓰는 법: WORK=<위의 결과 폴더> python3 relight_metro.py <plaza가 있는 data 폴더> <저장할 폴더>   (모양이 저장된 것과 다르면 멈춤)"""
import json,sys,os,pickle,shutil
import numpy as np
src,out=sys.argv[1:3];assert os.path.realpath(src)!=os.path.realpath(out);J=json.load(open(src+'/plaza.json'));b=bytearray(open(src+'/plaza.bin','rb').read())
D=pickle.load(open(os.environ['WORK']+'/scene.pkl','rb'));K=pickle.load(open(os.environ['WORK']+'/bake.pkl','rb'));A=4096
def weight(p):
    """옮길 비율. 가운데는 1, 가장자리 4m에서 0으로 줄어 옛 빛과 이어짐. 지하 1층 높이만"""
    x,y,z=p[...,0],p[...,1],p[...,2];return np.clip((x+130)/4,0,1)*np.clip((-90-x)/4,0,1)*np.clip((y-279)/6,0,1)*((z>-2.6)&(z<1.6)&(y<301.5))
H=J['lightmap']['h'];o,l=J['lightmap']['d'];L=np.frombuffer(b,'<f2',l//2,o).reshape(H,A,4).astype('f4');N=K['lm'][0];assert N.shape[:2]==(H,A),(N.shape,H);w=np.zeros((H,A),'f4')
for x,y,cw,ch,P,_ in D['charts']:
    if y<A:q=weight(np.asarray(P).reshape(ch,cw,3));q.max()>0 and w.__setitem__((slice(y,y+ch+1),slice(x,x+cw+1)),np.pad(q,((0,1),(0,1)),'edge')[:max(0,H-y),:max(0,A-x)])
e=(w>0)&(w<.3);print('가장자리 비교(옛 빛, 새 빛)',L[e][:,:3].mean(0).round(3),N[e].mean(0).round(3),'칸',int((w>0).sum()),'가운데',L[w>.9][:,:3].mean(0).round(3),N[w>.9].mean(0).round(3))
L[...,:3]+=(np.nan_to_num(N)-L[...,:3])*w[...,None];b[o:o+l]=L.astype('<f2').tobytes()
S={s['name']:s for s in J['surfaces']};k=0
for m,n in zip(K['names'],K['lens']):
    base,_,q=m.partition('|');k+=n
    if int(q or 0) or base not in S:continue
    s=S[base];v=D['mesh'][m]['v'];g=np.frombuffer(b,'<f4',s['v'][1]//4,s['v'][0]).reshape(-1,3);assert len(g)==n and np.abs(g-np.c_[v[:,0]+120,v[:,2],200-v[:,1]]).max()<2e-3,('모양이 다름',m)
    f=weight(v)
    if f.max()>0:c=np.frombuffer(b,'u1',s['c'][1],s['c'][0]).reshape(-1,4).copy();c[:,:3]=np.round(c[:,:3]+(np.sqrt(np.clip(K['vc'][k-n:k]/16,0,1))*255-c[:,:3])*f[:,None]);b[s['c'][0]:s['c'][0]+s['c'][1]]=c.tobytes()
os.makedirs(out,exist_ok=True);open(out+'/plaza.bin','wb').write(b);shutil.copy(src+'/plaza.json',out+'/plaza.json');print('저장',out)
