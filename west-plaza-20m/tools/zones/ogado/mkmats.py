"""mats.json을 쓴다. zg_는 westground, zkb_는 kabukist 구역의 재질을 함께 쓴다"""
import json,os
D=os.path.dirname(os.path.abspath(__file__));M={}
def m(n,tex,tint,alb,gloss=.3,f0=.04,blur=4,emis=0,emit=(0,0,0),nmap=0,wet=0):
    q=lambda v:list(v) if hasattr(v,'__len__') else [v]*3
    M[n]=dict(tex=tex,tint=q(tint),albedo=q(alb),emission=emis,emit=list(emit),gloss=gloss,f0=f0,env_blur=blur,**({'nmap':nmap} if nmap else {}),**({'wet':wet} if wet else {}))
m('zog_wall','zog_wall',1.,(.52,.52,.44),.3);m('zog_haz','zog_haz',1.,(.42,.34,.07),.4);m('zog_gird','zog_gird',1.,(.14,.30,.20),.45);m('zog_pink','zog_pink',1.,(.46,.40,.34),.12);m('zog_cor','zog_cor',1.,(.55,.56,.55),.3);m('zog_brw','zog_brw',1.,(.21,.14,.11),.15);m('zog_ild','zog_ild',1.,(.17,.14,.12),.18);m('zog_tbr','zog_tbr',1.,(.34,.22,.11),.45);m('zog_mix','zog_mix',1.,(.27,.27,.27),.25);m('zog_tfl','zog_tfl',1.,(.33,.31,.28),.4)
m('zog_tmn','zog_tmn',1.,(.5,.6,.4),.4);m('zog_tms','zog_tms',1.,(.6,.5,.4),.4);m('zog_tce','',(.86,.80,.62),(.78,.71,.54),.7,.05,3);m('zog_pal','zog_pal',1.,(.46,.42,.37),.4);m('zog_ball','concrete',(.55,.47,.40),(.20,.17,.14),.05);m('zog_rail','',(.34,.27,.22),(.26,.2,.16),.4);m('zog_grn','',(.05,.30,.17),(.05,.28,.16),.45);m('zog_canv','',(.78,.79,.79),(.68,.69,.69),.4);m('zog_bin','',(.30,.38,.46),(.26,.33,.40),.35);m('zog_lanw','',(1.,.93,.78),(.8,.74,.6),.3,.04,4,1.1,(.8,.68,.45));m('zog_lany','',(1.,.70,.18),(.75,.5,.12),.3,.04,4,.9,(.7,.45,.10));m('zog_lanr','',(.95,.10,.08),(.6,.06,.05),.3,.04,4,.9,(.6,.08,.05))
for k,a in(('a',(.42,.40,.36)),('b',(.12,.07,.045)),('c',(.27,.31,.33)),('d',(.55,.54,.48)),('e',(.06,.11,.19))):m('zog_u'+k,'zog_u'+k,1.,a,.25)
m('zog_at','z_ogado_atlas',1.,(.45,.45,.42),.3);m('zog_lit','z_ogado_atlas',1.,.1,.4,.04,2.5,1.2,(.9,.86,.75));m('zog_lid','zog_tfl',1.,(.33,.31,.28),.4);m('zog_lid2','zkb_pave',1.,(.36,.36,.35),.3);m('zog_lid3','shutter',1.,(.5,.48,.42),.35);m('zog_yel','',(.96,.72,.06),(.85,.6,.05),.35);m('zog_pv','',(.25,.25,.25),(.2,.2,.2),0.)
# 오모이데요코초(zoy_): 그림은 zoy_tex.py가 그림. 반사율은 그림의 평균 밝기(계산)
import numpy as np
from PIL import Image
def avg(t):q=np.asarray(Image.open(D+'/../../../game/tex/'+t+'.png').convert('RGB').resize((64,64)),float)/255;return [round(float(v),3) for v in np.where(q<=.04045,q/12.92,((q+.055)/1.055)**2.4).mean((0,1))]
Y='z_yokocho_atlas';m('zoy_at',Y,1.,(.34,.28,.21),.35);m('zoy_gl',Y,1.,(.22,.20,.17),.9,.05,2);m('zoy_lit',Y,1.,(.2,.2,.18),.4,.04,2.5,1.15,(1.3,1.0,.6));m('zoy_lan',Y,1.,(.45,.35,.2),.3,.04,4,.6,(.55,.38,.16))
for k,g,b,n in(('ilb',.9,2.5,1.),('asp',.8,3,1.),('emb',.9,4,1.1),('tin',.9,4,1.),('wdk',.34,3.5,1.),('whn',.42,3.5,1.),('sid',.9,4,1.),('mor',.8,4,1.),('til',.9,2.5,1.),('shut',.8,3.5,1.)):t=dict(emb=(1.13,1.09,1.01),tin=(1.12,1.08,1.0),sid=(1.08,1.05,1.0)).get(k,(1.,1.,1.));m('zoy_'+k,'zoy_'+k,t,[min(.8,a*b**2.2) for a,b in zip(avg('zoy_'+k),t)],g,.05,b,nmap=n,wet=dict(ilb=.56,asp=.5).get(k,0))      # 광택은 요철 그림의 B와 곱함
m('zoy_tfl','zoy_tfl',1.,avg('zoy_tfl'),.8,.05,3,nmap=1.,wet=.38);m('zoy_pol','zoy_pol',1.,avg('zoy_pol'),.3,.04,4,.35,(.55,.42,.18),1.)
# 서쪽 출구 북쪽 길(zna_): 그림은 zna_surf.py와 zna_tex.py가 그림. 반사율은 그림의 평균 밝기(계산), 광택과 비침은 추정
m('zna_at','zna_atlas',1.,(.40,.38,.36),.35);m('zna_lit','zna_atlas',1.,(.15,.14,.13),.4,.04,2.5,1.05,(.9,.88,.8));m('zna_win','zna_win',(.55,.56,.56),(.10,.10,.10),.95,.10,1.2,.55,(.2,.2,.19));m('zna_let','',(.80,.05,.05),(.6,.05,.05),.5)
for k,g,b,n,w in(('pav',.8,3,1.,.5),('plz',.8,3,1.,.45),('slb',.8,3,1.,.5),('rda',.7,3,1.,.4),('lin',.6,4,1.,0),('pan',.8,2.5,1.,0),('grn',.75,3,1.,0),('gtl',.8,2.5,1.,0),('wtl',.8,2.5,1.,0),('brk',.5,4,1.,0),('rbk',.5,4,1.,0),('cob',.6,3.5,1.,0),('con',.6,4,1.,0)):m('zna_'+k,'zna_'+k,1.,avg('zna_'+k),g,.05,b,nmap=n,wet=w)
for n,t,tn,a,g,w in(('zna_rdr','zna_rda',(1.42,.72,.64),(.16,.08,.07),.7,.4),('zna_liy','zna_lin',(.95,.72,.18),(.5,.36,.08),.6,0),('zna_krb','zna_grn',(1.12,1.10,1.06),(.24,.24,.23),.6,0),('zna_dtl','zna_gtl',(.40,.36,.32),(.07,.06,.05),.8,0)):m(n,t,tn,a,g,.05,3,nmap=1.,wet=w)
# 철길 밑 굴다리(zn6_): 그림은 zn6_wall.py, zn6_surf.py, zn6_tex.py가 그림. 반사율은 그림의 평균 밝기(계산), 광택은 추정
m('zn6_at','zn6_atlas',1.,avg('zn6_atlas'),.4);m('zn6_lit','zn6_atlas',1.,(.15,.14,.13),.4,.04,2.5,1.05,(.9,.88,.8))
for k,g,b,n,w in(('wal',.8,4,1.,0),('gir',.8,3,1.,0),('sof',.7,4,1.,0),('cvr',.7,3.5,1.,0),('red',.7,3,1.,.4),('brk',.8,3,1.,.45),('rbr',.5,4,1.,0),('bar',.7,3.5,1.,0),('ceil',.95,2,1.,0),('stn',.8,3,1.,0),('tac',.7,3,1.,.2)):m('zn6_'+k,'zn6_'+k,1.,avg('zn6_'+k),g,.05,b,nmap=n,wet=w)
json.dump(M,open(D+'/mats.json','w'),ensure_ascii=False,indent=1)
