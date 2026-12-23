# 가게 한 칸과 위층 간판을 만드는 도구. zone.py에서 exec로 읽는다(동쪽 zkb 거리와 같은 코드)
S_=[f's{i}' for i in range(18)];B_=[f'b{i}' for i in range(24)];V_=[f'v{i}' for i in range(12)];ar=lambda k:(AO[k][2]-AO[k][0])*4096/((AO[k][3]-AO[k][1])*2432)
def awning(F,a,b,z,d,mats,o=0.,n=None):
    n=n or max(3,int((b-a)/.3))
    for i in range(n):u0,u1=a+(b-a)*i/n,a+(b-a)*(i+1)/n;m=mats[i%len(mats)];F.q(m,u0,u1,z-d*.45,z,o+d,o,res=None);F.q(m,u0,u1,z-d*.45-.2,z-d*.45,o+d);P4(m,[F.p(u1,o+d-.005,z-d*.45),F.p(u0,o+d-.005,z-d*.45),F.p(u0,o-.005,z-.01),F.p(u1,o-.005,z-.01)],None)
def bay(F,a,b,o,g,zt,t,i,sg=None):
    """가게 한 칸. o는 앞면 자리, t: s 가게, w 진열창, d 셔터, e 유리문, p 벽과 포스터, r 식당, g 물건을 쌓은 가게, c 편의점"""
    m=(a+b)/2;zs=min(g+(2.75 if t=='r' else 3.05),zt-.5);sg=S_[(i*5+3)%18] if sg is None else sg;c=np.random.default_rng(i*7+3)
    def side_(dp,mt):
        for s,v in((1,a),(-1,b)):Q=[F.p(v,o,g),F.p(v,o-dp,g),F.p(v,o-dp,zs),F.p(v,o,zs)];P4(mt,Q if s>0 else [Q[1],Q[0],Q[3],Q[2]],.25,(1.6,1.6))
    if t in 'swec':
        dp=1.1 if t!='e' else .9;F.q('zg_cream',a,b,g,zs,o-dp,res=.25);F.pan('win%d'%(i%2) if t!='c' else 'win1',m,b-a-.1,zs-g-.3,g+.1,o=o-dp+.02,lit=t=='c',frame=None);F.h('zg_hall' if t!='w' else 'zg_cream',a,b,o-dp,o,g+(.35 if t=='w' else .015),res=.2,uvm=2.4);F.h('zg_cream',a,b,o-dp,o,zs,True,res=.25);side_(dp,'zg_cream')
        F.box('zg_glow',a+.3,b-.3,o-dp*.55,o-dp*.45,zs-.05,zs-.01,'b');LAMPS.append((*F.p(m,o-dp*.5,0)[:2],zs-.12,8));gb=g+(.35 if t=='w' else 0)
        if t=='w':F.q('zg_granite',a,b,g-.4,g+.35,o,res=.2,uvm=2.4)
        F.q('kglasst',a,b,gb,zs,o);n=max(2,int((b-a)/1.5));[F.box('zg_metal' if t!='s' or i%3 else 'zkb_blk',v-.03,v+.03,o-.05,o+.03,gb,zs,'flr') for v in np.linspace(a+.03,b-.03,n+1)];F.box('zg_metal',a,b,o-.05,o+.03,zs-.06,zs,'fb')
        for v in np.arange(a+.6,b-.5,.95):h=c.uniform(.5,1.5) if t!='w' else c.uniform(.3,.7);h=min(h,1.0);F.box(('zg_white','zkb_wood','zg_steel','zg_cream','zg_metal','zkb_blk')[c.integers(6)],v-.40,v+.40,o-dp+.05,o-dp+.45,gb+.015,gb+.015+h,'flrt');F.pan('goods',v,.78,.16,gb+.02+h,o=o-dp+.34,frame=None)
    elif t=='r':                                                              # 나무 칸막이 식당: 안은 누런 불빛, 등롱과 차림표
        dp=1.;F.q('zkb_wood',a,b,g,zs,o-dp,res=.25,uvm=1.6);F.h('zg_step',a,b,o-dp,o,g+.015,res=.2,uvm=1.2);F.h('zkb_wood',a,b,o-dp,o,zs,True,res=.25);side_(dp,'zkb_wood');F.box('zkb_warm',a+.4,b-.4,o-dp*.6,o-dp*.4,zs-.06,zs-.01,'b');LAMPS.append((*F.p(m,o-dp*.5,0)[:2],zs-.12,1));k=int(c.integers(2,4));w=(b-a)/k
        F.pan('menu2',m,min(2.2,b-a-.6),min(1.25,(b-a-.6)/1.75),g+1.05,o=o-dp+.03,lit=True,frame=None)
        for j in range(k):
            u0,u1=a+w*j,a+w*(j+1)
            if j==i%k:F.box('zkb_wood',u0+.05,u0+.13,o-.08,o+.02,g,zs,'flr');[F.q(('zg_navy','zkb_redp','zg_cream')[i%3],u0+.2+(w-.4)*q/4+.01,u0+.2+(w-.4)*(q+1)/4-.01,zs-.75,zs-.08,o-.03) for q in range(4)]
            else:
                F.box('zkb_wood',u0,u1,o-.12,o,g-.3,g+.85,'ft',.2,1.6);F.q('kglasst',u0,u1,g+.85,zs,o-.05);[F.box('zkb_wood',v-.025,v+.025,o-.08,o,g+.85,zs,'flr') for v in np.linspace(u0+.03,u1-.03,5)];F.box('zkb_wood',u0,u1,o-.08,o,g+1.7,g+1.76,'fbt')
        [lantern(F.p(v,o+.32,0),zs-.52) for v in np.arange(a+.35,b-.2,.62)] if i%2 else awning(F,a+.1,b-.1,zs+.12,.8,(('zkb_redp',),('zg_navy',),('zkb_grn',),('zg_cream',))[i%4],o)
        F.pan('m%d'%(i%4),b-.33,.5,.71,g+1.05,o=o+.03,lit=True)
    elif t=='g':
        F.pan('goods',m,b-a-.06,zs-g-.35,g+.25,o=o-.55,lit=True,frame=None);F.box('zkb_redp',a,b,o-.9,o-.1,g-.2,g+.42,'ft');F.h('zg_white',a,b,o-.6,o,zs,True);side_(.6,'zg_white');F.box('zg_glow',a+.2,b-.2,o-.3,o-.2,zs-.05,zs-.01,'b');LAMPS.append((*F.p(m,o-.2,0)[:2],zs-.12,8));F.pan('goods',m,b-a-.1,.5,g-.06,o=o-.08,frame=None)
    elif t=='d':F.q('zg_shut',a,b,g-.05,zs,o-.03,res=.2,uvm=1.9);F.box('zg_steel',m-.02,m+.02,o-.03,o+.01,g-.05,zs,'flr')
    else:F.q('zg_white',a,b,g-.4,zs,o,res=.2,uvm=1.8);F.pan('a%d'%(i%6),m,1.2,1.7,g+.75,o=o+.05,lit=True)
    F.box(('zg_white','zg_cream','zkb_blk','zkb_wood')[i%4] if t not in 'cg' else 'zg_white',a,b,o-.02,o+.10,zs,zt,'fb',.2,1.8);w=min(b-a-.2,(zt-zs-.10)*7.05)
    if sg and t not in 'pcg' and w>1.2:F.pan(sg,(a+b)/2,w,w/7.05,zs+(zt-zs-w/7.05)/2,o=o+.12,lit=t!='d',frame=None)
    if t=='c':[F.box(q,a-.1,b+.1,o,o+.16,zs+e,zs+e+.28,'flrbt') for q,e in(('zkb_grn',.1),('zg_white',.38),('zkb_blue',.66))]
