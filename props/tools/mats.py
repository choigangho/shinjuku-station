"""prop_mats.json: 재질 값. tint·albedo·emit은 선형값. albedo와 emit은 실제로 쓰인 그림 부분의 면적 평균."""
import numpy as np,json,os,glob
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/../'
# 이름: tex, tint, emission, gloss, f0, env_blur
M=dict(white=('',(.70,.69,.66),0,.35,.04,4),door=('',(.66,.655,.635),0,.5,.045,3),grey=('',(.30,.30,.30),0,.4,.04,4),dark=('',(.045,.046,.05),0,.45,.04,3.5),black=('',(.014,.014,.015),0,.5,.045,3),
 steel=('prop_steel',(.62,.62,.63),0,.85,.34,2.6),red=('',(.52,.018,.022),0,.6,.045,3),blue=('',(.025,.10,.42),0,.5,.045,3),green=('',(.012,.27,.10),0,.5,.045,3),orange=('',(.80,.20,.015),0,.4,.04,4),yellow=('',(.80,.52,.015),0,.4,.045,3.5),yellowlit=('',(.84,.62,.012),.30,.5,.045,3),
 wood=('prop_wood',(1.,1.,1.),0,.35,.045,3.5),rubber=('',(.022,.022,.022),0,.2,.04,5),cream=('',(.66,.60,.48),0,.4,.045,3.5),print=('prop_atlas',(.92,.92,.92),0,.35,.04,3.5),lit=('prop_atlas',(.95,.95,.95),.8,.5,.04,2.5),goods=('prop_atlas',(.90,.90,.90),0,.45,.045,3.5),
 cyan=('',(.012,.27,.52),0,.5,.045,3),print3=('prop_atlas3',(.92,.92,.92),0,.35,.04,3.5),lit3=('prop_atlas3',(.95,.95,.95),.6,.5,.04,2.5),tread=('prop_atlas3',(.80,.80,.80),0,.6,.12,3),salmon=('',(.70,.33,.33),0,.55,.045,3),charcoal=('',(.080,.080,.084),0,.45,.045,3.5),brick=('',(.34,.045,.05),0,.4,.04,3.5),
 print2=('prop_atlas2',(.92,.92,.92),0,.35,.04,3.5),lit2=('prop_atlas2',(.95,.95,.95),.8,.5,.04,2.5),led=('prop_atlas2',(1.,1.,1.),2.2,.5,.04,2.5),pink=('',(.66,.46,.55),0,.4,.045,3.5),magenta=('',(.55,.02,.20),0,.5,.045,3),slate=('',(.085,.095,.125),0,.45,.045,3),boardgrey=('',(.20,.205,.215),0,.35,.04,4),gategreen=('',(.16,.55,.12),0,.6,.045,3),
 glow=('',(1.,.99,.97),1.25,0,.04,3),screen=('prop_atlas',(.55,.55,.55),1.9,1.,.05,.8),offscreen=('',(.60,.60,.62),0,.7,.045,2),tube=('',(1.,.97,.92),8.,0,.04,3),ledr=('',(1.,.05,.03),1.3,.7,.045,2),tile=('',(.50,.49,.44),0,.4,.04,4),
 glass=('',(.34,.42,.38),0,1.,.06,.6),glassedge=('',(.10,.36,.27),.15,1.,.06,1.5),glassblack=('',(.012,.012,.014),0,1.,.06,.8),carglass=('',(.02,.026,.028),0,1.,.07,1.),gate=('',(.52,.53,.54),0,.6,.06,3),headlamp=('',(.62,.64,.66),0,1.,.08,1.5),
 card=('',(.42,.27,.14),0,.1,.04,5),tape=('',(.50,.33,.15),0,.6,.05,2.5),paint_yellow=('',(.78,.42,.01),0,1.,.05,1.6),paint_green=('',(.012,.13,.07),0,1.,.05,1.6),paint_black=('',(.010,.010,.012),0,1.,.05,1.4),paint_white=('',(.70,.70,.70),0,1.,.05,1.8))
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
tx={n:lin(np.asarray(Image.open(H+f'tex/{n}.png').convert('RGB').resize((1024,1024),Image.BOX)).astype('f4')/255) for n in('prop_atlas','prop_atlas2','prop_atlas3','prop_steel','prop_wood')}
S={}
for f in glob.glob(H+'npz/*.npz'):
    d=np.load(f)
    for k in d.files:
        if not k.endswith('/v'):continue
        m=k[:-2];V,U,F=d[k],d[m+'/uv'],d[m+'/f'];ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2;t=M[m[5:]][0];s=S.setdefault(m,[np.zeros(3),0.])
        if t.startswith('prop_atlas'):
            a,b=(np.clip((U[F].min(1)*1024).astype(int),0,1023),np.clip((U[F].max(1)*1024).astype(int),0,1023));c=np.mean([tx[t][np.clip((a[:,1]+(b[:,1]-a[:,1])*v).astype(int),0,1023),np.clip((a[:,0]+(b[:,0]-a[:,0])*u).astype(int),0,1023)] for u in(.1,.3,.5,.7,.9) for v in(.1,.3,.5,.7,.9)],0)
        else:c=np.broadcast_to(tx[t].mean((0,1)) if t else np.ones(3),(len(F),3))
        s[0]+=(c*ar[:,None]).sum(0);s[1]+=ar.sum()
out={}
for m,(w,a) in sorted(S.items()):
    t,ti,em,gl,f0,bl=M[m[5:]];c=w/a*np.array(ti);r=lambda v:[round(float(q),4) for q in v]
    out[m]=dict(tex=t,tint=list(ti),albedo=r(c),emission=em,emit=r(c*em),gloss=gl,f0=f0,env_blur=bl)
json.dump(out,open(H+'prop_mats.json','w'),indent=1);print(len(out),'재질; 안 쓰인 재질',set(M)-{k[5:] for k in out})
