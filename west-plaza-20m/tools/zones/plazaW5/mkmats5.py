"""JR 서쪽 개찰구 앞(plaza_W5)의 재질. 값은 사진의 자리별 색과 밝기에 견주어 맞춘 것 [추정]. python3 mkmats5.py 다음에 tools/mats2.py"""
import json,os
def m(tint,albedo=None,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):return dict(tex=tex,tint=list(tint),albedo=list(albedo or [min(.85,t) for t in tint]),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
W=(1,1,1)
M=dict(
 p5_cob=m((.80,.79,.76),(.33,.31,.27),'p5_cob',gloss=.85,f0=.05,blur=2.5,planar=1,blur_px=.20,bump=.03,nmap=.8),
 p5_cobn=m((.80,.79,.76),(.33,.31,.27),'p5_cobn',gloss=.85,f0=.05,blur=2.5,planar=1,blur_px=.20,bump=.03,nmap=.8),
 p5_stuc=m((.92,.90,.82),(.60,.56,.47),'p5_stuc',gloss=.12,blur=5,nmap=.32),
 p5_cove=m((.98,.975,.93),(.70,.68,.62),'p5_stuc',gloss=.12,blur=5,nmap=.45),
 p5_plas=m((.80,.775,.69),(.48,.45,.37),'p5_stuc',gloss=.08,blur=5,nmap=.12),
 p5_pan=m((.78,.765,.69),(.52,.50,.42),gloss=.35,f0=.045,blur=4),
 p5_tan=m((.98,.84,.66),(.62,.48,.33),'pz_wall',gloss=.55,f0=.045,blur=3),
 p5_col=m((.98,.95,.86),(.60,.56,.46),'p5_trav',gloss=.35,f0=.045,blur=3.5),
 p5_shut=m((1.0,.985,.90),(.62,.60,.52),'shutter',gloss=.4,blur=4),
 p5_char=m((.085,.082,.080),gloss=.55,f0=.045,blur=3),
 p5_at=m((.92,.92,.92),(.5,.5,.48),'p5_at',gloss=.45,f0=.045,blur=3),
 p5_lit=m(W,(.1,.1,.1),'p5_at',2.6,(3.,3.,3.),.5,.04,2.5,mir=1.8),
 p5_ad=m(W,(.1,.1,.1),'p5_at',1.45,(1.3,1.3,1.35),.6,.04,2.,mir=1.8),
 p5_dim=m(W,(.3,.3,.3),'p5_at',.95,(.9,.9,.9),.5,.04,2.5,mir=1.8),
 p5_led=m(W,(.05,.05,.05),'p5_at',.85,(.35,.30,.25),.5,.04,2.5,mir=1.6),
 p5_blue=m((.10,.16,.72),gloss=.55,f0=.05,blur=3),
 p5_purp=m((.16,.115,.42),gloss=.6,f0=.05,blur=2.5))
if __name__=='__main__':json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0)
