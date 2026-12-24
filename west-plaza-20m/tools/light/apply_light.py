"""relight.py가 구운 빛을 구역 파일에 넣는다. 빛에 관한 것(라이트맵, 정점색, 방향 상자)만 바꾸고 나머지 바이트는 그대로 옮긴다.
쓰는 법: python3 apply_light.py <원래 data 폴더> <구역> <빛 .npz> <새 data 폴더> [sky=1 bnc=1 lamp=1 sun=1]   세기 배율(bnc: 되비친 빛), con=1 명암 폭, piv=2.5 그대로 두는 밝기, top=99 이보다 밝은 곳은 눌러 줌(햇빛 든 길이 하얗게 날아가지 않게)
굴다리 속(edge_mask.py의 DARK)에서는 예전 빛을 gain배 하고 add를 더함(사진 밝기에 맞춘 추정값). 같은 자리에 <빛>_edge.npz(edge_mask.py)가 있으면 그 무게로 예전 빛과 섞어 이웃 구역과 이어지게 한다"""
import sys,json,os,numpy as np
DD,UN,Q,OD=sys.argv[1]+'/',sys.argv[2],np.load(sys.argv[3]),sys.argv[4]+'/';w=dict(top=99.,con=1.,piv=2.5,bnc=1.,sky=1.,lamp=1.,sun=1.);w.update({k:float(v) for k,v in(a.split('=') for a in sys.argv[5:])})
J=json.load(open(DD+UN+'.json'));b=np.fromfile(DD+UN+'.bin','u1');sunc=Q['sun'][3:]
curve=lambda x:x if w['con']==1 else x*(np.maximum(x@np.array([.2126,.7152,.0722],'f4'),.03)/w['piv'])[...,None]**(w['con']-1)      # 명암 폭: 사진기처럼 어두운 곳은 더 어둡게, 밝은 곳은 더 밝게(사진에 맞춘 값)
def press(x):                                          # 밝은 끝을 누름
    y=np.maximum(x@np.array([.2126,.7152,.0722],'f4'),1e-3);t=w['top'];return x*np.where(y>t,(t+(y-t)*.35)/y,1.)[...,None].astype('f4')
EP=sys.argv[3][:-4]+'_edge.npz';EG=np.load(EP) if os.path.exists(EP) else None
A=Q['lm_dir'].astype('f4');h,W=A.shape[:2];s=Q['lm_sky'].astype('f4')*w['sky']+Q['lm_bnc'].astype('f4')*w['bnc'];H0,W0=s.shape[:2]
yy=np.clip((np.arange(h)+.5)*H0/h-.5,0,H0-1);xx=np.clip((np.arange(W)+.5)*W0/W-.5,0,W0-1);y0=yy.astype(int);x0=xx.astype(int);y1=np.minimum(y0+1,H0-1);x1=np.minimum(x0+1,W0-1);fy=(yy-y0)[:,None,None].astype('f4');fx=(xx-x0)[None,:,None].astype('f4')
up=lambda s:(s[y0][:,x0]*(1-fx)+s[y0][:,x1]*fx)*(1-fy)+(s[y1][:,x0]*(1-fx)+s[y1][:,x1]*fx)*fy
a=s[y0];a=a[:,x0]*(1-fx)+a[:,x1]*fx;c=s[y1];c=c[:,x0]*(1-fx)+c[:,x1]*fx;L=a*(1-fy)+c*fy;del a,c
L+=A[...,:3]*w['lamp']+A[...,3:]*sunc.astype('f4')*w['sun'];L=press(curve(L));
if EG is not None:q=J['lightmap'];O=np.frombuffer(b[q['d'][0]:sum(q['d'])].tobytes(),'<f2').reshape(q['h'],q['w'],4)[...,:3].astype('f4');e=EG['lm'].astype('f4')[...,None];O=up(O);O=O if 'lg' not in EG.files else O*(1+(EG['gain'][0]-1)*EG['lg'][...,None])+EG['gain'][1]*EG['lg'][...,None];L=L*e+O.astype('f4')*(1-e);del O,e
lm=np.ones((h,W,4),'<f2');lm[...,:3]=np.minimum(L,60);k=lm.view('<u2');k[...,:3]=(k[...,:3].astype('u4')+8)&0xfff0      # 끝 네 자리를 비워 .gz가 절반이 되게(차이 1% 안쪽)
v=Q['vc_sky']*w['sky']+Q['vc_bnc']*w['bnc']+Q['vc_dir'][:,:3]*w['lamp']+Q['vc_dir'][:,3:]*sunc*w['sun'];v=press(curve(v));
if EG is not None:O=np.concatenate([b[q['c'][0]:q['c'][0]+q['c'][1]].reshape(-1,4)[:,:3] for q in J['surfaces']]).astype('f4');e=EG['vc'][:,None];O=(O/255)**2*16;O=O if 'vg' not in EG.files else O*(1+(EG['gain'][0]-1)*EG['vg'][:,None])+EG['gain'][1]*EG['vg'][:,None];v=v*e+O*(1-e)
v=np.clip(np.round(np.sqrt(np.clip(v,0,16)/16)*255),0,255).astype('u1');o=0
for q in J['surfaces']:x=b[q['c'][0]:q['c'][0]+q['c'][1]].reshape(-1,4);x[:,:3]=v[o:o+len(x)];o+=len(x)
z0,z1=J['lightmap']['d'][0],sum(J['lightmap']['d']);parts=[b[:z0],lm.tobytes()];d=lm.nbytes-(z1-z0);J['lightmap']=dict(w=W,h=h,d=[z0,lm.nbytes]);parts.append(b[z1:])
J['env']['d'][0]+=d if J['env']['d'][0]>=z1 else 0;end=len(b)+d;p=(-end)%4;V=Q['vol'];nz,ny,nx=V.shape[:3];J['dirvol']=dict(n=[nx,ny,nz],o=Q['vol_lo'].tolist(),step=float(Q['vol_step']),d=[end+p,V.nbytes]);parts+=[b'\0'*p,V.tobytes()]
with open(OD+UN+'.bin','wb') as f:
    for x in parts:f.write(x if isinstance(x,bytes) else x.tobytes())
json.dump(J,open(OD+UN+'.json','w'),ensure_ascii=False,separators=(',',':'));print(UN,'라이트맵',W,h,'방향 상자',nx,ny,nz,V.nbytes>>10,'KB')