has=lambda F,u0,u1,z0,z1:getattr(F,'W',None) is None or F.W.buffer(.12).contains(box(max(u0,0.),z0,min(u1,F.L),z1))
def upper(k,F,zt,H,rate,nb,seed):
    """층마다 붙은 간판과 벽에서 튀어나온 세로 간판 줄"""
    c=np.random.default_rng(seed);fl=3.4;nf=int((H-zt-1.)/fl);top=min(nf,8)
    for j in range(nf+1):
        if c.random()<.75 and has(F,.1,F.L-.1,zt+j*fl-.05,zt+j*fl+.05):F.box('zg_fin' if seed%3 else 'zg_finl',.02,F.L-.02,0,.10,zt+j*fl-.08,zt+j*fl+.06,'ftb')
    if seed%2:[F.box('zg_finl',u,u+.28,0,.14,zt,H-.3,'flr') for u in(0.,F.L-.28) if has(F,u,u+.28,zt+.1,H-.5)]
    us=[.5,F.L-.5][:nb] if F.L>4.4 else [.5][:min(nb,1)]
    for q,u in enumerate(us):
        if c.random()<.35 and top>=3 and has(F,u-.2,u+.2,zt+.5,min(H-.1,zt+5.7)):k_=V_[c.integers(12)];blade(F,u,zt+.5,k_,.95,3.9 if top<5 else 5.2);z=zt+(4.6 if top<5 else 5.9)
        else:z=zt+.4
        zmax=min(H,zt+top*fl)*1.-(H-zt)*c.uniform(0,.45);w_=c.uniform(.72,1.05);h_=w_*c.uniform(1.2,1.5)
        while z+h_<zmax and has(F,u-.2,u+.2,z,z+h_):blade(F,u,z,B_[c.integers(24)],w_,h_);z+=h_+(.10 if c.random()<.72 else c.uniform(1.,3.4))
    lo=1.1 if len(us) else .3;hi=F.L-(1.1 if len(us)>1 else .3)
    for j in range(top):
        if not has(F,lo,hi,zt+j*fl+.1,min(H-.1,zt+j*fl+3.2)):continue
        if c.random()<rate and hi-lo>1.6:
            e=c.random()
            if e<.25 and hi-lo>3.:key=('g2','g3','g4','g5')[c.integers(4)];w=min(hi-lo,2.5*ar(key));F.pan(key,(lo+hi)/2,w,w/ar(key),zt+j*fl+.35,o=.16,lit=True)
            else:key=S_[c.integers(18)];w=min(hi-lo,5.2);F.pan(key,(lo+hi)/2,w,min(1.,w/7.05*1.25),zt+j*fl+.1+(0 if e<.7 else 2.2),o=.16,lit=True)
        elif c.random()<.18 and hi-lo>2:u=c.uniform(lo+.5,hi-.5);F.box('zg_steel',u-.4,u+.4,.05,.40,zt+j*fl+.12,zt+j*fl+.72,'flrtb')       # 실외기