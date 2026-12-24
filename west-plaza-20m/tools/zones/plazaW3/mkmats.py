"""이 구역의 재질. 앞의 여섯은 광장 전체가 함께 쓰는 이름을 새 값으로 바꾼 것(사진과 견주어 맞춤). python3 mkmats.py 다음에 tools/mats2.py"""
import json,os
def m(tint,albedo=None,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):return dict(tex=tex,tint=list(tint),albedo=list(albedo or [min(.85,t) for t in tint]),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
W=(1,1,1)
M=dict(
 floor=m((.52,.505,.49),(.21,.19,.165),'pz_floor',gloss=1.,f0=.11,blur=2,planar=1,blur_px=.17,bump=.045),
 ceil=m((.78,.775,.76),(.47,.455,.42),'pz_ceil',gloss=1.,f0=.30,blur=2,planar=2,blur_px=.075,bump=.42),
 seam=m((.16,.155,.14),gloss=0.),
 cone=m((.34,.55,.40),(.40,.55,.45),emission=.55,emit=(.8,1.,.8),gloss=.5,f0=.06,blur=3),
 green=m((.86,.90,.76),(.14,.20,.14),'green',gloss=.85,f0=.05,blur=2.2),
 tactile=m((.60,.50,.42),(.50,.33,.07),'tactile',gloss=.4),
 pz_at=m((.92,.92,.92),(.55,.54,.52),'pz_at',gloss=.55,f0=.045,blur=2.5),
 pz_atlit=m(W,(.1,.1,.1),'pz_at',2.2,(2.4,2.45,2.7),.5,.04,2.5),
 pz_ad=m(W,(.1,.1,.1),'pz_at',1.8,(1.7,2.0,.6),.8,.04,1.),
 pz_adw=m(W,(.1,.1,.1),'pz_at',1.6,(1.7,2.0,.6),.8,.04,1.),
 pz_hdg=m((.90,.98,.90),(.1,.1,.1),'pz_at',1.9,(.9,2.4,.5),.5,.04,2),
 pz_wall=m((1.02,1.02,1.02),(.62,.60,.54),'pz_wall',gloss=.6,f0=.045,blur=3.),
 pz_tile=m((1.10,1.11,1.12),(.72,.71,.68),'pz_wall',gloss=.7,f0=.05,blur=3.),
 pz_shut=m((.86,.80,.62),(.58,.52,.38),'shutter',gloss=.4,blur=4),
 pz_soff=m((1.45,1.46,1.50),(.62,.61,.60),'concrete',gloss=.12,blur=5),
 pz_gd=m((.035,.04,.037),gloss=.3),
 pz_frame=m((.55,.55,.56),gloss=.6,f0=.2,blur=3),
 pz_pink=m((.85,.10,.42),gloss=.6,blur=3))
if __name__=='__main__':json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0)
