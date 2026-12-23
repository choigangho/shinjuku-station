"""mats.json을 만든다. 색은 사진과 눈으로 맞춘 추정. 유리, 금속, 잎 등은 고슈카이도 구역(zu_)과 서던테라스 구역(zt_)의 재질을 함께 쓴다"""
import json,os
def m(tint,alb,tex='',emission=0,emit=(0,0,0),gloss=.4,f0=.04,blur=3.5,**k):return dict(tex=tex,tint=tint,albedo=alb,emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
W=[1,1,1];w=[.95,.95,.95]
M=dict(zb_tile=m(w,[.10,.105,.11],'zb_tile',gloss=.45),zb_tile3=m(w,[.58,.51,.43],'zb_tile3',gloss=.35),zb_ddk=m(w,[.12,.12,.125],'zb_ddk',gloss=.45),zb_stone=m(w,[.43,.36,.25],'zb_stone',gloss=.72,f0=.05,blur=2.2),
 zb_cpan=m(w,[.76,.76,.75],'zb_cpan',gloss=.35),zb_perf=m([1.15,1.15,1.14],[.62,.62,.61],'zb_perf',gloss=.4),zb_wpan=m(w,[.77,.78,.77],'zb_wpan',gloss=.4),zb_cream=m(w,[.75,.67,.53],'zb_cream',gloss=.4),zb_grid=m(w,[.66,.61,.52],'zb_grid',gloss=.2),
 zb_wood=m(w,[.55,.35,.16],'zb_wood',gloss=.4),zb_slat=m(w,[.55,.56,.57],'zb_slat',gloss=.4),zb_yard=m(w,[.27,.27,.265],'zb_yard',gloss=.1),zb_road=m([.52,.52,.53],[.075,.075,.077],'zb_yard',gloss=.12),
 zb_white=m([.90,.90,.89],[.78,.78,.77],gloss=.5),zb_blk=m([.09,.09,.095],[.02,.02,.02],gloss=.6),zb_dk=m([.22,.225,.235],[.045,.047,.05],gloss=.4),zb_brown=m([.23,.155,.115],[.05,.03,.02],gloss=.5),zb_orl=m([.93,.46,.14],[.7,.2,.03],gloss=.2),zb_rdl=m([.80,.13,.10],[.55,.03,.02],gloss=.3),
 zb_A=m([.93,.46,.13],[.7,.2,.03],gloss=.6),zb_B=m([.12,.36,.75],[.02,.11,.5],gloss=.6),zb_C=m([.13,.66,.29],[.025,.38,.07],gloss=.6),zb_D=m([.33,.22,.62],[.09,.045,.34],gloss=.6),zb_blue=m([.16,.45,.80],[.03,.17,.58],gloss=.5),
 zb_at=m(w,[.45,.45,.42],'zb_atlas',gloss=.4),zb_atlit=m(W,[.1,.1,.1],'zb_atlas',.95,(1.,1.,.98),.5,blur=2.5),zb_lamp=m([1.,.98,.94],[.8,.8,.78],'',1.6,(5.,4.8,4.4),.2),zb_stage=m([1.,.99,.96],[.8,.8,.78],'',1.05,(1.4,1.35,1.25),.2),
 zb_tac=m(w,[.68,.53,.23],'zb_tact',gloss=.35),zb_tyre=m([.10,.10,.10],[.02,.02,.02],gloss=.2),zb_hub=m([.62,.63,.64],[.4,.4,.4],gloss=.8,f0=.2),**{'zb_bus%d'%i:m(w,[.4,.36,.32],'zb_bus%d'%i,gloss=.75,f0=.05,blur=2.2) for i in range(4)})
json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0);print(len(M))
