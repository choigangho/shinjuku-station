"""서쪽 지하광장 남쪽(plaza_W4)의 재질. 값은 사진의 자리별 색과 밝기에 견주어 맞춘 것 [추정]. python3 mkmats4.py 다음에 tools/mats2.py"""
import json,os
def m(tint,albedo=None,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.,**k):return dict(tex=tex,tint=list(tint),albedo=list(albedo or [min(.85,t) for t in tint]),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
W=(1,1,1)
M=dict(
 p4_brick=m((.92,.92,.92),(.30,.23,.155),'p4_brick',gloss=.35,f0=.045,blur=3.5,nmap=.9),
 p4_asph=m((.86,.79,.69),(.15,.135,.115),'asphalt',gloss=.45,f0=.03,blur=2,planar=1,blur_px=.10,bump=.08),
 p4_pan=m((1.10,1.10,1.09),(.72,.71,.68),gloss=.6,f0=.05,blur=3.),
 p4_at=m((.92,.92,.92),(.5,.5,.48),'p4_at',gloss=.45,f0=.045,blur=3),
 p4_lit=m(W,(.1,.1,.1),'p4_at',3.2,(3.6,3.65,3.9),.5,.04,2.5,mir=1.8),
 p4_ad=m(W,(.1,.1,.1),'p4_at',2.1,(1.9,1.85,1.9),.8,.04,1.,mir=1.9),
 pz_adl=m(W,(.1,.1,.1),'pz_at',2.0,(2.5,2.4,2.9),.8,.04,1.,mir=1.8))
if __name__=='__main__':json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0)
