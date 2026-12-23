# 따로 만드는 구역 한 곳만 저장한다. build.py를 ZONE=폴더 로 부르면 맨 끝에서 실행된다. 앞에서 정의한 도구(PR, Flat, polys, face, PP 등)를 그대로 쓸 수 있다
# 구역 폴더: zone.json(이름과 바닥 높이 등), zone.py(모형), mats.json(추가 재질, 없어도 됨). 자세한 형식은 zones/README.md
ZDIR=os.environ['ZONE'].rstrip('/');ZJ=json.load(open(ZDIR+'/zone.json'));sys.path.insert(0,ZDIR)
B=Builder();LAMPS=[];KCOLS=[];SOLIDZ=[];RAISEDZ=[];OUTZ=None
exec(compile(open(ZDIR+'/zone.py').read(),ZDIR+'/zone.py','exec'))
assert OUTZ is not None,'zone.py가 OUTZ(걷는 구역의 외곽 다각형)를 정해야 합니다'
_o=orient(OUTZ);SOLIDZ=list(SOLIDZ)+[np.array(r.coords) for r in _o.interiors]
M=B.done();ntri=sum(len(g['f']) for g in M.values());print('구역',ZJ['name'],'삼각형',ntri,'라이트맵',round(B.sys[0]/4096,2),'조명',len(LAMPS),'텍셀',sum(c[2]*c[3] for c in B.charts))
_r=[(float(z),bool(s),np.array(getattr(q,'exterior',q).coords if hasattr(getattr(q,'exterior',q),'coords') else q)) for z,s,q in RAISEDZ]
if not any(not s for _,s,_ in _r) and ZJ.get('floor',0.):_r=[(float(ZJ['floor']),False,np.array(_o.exterior.coords))]+_r
pickle.dump(dict(mesh=M,charts=B.charts,lamps=LAMPS,col=np.concatenate(B.col),cols=KCOLS,raised=_r,solids=SOLIDZ,outline=np.array(_o.exterior.coords),tri=(ntri,0),zones=[],zone=ZJ),open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','wb'));sys.stdout.flush();os._exit(0)
