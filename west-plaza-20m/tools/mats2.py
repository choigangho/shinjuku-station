"""추가 재질표. prop_mats.json(소품 스레드)과 같은 형식으로 game/data/mats.json에 합쳐 bake.py와 world.gd가 함께 읽는다."""
import json,os,sys
def m(tint,albedo=None,tex='',emission=0.,emit=(0,0,0),gloss=.3,f0=.04,blur=4.):return dict(tex=tex,tint=list(tint),albedo=list(albedo or [min(.85,t) for t in tint]),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur)
W=(1,1,1)
M=dict(leaf=m((.05,.13,.035),gloss=.3),
 at5=m(W,(.5,.5,.48),'atlas5',gloss=.35),at5lit=m(W,(.1,.1,.1),'atlas5',1.0,(1.0,1.0,1.04),.5,.04,2.5),kceil=m((.95,.95,.95),(.72,.72,.72),'kceil',gloss=.5,f0=.05,blur=3),ktac=m((.92,.86,.62),(.62,.46,.08),'tactile',gloss=.4),kstrip=m((.17,.17,.175),gloss=.5,blur=3),ribs=m((.95,.95,.95),(.74,.68,.48),'ribs',gloss=.4,blur=4),kred=m((.60,.03,.07),gloss=.6,blur=3),kgate=m((.70,.30,.30),gloss=.6,blur=3),nose=m((.36,.03,.05),gloss=.3),cream=m((.72,.66,.52),gloss=.3),kglow=m((.95,.10,.12),emission=1.3,emit=(1.6,.12,.14)),slate=m((.17,.175,.21),gloss=.5,blur=3),
 at4=m(W,(.5,.5,.48),'atlas4',gloss=.35),at4lit=m(W,(.1,.1,.1),'atlas4',1.0,(1.0,1.0,1.04),.5,.04,2.5),odstone=m((1.,1.,1.),(.64,.50,.34),'odstone',gloss=.35,blur=3.5),slats=m((1.06,1.06,1.05),(.82,.83,.82),'slats',gloss=.4,blur=3),shutterw=m((.86,.86,.84),(.66,.66,.65),'shutter',gloss=.35,blur=4),darkpil=m((.25,.25,.235),gloss=.6,blur=3),wooddk=m((.27,.13,.075),gloss=.5,blur=3),odorange=m((.66,.27,.13),gloss=.35,blur=4),
 tactile2=m((.78,.74,.62),(.66,.44,.08),'tactile',gloss=.4),at3=m(W,(.5,.5,.48),'atlas3',gloss=.35),at3lit=m(W,(.1,.1,.1),'atlas3',1.0,(1.0,1.0,1.04),.5,.04,2.5),brick=m((1.05,1.04,1.02),(.52,.48,.38),'brick',gloss=.5,blur=3.5),jrceil=m((.80,.80,.79),(.70,.70,.69),gloss=.55,f0=.05,blur=2.5),purple=m((.075,.05,.23),gloss=.5,blur=3),jrgreen=m((.02,.30,.10),gloss=.5,blur=3),
 at2=m(W,(.55,.53,.5),'atlas2',gloss=.35),at2lit=m(W,(.1,.1,.1),'atlas2',1.0,(1.0,1.0,1.04),.5,.04,2.5),goods=m((.95,.95,.95),(.42,.36,.32),'goods',gloss=.4,blur=3.5),
 shutter=m((.62,.62,.61),(.45,.45,.44),'shutter',gloss=.45,f0=.12,blur=4),glass=m((.34,.39,.37),gloss=1.,f0=.07,blur=.8),blackm=m((.025,.025,.028),gloss=.5,blur=3),
 redm=m((.55,.03,.03),gloss=.6,blur=3),bluem=m((.05,.13,.42),gloss=.5,blur=3),yellowm=m((.80,.55,.05),gloss=.5,blur=3),orange=m((.85,.28,.03),gloss=.5,blur=3),
 plastic=m((.72,.72,.70),gloss=.4),lockdoor=m((.74,.735,.71),gloss=.45,blur=3.5),pricetag=m((.82,.80,.62),gloss=.2),bottle=m((.30,.36,.30),gloss=.9,f0=.06,blur=2),tire=m((.02,.02,.02),gloss=.2),
 carglass=m((.03,.035,.04),gloss=1.,f0=.08,blur=1),caryellow=m((.80,.42,.03),gloss=.9,f0=.05,blur=2),cargreen=m((.03,.16,.08),gloss=.9,f0=.05,blur=2),carblack=m((.015,.015,.018),gloss=1.,f0=.05,blur=1.5),carwhite=m((.75,.75,.74),gloss=.9,f0=.05,blur=2),
 lampw=m((.8,.8,.78),emission=.4,emit=(.3,.3,.3)),lampr=m((.7,.03,.02),emission=.5,emit=(.3,.01,.01)),doorg=m((.36,.37,.37),gloss=.45,f0=.06),panelw=m((.80,.80,.78),gloss=.5,blur=3.5),plaster=m((.76,.755,.735),gloss=.0),
 ledblue=m((.12,.35,1.),emission=1.6,emit=(.2,.6,1.5)),ledgreen=m((.1,.9,.3),emission=1.8,emit=(.1,1.2,.4)),gloss2=m((.02,.02,.022),gloss=1.,f0=.05,blur=1.))
M.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../props/prop_mats.json'))))
for q in('tint','albedo'):M['prop_dark'][q]=[.075,.074,.07]                  # 남쪽 홀 기둥이 사진에서는 더 밝은 짙은 회색
M['prop_offscreen'].update(tint=[.95,.95,.96])   # 광장 빛에서는 사진보다 어두워 보여 밝힘
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/data/');os.makedirs(O,exist_ok=True);json.dump(M,open(O+'mats.json','w'),indent=0);print('추가 재질',len(M))
