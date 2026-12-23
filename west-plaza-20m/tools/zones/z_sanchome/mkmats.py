import json
M={}
def m(n,tex,tint,alb,gloss=.4,blur=3.,planar=0,emi=None,f0=.045):
    d=dict(tex=tex,tint=tint,albedo=alb,emission=1. if emi else 0,emit=emi or [0,0,0],gloss=gloss,f0=f0,env_blur=blur)
    if planar:d.update(planar=planar,blur_px=.07,bump=.03 if planar==1 else 0)
    M[n]=d
g=lambda v:[v]*3
m('zsc_gtile','zsc_gtile',g(.9),[.45,.45,.44],.7,2,1);m('zsc_ctile','zsc_ctile',g(.93),[.66,.63,.56],.9,2,1);m('zsc_mosaic','zsc_mosaic',g(.95),[.24,.18,.12],.75,2,1);m('zsc_ptile','zsc_ptile',g(.92),[.56,.52,.42],.9,2,1);m('zsc_pband','zsc_ptile',[.62,.5,.42],[.3,.21,.15],.9,2,1)
m('zsc_slat','zsc_slat',g(.96),[.72,.72,.70],.6,3);m('zsc_cpanel','zsc_cpanel',g(.98),[.80,.79,.77],.6,3);m('zsc_pceil','zsc_cpanel',[.98,.95,.85],[.76,.72,.60],.6,3)
m('zsc_pslat','zsc_slat',[.97,.95,.88],[.74,.72,.65],.6,3)
m('zsc_white','',[.9,.9,.88],[.78,.78,.76],.4);m('zsc_wpanel','zsc_wpanel',g(.96),[.76,.75,.72],.6);m('zsc_gglass','zsc_gglass',g(.95),[.46,.58,.53],.95,2,0,None,.06);m('zsc_col','',[.9,.89,.86],[.78,.77,.74],.8,2)
m('zsc_wood','wood',[1.0,1.02,1.0],[.50,.37,.25],.4);m('zsc_wood2','wood',[1.2,1.3,1.35],[.62,.52,.40],.4);m('zsc_rust','',[.42,.12,.07],[.36,.10,.06],.4);m('zsc_brick','zsc_brick',g(.95),[.42,.40,.35],.2);m('zsc_plants','zsc_plants',g(1.),[.08,.16,.05],.1);m('zsc_base','',[.45,.35,.27],[.36,.26,.19],.5);m('zsc_dbase','',[.13,.13,.13],[.1,.1,.1],.5)
m('zsc_brown','zsc_brown',g(.92),[.26,.21,.17],.6);m('zsc_maroon','',[.36,.06,.08],[.3,.05,.07],.6);m('zsc_granite','zsc_granite',g(.95),[.5,.42,.29],.7,2)
m('zsc_shop','',[.94,.93,.90],[.8,.79,.76],.9,1.5,0,None,.06);m('zsc_marble','floor2',[.80,.44,.24],[.5,.25,.12],.9,2)
m('zsc_at','zsc_atlas',g(1.),[.5,.5,.48],.3);m('zsc_atlit','zsc_atlas',g(1.),[.1,.1,.1],.5,2.5,0,[1,1,1.02])
m('zsc_down','',[1,1,.97],[.1,.1,.1],.3,3,0,[1.6,1.58,1.5])
m('zsc_sky','',[.86,.92,1.],[.1,.1,.1],.1,3,0,[1.1,1.15,1.25])
import sys;json.dump(M,open(sys.argv[1],'w'),indent=1)
