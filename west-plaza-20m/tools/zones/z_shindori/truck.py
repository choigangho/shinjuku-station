# 동쪽 출구 지상 구역의 짐차를 그대로 씀
def truck(x,y,ang,L=4.6,W=1.95,H=2.9,m='zeg_truck',z=None):
    """작은 짐차: 네모난 짐칸과 운전칸(상표 없음)"""
    d=np.array([cos(ang),sin(ang)]);c=np.array([x,y]);z=float(Fz(x,y)) if z is None else z;F=Face(c-d*L/2-np.array([d[1],-d[0]])*-W/2,c+d*L/2-np.array([d[1],-d[0]])*-W/2);bx=lambda *a,**k:F.box(*a,**k);bx(m,0,L*.70,-W if 0 else 0,W,z+.75,z+H,'flrtbk',.3)
    bx('zeg_truck',L*.72,L,.06,W-.06,z+.45,z+1.25,'flrtk');P4('zg_glass',[F.p(L,.1,z+1.25),F.p(L,W-.1,z+1.25),F.p(L-.35,W-.15,z+2.05),F.p(L-.35,.15,z+2.05)][::-1],None);bx('zeg_truck',L*.72,L-.35,.1,W-.1,z+2.05,z+2.12,'flrtk')
    for o,f in((W-.07,'f'),(.07,'k')):bx('zg_glass',L*.76,L-.36,min(o,.07) if f=='k' else W-.12,o if f=='f' else .12,z+1.25,z+2.05,f);bx('zeg_truck',L*.72,L*.76,.08,W-.08,z+1.25,z+2.05,'flk')
    for f,o0,o1 in(('f',W,W+.015),('k',-.015,0)):
        for u in np.arange(.02,L*.70,L*.70/5):bx('zg_metal',u,u+.05,o0,o1,z+.8,z+H-.05,f)
        for zz in(z+.75,z+H-.07):bx('zg_steel',0,L*.7,o0,o1+(.01 if f=='f' else 0),zz,zz+.07,f)
    [bx('zg_metal',-.02,0,o-.02,o+.02,z+.8,z+H-.05,'l') for o in(.04,W/2,W-.04)];[bx('zg_red',-.02,0,o-.12,o+.12,z+.55,z+.68,'l') for o in(.3,W-.3)]
    bx('zg_dark',.1,L-.1,.1,W-.1,z+.4,z+.75,'flrbk')
    for u in(L*.18,L*.86):
        for o,s in((.02,-1),(W-.02,1)):
            q=F.p(u,o,z+.36);t=np.linspace(0,2*np.pi,17);n=F.n*s
            for r,e,mm in((.36,.0,'zg_dark'),(.2,.01,'zg_metal')):
                V=np.array([q+np.r_[F.d*cos(v)*r*s*-1 if 0 else F.d*cos(v)*r*(1 if s>0 else -1),0]+np.array([0,0,sin(v)*r])+np.r_[n*e,0] for v in t]);B.addfix(mm,np.r_[V,[q+np.r_[n*e,0]]],np.tile(np.r_[n,0],(18,1)),np.zeros((18,2)),[[k,k+1,17] for k in range(16)])
    obs(F.poly(-.05,L+.05,-.05,W+.05))
