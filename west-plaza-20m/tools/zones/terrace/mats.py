"""mats.json을 만든다. 색은 사진과 눈으로 맞춘 추정. 돌바닥, 유리, 금속 등은 고슈카이도 구역의 zu_ 재질을 함께 쓴다"""
import json,os
def m(tint,alb,tex='',emission=0,emit=(0,0,0),gloss=.4,f0=.04,blur=3.5,**k):return dict(tex=tex,tint=tint,albedo=alb,emission=emission,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**k)
W=[1,1,1];w=[.95,.95,.95]
M=dict(zt_sky=m(W,[.1,.1,.1],'zu_dome',2.05,(2.2,2.35,2.6),0.),
 zt_pave=m(w,[.36,.31,.25],'zt_pave',gloss=.15),zt_pavb=m(w,[.33,.23,.17],'zt_pavb',gloss=.15),zt_white=m(w,[.62,.60,.56],'zt_white',gloss=.15),zt_bpave=m(w,[.52,.43,.27],'zt_bpave',gloss=.15),zt_bgrey=m(w,[.24,.25,.26],'zt_bgrey',gloss=.15),
 zt_mosaic=m(w,[.22,.19,.16],'zt_mosaic',gloss=.2),zt_orange=m(w,[.50,.17,.06],'zt_orange',gloss=.2),zt_ogrey=m(w,[.38,.36,.33],'zt_ogrey',gloss=.2),
 zt_red=m(w,[.22,.09,.075],'zt_red',gloss=.2),zt_brown=m(w,[.20,.11,.07],'zt_brown',gloss=.2),zt_grey=m(w,[.23,.19,.16],'zt_grey',gloss=.15),zt_cumaru=m(w,[.29,.11,.035],'zt_cumaru',gloss=.3),zt_dark=m(w,[.12,.09,.075],'zt_dark',gloss=.2),
 zt_leaf=m([1.75,1.75,1.6],[.08,.14,.05],'zt_leaf',gloss=.12),zt_leaf2=m([1.75,1.75,1.5],[.12,.17,.06],'zt_leaf2',gloss=.12),zt_ivy=m([1.8,1.85,1.7],[.08,.15,.05],'zt_ivy',gloss=.12),zt_conif=m([1.8,1.8,1.6],[.08,.11,.04],'zt_conif',gloss=.1),zt_aut=m([1.3,1.3,1.2],[.30,.12,.04],'zt_aut',gloss=.1),zt_core=m([.85,.9,.75],[.05,.08,.03],'zt_leaf',gloss=.05),zt_trunk=m([.34,.27,.20],[.10,.07,.045],'concrete',gloss=.05),
 zt_band=m(w,[.40,.42,.43],'zt_band',gloss=.2),zt_tow=m(w,[.26,.28,.30],'zt_tow',gloss=.25),zt_hotel=m(w,[.60,.63,.64],'zt_hotel',gloss=.2),zt_store=m(w,[.42,.43,.41],'zt_store',gloss=.2),zt_teal=m(w,[.22,.42,.43],'zt_teal',gloss=.3),zt_curt=m(w,[.17,.28,.28],'zt_curt',gloss=.4),
 zt_track=m(w,[.15,.13,.10],'zt_track',gloss=.05),zt_roof=m(w,[.62,.64,.64],'zt_roof',gloss=.2),zt_rwall=m(w,[.54,.49,.41],'zt_rwall',gloss=.2),
 zt_in=m(w,[.12,.08,.05],'zt_in',.9,(.5,.36,.2),.2),zt_at=m([.92,.92,.92],[.45,.45,.42],'zt_atlas',gloss=.4),zt_atlit=m(W,[.1,.1,.1],'zt_atlas',.95,(1.,1.,.98),.5,blur=2.5),
 zt_metal=m([.40,.41,.42],[.30,.31,.32],gloss=.8,f0=.2,blur=3),zt_wrail=m([.78,.78,.76],[.66,.66,.64],gloss=.5),zt_brz=m([.20,.24,.20],[.05,.06,.05],gloss=.8,f0=.2,blur=2.5),zt_granite=m([.42,.41,.40],[.15,.14,.13],'concrete',gloss=.5),zt_globe=m([1.,.99,.95],[.8,.8,.78],'',1.1,(.3,.3,.28),.4),
 zt_ceil=m(w,[.40,.36,.30],'zt_cboard',gloss=.3),zt_hall=m(w,[.27,.24,.20],'zt_hall',gloss=.6,f0=.045,blur=2.5),zt_soff=m(w,[.60,.59,.56],'zu_white',gloss=.4),zt_cafe=m(w,[.14,.16,.15],'zt_cafe',.55,(.3,.3,.27),.4),zt_beam=m([.30,.26,.22],[.09,.07,.05],gloss=.4),zt_red2=m([.62,.08,.05],[.35,.03,.02],gloss=.5))
json.dump(M,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mats.json'),'w'),indent=0);print(len(M))
