"""mats.json을 만든다. 바닥, 벽돌, 천장 그림은 이웃 구역(게이오 승강장, 게이오신선)의 것을 함께 쓴다. 색은 눈으로 맞춘 추정"""
import json,os
def m(tint,alb,tex='',emission=0,emit=(0,0,0),gloss=.4,f0=.04,blur=3.5,**k):return dict(tex=tex,tint=tint,albedo=alb,emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
T=lambda :m([.86,.86,.85],[.55,.54,.51],'zn_tile1',gloss=1.,f0=.045,blur=2,planar=1,blur_px=.05,bump=.02)
M=dict(zx_plat=m([.69,.69,.68],[.42,.405,.36],'bfloor',gloss=1.,f0=.05,blur=2,planar=1,blur_px=.06,bump=.03),zx_tl=T(),zx_tm=T(),zx_th=T(),
 zx_ceilp=m([.76,.76,.76],[.66,.66,.65],'kceil',gloss=.6,f0=.05,blur=2.5),zx_panel=m([.74,.74,.735],[.80,.80,.78],gloss=.5),zx_cream=m([.78,.78,.74],[.71,.71,.67],gloss=.35),zx_white=m([.80,.80,.77],[.76,.76,.73],gloss=.6),zx_ceils=m([.92,.93,.93],[.42,.39,.31],'zn_slat1',gloss=.45,f0=.045,blur=2.5),
 zx_brick=m([1,1,1],[.36,.15,.055],'zn_obrick',gloss=.35),zx_conc=m([.6,.58,.53],[.36,.345,.31],'concrete',gloss=.15,blur=4),zx_grey=m([.42,.42,.42],[.40,.40,.40],gloss=.5),zx_brown=m([.20,.15,.12],[.16,.12,.09],gloss=.5),zx_curb=m([.52,.52,.49],[.45,.45,.42],gloss=.3),
 zx_step=m([.62,.62,.60],[.50,.50,.47],gloss=.4),zx_nose=m([.16,.16,.16],[.12,.12,.12],gloss=.4),zx_tac=m([.92,.86,.62],[.62,.46,.08],'tactile',gloss=.4),
 zx_trough=m([1.,1.,.97],[.8,.8,.8],'',2.2,(0,0,0),0.),zx_lampbox=m([1.,.99,.94],[.8,.8,.78],'',2.4,(3.,2.95,2.75)),zx_at=m([.92,.92,.92],[.45,.45,.42],'zx_atlas',gloss=.4),zx_atlit=m([1,1,1],[.1,.1,.1],'zx_atlas',.95,(1.,1.,.98),.5,blur=2.5))
json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0);print(len(M))
