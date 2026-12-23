"""재질만 만든다. 그림은 게이오몰 연결 통로의 바닥(zl_floor)과 승강장 점자 블록(z_jrp_tac)을 다시 쓴다"""
import os,json
D=os.path.dirname(os.path.abspath(__file__))
def m(tint,albedo,tex='',gloss=.3,f0=.04,blur=4.,emission=0.,emit=(0,0,0),**k):
    q=lambda v:list(v) if hasattr(v,'__len__') else [v]*3
    return dict(tex=tex,tint=q(tint),albedo=q(albedo),emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
M=dict(zev_fl=m(.80,.27,'zl_floor',gloss=.6,f0=.045,blur=2.5,planar=1,blur_px=.12,bump=.03),zev_wall=m((.90,.90,.89),(.78,.78,.77),gloss=.6,f0=.05,blur=3.),zev_ceil=m((.86,.86,.84),(.74,.74,.71)),zev_dark=m(.10,.09),zev_joint=m(.45,.42),
 zev_steel=m((.56,.54,.50),(.46,.44,.41),gloss=.65,f0=.3),zev_blue=m((.05,.28,.66),(.04,.22,.56),gloss=.6,f0=.05),zev_door=m((.60,.60,.60),(.48,.48,.48),gloss=.5),zev_yel=m((.90,.80,.05),(.75,.62,.03),gloss=.5),zev_tac=m(1.,(.7,.4,.02),'z_jrp_tac',gloss=.4),zev_glow=m(1.,.8,emission=1.6,emit=(1.,.98,.93)))
json.dump(M,open(D+'/mats.json','w'),ensure_ascii=False,indent=0)
