import json,sys
M={}
def m(n,tex,tint,alb,gloss=.4,blur=3.,planar=0,emi=None,f0=.045):
    d=dict(tex=tex,tint=tint,albedo=alb,emission=1. if emi else 0,emit=emi or [0,0,0],gloss=gloss,f0=f0,env_blur=blur)
    if planar:d.update(planar=planar,blur_px=.07,bump=.03 if planar==1 else 0)
    M[n]=d
g=lambda v:[v]*3
m('zsf_dark','zsf_dark',[.68,.69,.71],[.155,.145,.135],.7,2,1);m('zsf_ptile','zsf_ptile',[.84,.85,.87],[.56,.555,.53],.95,1.8,1);m('zsf_strip','zsf_ptile',[.60,.61,.62],[.36,.36,.36],.7,2,1);m('zsf_line','',[.70,.69,.66],[.55,.54,.52],.5)
m('zsf_wall','zsf_wall',[.91,.94,.98],[.60,.59,.56],.75,2.5);m('zsf_wtile','zsf_wtile',[.93,.95,.98],[.64,.61,.54],.75,2.5);m('zsf_metal','',[.60,.61,.60],[.46,.47,.46],.7,2.5,0,None,.08);m('zsf_ceil','zsf_ceil',[.82,.83,.84],[.42,.42,.41],.4)
m('zsf_rib','zsf_rib',g(.92),[.46,.47,.47],.4);m('zsf_cove','',[.80,.77,.58],[.62,.58,.40],.5);m('zsf_perf','zsf_perf',g(.95),[.58,.575,.55],.5);m('zsf_trk','zsf_trk',g(1.04),[.60,.60,.62],.6,2.5)
m('zsf_white','',[.90,.90,.88],[.76,.76,.74],.7,2.5);m('zsf_conc','',[.50,.47,.44],[.36,.33,.31],.2);m('zsf_dkgl','',[.10,.12,.12],[.06,.07,.07],1.,1.2,0,None,.07);m('zsf_door','',[.86,.80,.66],[.70,.64,.50],.6)
m('zsf_at','zsf_atlas',g(1.),[.5,.5,.48],.3);m('zsf_atlit','zsf_atlas',g(1.),[.1,.1,.1],.5,2.5,0,[1,1,1.02])
json.dump(M,open(sys.argv[1],'w'),indent=1)
