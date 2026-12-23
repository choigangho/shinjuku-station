import json,sys
M={}
def m(n,tex,tint,alb,gloss=.4,blur=3.,planar=0,emi=None,f0=.045):
    d=dict(tex=tex,tint=tint,albedo=alb,emission=1. if emi else 0,emit=emi or [0,0,0],gloss=gloss,f0=f0,env_blur=blur)
    if planar:d.update(planar=planar,blur_px=.07,bump=.03 if planar==1 else 0)
    M[n]=d
g=lambda v:[v]*3
m('zsd_floor','zsd_floor',[.86,.89,.92],[.46,.47,.47],.95,1.6,1);m('zsd_brick','zsd_brick',g(.95),[.50,.22,.10],.55);m('zsd_white','zsd_white',g(.96),[.70,.70,.66],.8,2)
m('zsd_slat','zsd_slat',[.80,.80,.79],[.40,.385,.35],.4,3);m('zsd_panel','zsd_panel',g(.95),[.58,.24,.06],.6);m('zsd_green','',[.42,.55,.28],[.36,.48,.24],.5);m('zsd_terr','zsd_terr',g(.96),[.62,.59,.52],.85,2)
m('zsd_teal','',[.10,.33,.28],[.08,.28,.24],.6);m('zsd_cave','',[.19,.17,.15],[.15,.13,.11],.2);m('zsd_dark','',[.15,.20,.18],[.1,.14,.12],.5)
m('zsd_at','zsd_atlas',g(1.),[.5,.5,.48],.3);m('zsd_atlit','zsd_atlas',g(1.),[.1,.1,.1],.5,2.5,0,[1,1,1.02])
json.dump(M,open(sys.argv[1],'w'),indent=1)
