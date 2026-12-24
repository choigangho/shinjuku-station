# 서쪽 출구 북쪽 길의 건물 앞면을 만드는 도구. zone.py에서 exec로 읽는다(P4, Face, cube, pipe, pv 등은 앞에서 정의)
# 벽은 창 자리를 실제로 뚫고, 창은 벽 안쪽으로 물려 턱과 틀을 만든다. 창 너머 방은 zna_win 그림, 1층 가게는 실제 깊이 3m 남짓의 방
from zna_atlas import A3K,AR3,winuv
import glob as _gl
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
UV_=dict(pan=(4.8,4.8),grn=(3.6,3.6),gtl=(2.,2.),wtl=(2.,2.),brk=(2.,1.8),rbk=(2.,1.95),cob=(1.6,1.6),con=(3.6,3.6),dtl=(2.,2.),slb=(4.8,4.8))
rf=np.random.default_rng(904)
def fbx(F,k,u0,u1,o0,o1,z0,z1,f='flr',mat=AT):
    """벽에 붙은 색 상자(빛은 꼭짓점에 굽는다)"""
    c=[uc(k)]*4;q=lambda *P:P4(mat,[F.p(*p) for p in P],None,uv=c)
    if 'f' in f:q((u0,o1,z0),(u1,o1,z0),(u1,o1,z1),(u0,o1,z1))
    if 'k' in f:q((u1,o0,z0),(u0,o0,z0),(u0,o0,z1),(u1,o0,z1))
    if 'l' in f:q((u0,o0,z0),(u0,o1,z0),(u0,o1,z1),(u0,o0,z1))
    if 'r' in f:q((u1,o1,z0),(u1,o0,z0),(u1,o0,z1),(u1,o1,z1))
    if 't' in f:q((u0,o1,z1),(u1,o1,z1),(u1,o0,z1),(u0,o0,z1))
    if 'b' in f:q((u0,o0,z0),(u1,o0,z0),(u1,o1,z0),(u0,o1,z0))
def tbx(F,m,u0,u1,o0,o1,z0,z1,f='flr',res=None):
    """무늬 있는 재질의 상자. 그림은 벽과 이어지게 놓임"""
    um,vm=UV_[m];q=lambda P,w:P4('zna_'+m,[F.p(*p) for p in P],res,uv=[(a/um,-b/vm) for a,b in w])
    if 'f' in f:q([(u0,o1,z0),(u1,o1,z0),(u1,o1,z1),(u0,o1,z1)],[(u0,z0),(u1,z0),(u1,z1),(u0,z1)])
    if 'l' in f:q([(u0,o0,z0),(u0,o1,z0),(u0,o1,z1),(u0,o0,z1)],[(o0,z0),(o1,z0),(o1,z1),(o0,z1)])
    if 'r' in f:q([(u1,o1,z0),(u1,o0,z0),(u1,o0,z1),(u1,o1,z1)],[(-o1,z0),(-o0,z0),(-o0,z1),(-o1,z1)])
    if 't' in f:q([(u0,o1,z1),(u1,o1,z1),(u1,o0,z1),(u0,o0,z1)],[(u0,-o1),(u1,-o1),(u1,-o0),(u0,-o0)])
    if 'b' in f:q([(u0,o0,z0),(u1,o0,z0),(u1,o1,z0),(u0,o1,z0)],[(u0,o0),(u1,o0),(u1,o1),(u0,o1)])
def wall(F,m,u0,u1,z0,z1,holes=(),o=0.,res=None,du=0.):
    """구멍 뚫린 벽. holes: (u0,u1,z0,z1). z0은 땅을 따라가는 함수여도 됨"""
    zb=[float(z0(u)) for u in(u0,u1)] if callable(z0) else [z0,z0];W=Polygon([(u0,zb[0]),(u1,zb[1]),(u1,z1),(u0,z1)])
    if holes:W=W.difference(unary_union([box(a,c,b,d) for a,b,c,d in holes]))
    um,vm=UV_[m];lo=min(zb);res=res or (.35 if lo<12 else .8);step=8.;n=max(1,int(np.ceil((z1-lo)/step)))
    for i in range(n):
        a,b=lo+(z1-lo)*i/n,lo+(z1-lo)*(i+1)/n
        for q in polys(W.intersection(box(u0-1,a,u1+1,b))):
            x0,y0,x1,y1=q.bounds;w,h=max(2,int((x1-x0)/res)+1),max(2,int((y1-y0)/res)+1);X,Y=np.meshgrid(np.linspace(x0,x1,w),np.linspace(y0,y1,h));nn=np.r_[F.n,0];P=lambda u,z:np.stack([F.a[0]+F.d[0]*u+F.n[0]*o,F.a[1]+F.d[1]*u+F.n[1]*o,z],-1);ch=B.chart(P(X,Y)+nn*.006,np.broadcast_to(nn,(h,w,3)));v,f=tri(orient(q));B.addfix('zna_'+m,P(v[:,0],v[:,1]),np.tile(nn,(len(v),1)),np.c_[(v[:,0]+du)/um,-v[:,1]/vm],f,B.cuv(ch,(v[:,0]-x0)/max(x1-x0,1e-6),(v[:,1]-y0)/max(y1-y0,1e-6)))
_rc=[0]
def room(F,u0,u1,z0,z1,o,up_=True,i=None,sub=False):
    """창 너머 방 그림 한 칸"""
    _rc[0]+=1;i=int((_rc[0]*7+int(abs(F.a[0]*3+z0)))%24)+(0 if up_ else 24) if i is None else i;i=i if up_ else 24+i%16;P4('zna_win',[F.p(u0,o,z0),F.p(u1,o,z0),F.p(u1,o,z1),F.p(u0,o,z1)],None,uv=winuv(i,*(sub or (0,0,1,1))))
def win(F,u0,u1,z0,z1,m,d=.16,nx=1,nz=0,fk='stl',sill=True,up_=True,o=0.,fw=.045,cells=None,det=True):
    """벽 속으로 물린 창 하나: 턱, 틀, 창살, 창턱과 방 그림"""
    i_=o-d;q=lambda P:P4('zna_'+m,[F.p(*p) for p in P],None,uv=[(0,0),(d/2,0),(d/2,-(z1-z0)/2),(0,-(z1-z0)/2)])
    q([(u0,i_,z0),(u0,i_,z1),(u0,o,z1),(u0,o,z0)][::-1]);q([(u1,o,z0),(u1,o,z1),(u1,i_,z1),(u1,i_,z0)][::-1]);P4('zna_'+m,[F.p(u0,i_,z1),F.p(u1,i_,z1),F.p(u1,o,z1),F.p(u0,o,z1)],None,(2.,2.));P4('zna_'+m,[F.p(u0,o,z0),F.p(u1,o,z0),F.p(u1,i_,z0),F.p(u0,i_,z0)],None,(2.,2.))
    n=nx if cells is None else cells
    for j in range(n):a,b=u0+(u1-u0)*j/n,u0+(u1-u0)*(j+1)/n;room(F,a,b,z0,z1,i_+.004,up_)
    f='flr' if det else 'f';e=i_+.05
    fbx(F,fk,u0,u1,i_,e,z0,z0+fw,'ft' if det else 'f');fbx(F,fk,u0,u1,i_,e,z1-fw,z1,'fb' if det else 'f')
    for j in range(nx+1):x=u0+fw/2+(u1-u0-fw)*j/nx;fbx(F,fk,x-fw/2,x+fw/2,i_,e+(.012 if 0<j<nx else 0),z0,z1,f)
    for j in range(1,nz+1):z=z0+(z1-z0)*j/(nz+1);fbx(F,fk,u0,u1,i_,e,z-fw/2,z+fw/2,'ftb' if det else 'f')
    if sill:fbx(F,'lgry' if sill is True else sill,u0-.03,u1+.03,o-.02,o+.05,z0-.05,z0+.005,'flrtb' if det else 'ft')
def grid_(F,u0,u1,w,gap,off=0.):
    n=max(1,int((u1-u0+gap-2*off)/(w+gap)));p=(u1-u0)/n;return [(u0+p*(i+.5)-w/2,u0+p*(i+.5)+w/2) for i in range(n)]
def punched(F,m,z0,z1,fl=3.4,w=1.5,h=1.6,gap=1.1,sh=.9,nx=2,fk='stl',u0=0.,u1=None,skip=0.,o=0.,d=.16,ac=.0,band=None):
    """층마다 뚫린 창"""
    u1=F.L if u1 is None else u1;nf=max(1,int(round((z1-z0-.4)/fl)));fl=(z1-z0-.4)/nf;H=[]
    for j in range(nf):
        for a,b in grid_(F,u0,u1,w,gap):
            if rf.random()<skip:continue
            H.append((a,b,z0+j*fl+sh,z0+j*fl+sh+h))
    wall(F,m,u0,u1,z0,z1,H,o)
    for a,b,c,e in H:
        near=c<16;win(F,a,b,c,e,m,d,nx,0,fk,True,True,o,det=near)
        if rf.random()<ac:L=loc(F,(a+b)/2,o+.05,c-.75);acunit(L.at(0,.22,0),feet=False);bracket(L.at(0,0,-.02))
    if band:[fbx(F,band,u0,u1,o,o+.05,z0+j*fl-.06,z0+j*fl+.06,'ftb') for j in range(1,nf+1)]
    return nf,fl
def ribbon(F,m,z0,z1,fl=3.6,sh=1.1,h=1.9,mw=1.2,fk='dgry',u0=0.,u1=None,o=0.,d=.12,proud=.0,cap=None):
    """띠 모양의 창: 흰 띠와 어두운 유리가 번갈아 나옴"""
    u1=F.L if u1 is None else u1;nf=max(1,int(round((z1-z0-.8)/fl)));fl=(z1-z0-.8)/nf;n=max(1,int(round((u1-u0)/mw)))
    for j in range(nf+1):
        a=z0+j*fl+(sh-fl+h if j else 0);b=z0+j*fl+sh if j<nf else z1
        wall(F,m,u0,u1,a if j else z0,b,(),o+proud)
        if j<nf:
            c,e=z0+j*fl+sh,z0+j*fl+sh+h
            for i in range(n):x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;room(F,x0,x1,c,e,o-d)
            for i in range(n+1):x=u0+(u1-u0)*i/n;fbx(F,fk,max(u0,x-.025),min(u1,x+.025),o-d,o-d+.06,c,e,'flr' if c<20 else 'f')
            P4('zna_'+m,[F.p(u0,o+proud,c),F.p(u1,o+proud,c),F.p(u1,o-d,c),F.p(u0,o-d,c)],None,(2.,2.));P4('zna_'+m,[F.p(u0,o-d,e),F.p(u1,o-d,e),F.p(u1,o+proud,e),F.p(u0,o+proud,e)],None,(2.,2.))
            if cap:fbx(F,cap,u0,u1,o+proud-.01,o+proud+.06,c-.09,c+.0,'ftb');fbx(F,cap,u0,u1,o+proud-.01,o+proud+.04,e,e+.07,'ftb')
    return nf,fl
def curtain(F,z0,z1,fl=3.8,mw=1.4,fk='stl',u0=0.,u1=None,o=0.,sp=.8,spk='zna_win',fin=.07,mat='con'):
    """유리 커튼월: 층 사이의 흐린 판, 세로 살과 가로 살"""
    u1=F.L if u1 is None else u1;nf=max(1,int(round((z1-z0)/fl)));fl=(z1-z0)/nf;n=max(1,int(round((u1-u0)/mw)))
    for j in range(nf):
        a=z0+j*fl
        for i in range(n):x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;room(F,x0,x1,a+sp,a+fl,o);room(F,x0,x1,a,a+sp,o,i=5,sub=(0,.3,1,.45))
        for z in(a,a+sp):fbx(F,fk,u0,u1,o,o+fin*.7,z-.025,z+.025,'ftb' if a<20 else 'f')
    for i in range(n+1):x=u0+(u1-u0)*i/n;x=min(max(x,u0+.025),u1-.025);fbx(F,fk,x-.025,x+.025,o,o+fin,z0,z1,'flr')
    fbx(F,fk,u0,u1,o,o+.1,z1-.05,z1+.05,'ftb');return nf,fl
def louv(F,z0,z1,u0,u1,k='lgry',p=.22,o=0.,d=.10):
    fbx(F,'dgry',u0,u1,o-.02,o,z0,z1,'f')
    for z in np.arange(z0+.03,z1-.05,p):P4(AT,[F.p(u0,o+d,z),F.p(u1,o+d,z),F.p(u1,o+.02,z+p*.62),F.p(u0,o+.02,z+p*.62)],None,uv=[uc(k)]*4);P4(AT,[F.p(u0,o+.02,z+.0),F.p(u1,o+.02,z),F.p(u1,o+d,z),F.p(u0,o+d,z)],None,uv=[uc('dgry')]*4)
    for x in np.linspace(u0,u1,max(2,int((u1-u0)/2.2)+1)):fbx(F,k,x-.03,x+.03,o,o+d+.03,z0,z1,'flr')
def sg(F,k,u,w,z,o=.12,lit=False,h=None,edge='dgry',back=0.):
    """벽 간판: 두께 있는 상자와 그림"""
    h=h or w/AR3(k);fbx(F,edge,u-w/2-.03,u+w/2+.03,back,o,z-.03,z+h+.03,'flrtb');P4('zna_lit' if lit else 'zna_at',[F.p(u-w/2,o+.004,z),F.p(u+w/2,o+.004,z),F.p(u+w/2,o+.004,z+h),F.p(u-w/2,o+.004,z+h)],None,uv=A3K[k],sub=(max(1,int(w)),1));return h
def bl(F,k,u,z,w,h=None,lit=True,o=.15,t=.20,edge='lgry'):
    """튀어나온 세로 간판: 앞뒤에 그림, 두 줄 받침"""
    h=h or w/AR3(k);A=F.p(u,o,z);C=F.p(u,o+w,z)
    for s in(1,-1):
        a,b=(A,C) if s>0 else (C,A);G=Face(a[:2],b[:2]);e=G.n*t/2;G=Face(G.a+e,G.b+e);P4('zna_lit' if lit else 'zna_at',[G.p(.03,.004,z+.03),G.p(G.L-.03,.004,z+.03),G.p(G.L-.03,.004,z+h-.03),G.p(.03,.004,z+h-.03)],None,uv=A3K[k],sub=(1,max(1,int(h/1.5))));fbx(G,edge,0,G.L,-t/2,0,z,z+h,'ftblr')
    for q in(z+h*.15,z+h*.85):pipe([F.p(u,0,q),F.p(u,o+.05,q)],.03,5,'dgry')
def stackv(F,u,z,ks,w=.95,h=.62,lit=True):
    """층 안내 간판 줄"""
    for i,k in enumerate(ks):bl(F,k,u,z+i*(h+.05),w,h,lit)
_ft={}
def letters(F,txt,font,u,z,h,o=.05,d=.14,k='red',side=None,sp=.04):
    """두께 있는 글자. 글꼴의 외곽선을 세모로 나눔(u는 왼쪽 끝)"""
    if font not in _ft:f=TTFont(_gl.glob(os.environ.get('FONTS','/tmp/w/fonts')+'/'+font+'*.ttf')[0]);_ft[font]=(f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm)
    gs,cm,em=_ft[font];s=h/(em*.86);x=u;n3=np.r_[F.n,0]
    for ch in txt:
        g=gs[cm[ord(ch)]];pen=DecomposingRecordingPen(gs);g.draw(pen);C=[];cur=[]
        for op,a in pen.value:
            if op=='moveTo':cur=[a[0]]
            elif op=='lineTo':cur.append(a[0])
            elif op=='qCurveTo':
                a=list(a)
                if a[-1] is None:a=a[:-1];st=((a[0][0]+a[-1][0])/2,(a[0][1]+a[-1][1])/2);a=a+[st];cur=[st]
                p0=cur[-1];pts=a
                for i in range(len(pts)-1):
                    c=pts[i];e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2);cur+=[tuple((1-t)**2*np.array(p0)+2*t*(1-t)*np.array(c)+t*t*np.array(e)) for t in(.33,.67,1.)];p0=e
            elif op=='curveTo':p0=cur[-1];cur+=[tuple((1-t)**3*np.array(p0)+3*t*(1-t)**2*np.array(a[0])+3*t*t*(1-t)*np.array(a[1])+t**3*np.array(a[2])) for t in(.25,.5,.75,1.)]
            elif op in('closePath','endPath') and len(cur)>2:C.append(cur);cur=[]
        S=None
        for c in sorted([Polygon(c).buffer(0) for c in C],key=lambda p:-p.area):S=c if S is None else S.symmetric_difference(c)
        for q in polys(S.simplify(em*.004)) if S is not None else []:
            q=orient(q);v,f=tri(q);V=np.array([F.p(x+a*s,o+d,z+b*s) for a,b in v]);cpt(AT,V,np.tile(n3,(len(V),1)),f,k)
            for r in [q.exterior,*q.interiors]:
                c=np.array(r.coords)
                for a,b in zip(c,c[1:]):P4(AT,[F.p(x+a[0]*s,o,z+a[1]*s),F.p(x+b[0]*s,o,z+b[1]*s),F.p(x+b[0]*s,o+d,z+b[1]*s),F.p(x+a[0]*s,o+d,z+a[1]*s)][::-1],None,uv=[uc(side or k)]*4)
        x+=(g.width*s)+sp
    return x-u
def flood(F,u,z,o=.0,r=.7):
    """벽의 투광등: 팔 끝에 네모난 등"""
    pipe([F.p(u,o,z),F.p(u,o+r*.6,z+.05),F.p(u,o+r,z)],.022,6,'lgry');L=loc(F,u,o+r,z).tip(-.9);cube(L,'lgry',-.24,.24,-.07,.07,-.18,.18,.02);cube(L,'wht',-.21,.21,-.075,-.07,-.15,.15,0,f='x',mat=AT)
def shutter(F,u0,u1,z0,z1,o=-.12,box_=True):
    slats(F,u0,u1,z0,z1,o);[fbx(F,'stl',x-.035,x+.035,o-.02,o+.05,z0,z1,'flr') for x in(u0+.035,u1-.035)];fbx(F,'gry',u0,u1,o,o+.035,z0,z0+.09,'ft')
    if box_:fbx(F,'lgry',u0,u1,o,o+.18,z1-.32,z1,'fb')
    fbx(F,'dgry',(u0+u1)/2-.06,(u0+u1)/2+.06,o,o+.03,z0+.42,z0+.46,'ftb')
def shell(F,u0,u1,g,zs,dp,wl,fc,cl='wht',o=-.10,lt=8,warm=False,lamps=None):
    """가게 방: 바닥, 천장, 뒷벽, 옆벽, 천장등"""
    c=lambda k:[uc(k)]*4;q=lambda k,P,sub=None:P4(AT,[F.p(*p) for p in P],None,uv=c(k),sub=sub);n=max(2,int((u1-u0)/1.2));b=o-dp
    ground_=lambda:P4('zna_slb' if fc=='slb' else 'zg_hall' if fc=='hall' else 'zg_step',[F.p(u0,o,g),F.p(u1,o,g),F.p(u1,b,g),F.p(u0,b,g)],.3,(2.4,2.4));ground_()
    for i in range(n):x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;q(wl,[(x0,b,g),(x1,b,g),(x1,b,zs),(x0,b,zs)],(1,3));q(cl,[(x0,b,zs),(x1,b,zs),(x1,o,zs),(x0,o,zs)],(1,3))
    q(wl,[(u0,o,g),(u0,b,g),(u0,b,zs),(u0,o,zs)],(3,3));q(wl,[(u1,b,g),(u1,o,g),(u1,o,zs),(u1,b,zs)],(3,3))
    if lamps is None:lamps=max(1,int((u1-u0)/2.2))
    for i in range(lamps):
        x=u0+(u1-u0)*(i+.5)/lamps
        for y in(.30,.72):
            if warm:pipe([F.p(x,o-dp*y,zs),F.p(x,o-dp*y,zs-.55)],.005,3,'blk');rev(loc(F,x,o-dp*y,zs-.78),[(.13,0),(.12,.06),(.03,.20),(.001,.23)],'blk',10);rev(loc(F,x,o-dp*y,zs-.78),[(.001,-.01),(.06,.01),(.10,.03)],'lyel',8,LIT)
            else:fbx(F,'wht',x-.6,x+.6,o-dp*y-.09,o-dp*y+.09,zs-.035,zs-.002,'bflr',LIT)
        LAMPS.append((*F.p(x,o-dp*.45,0)[:2],zs-(.8 if warm else .15),1 if warm else lt))
def glaz(F,u0,u1,z0,z1,n,o=-.10,fk='stl',tr=None,door=None):
    """유리벽: 살과 문. door는 문이 있는 칸 번호"""
    F.q('kglasst',u0,u1,z0,z1,o)
    for i in range(n+1):x=min(max(u0+(u1-u0)*i/n,u0+.03),u1-.03);fbx(F,fk,x-.03,x+.03,o-.04,o+.04,z0,z1,'flrk')
    fbx(F,fk,u0,u1,o-.04,o+.04,z0,z0+.09,'ftk');fbx(F,fk,u0,u1,o-.04,o+.04,z1-.07,z1,'fbk')
    if tr:fbx(F,fk,u0,u1,o-.04,o+.04,tr-.03,tr+.03,'fbtk')
    for i in door or ():a,b=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;[pipe([F.p(x,o+.08,z0+.75),F.p(x,o+.08,z0+1.45)],.014,6,'chr') for x in(b-.12,)];P4('zna_at',[F.p(a+.2,o+.045,z0+1.35),F.p(a+.42,o+.045,z0+1.35),F.p(a+.42,o+.045,z0+1.5),F.p(a+.2,o+.045,z0+1.5)],None,uv=A3K['stk'])
def table2(L,k='brn'):
    cube(L,k,-.32,.32,-.32,.32,.70,.735,.008);pipe(L.pt([(0,0,0),(0,0,.70)]),.03,6,'blk');cube(L,'blk',-.2,.2,-.2,.2,0,.025,.005)
    for s in(1,-1):q=L.at(0,s*.52,0);cube(q,k,-.2,.2,-.19,.19,.42,.46,.008);cube(q,k,-.2,.2,s*.18-.015,s*.18+.015,.50,.88,.008);[pipe(q.pt([(x,y,0),(x,y,.43)]),.014,4,'blk') for x in(-.17,.17) for y in(-.16,.16)]
def cards(F,u,o,z,k,w):P4('zna_lit',[F.p(u-w/2,o,z),F.p(u+w/2,o,z),F.p(u+w/2,o,z+w/AR3(k)),F.p(u-w/2,o,z+w/AR3(k))],None,uv=A3K[k])
PVI=lambda n:[PV.INFO[n]['max'][i]-PV.INFO[n]['min'][i] for i in range(3)]
def put(F,n,u,o,z,rot=0.,ob=False):
    """소품: 정면이 거리 쪽(rot=pi이면 안쪽)"""
    p=F.p(u,o,z);y=F.n*np.cos(rot)+F.d*np.sin(rot);PV.place(B,n,p[0],p[1],PV.facing(y[0],y[1]),z,collide=False);PVN[n]=PVN.get(n,0)+1
    if ob:w,d,_=PVI(n);obs(Point(p[:2]).buffer(min(.6,max(w,d)/2),quad_segs=2))
def store(F,u0,u1,g,zs,t,o=-.10,dp=3.3,seed=0):
    """1층 가게 한 칸. t: drug mini wood cafe pub shut lobby show ramen garage"""
    w=u1-u0;c=np.random.default_rng(seed+int(abs(F.a[0]*10)));m=(u0+u1)/2;b=o-dp
    if t=='shut':shutter(F,u0,u1,g-.15,zs);return
    if t in('drug','mini','show'):
        shell(F,u0,u1,g+.03,zs,dp,'wht' if t!='show' else 'bei','hall');n=max(2,int(round(w/1.25)));glaz(F,u0,u1,g+.03,zs,n,o,'stl',g+2.35,(n//2,))
        P=('shelf_mix','shelf_drink','shelf_snack') if t=='drug' else ('cooler','shelf_drink','cooler') if t=='mini' else ('shelf_low',);x=u0+.1;i=0
        while x<u1-.6:
            k=P[i%len(P)];q=PVI(k)[0]
            if x+q>u1:break
            put(F,k,x+q/2,b+.32,g+.03);x+=q+.06;i+=1
        x=u0+.8;i=0
        while x<u1-.8 and t!='show':put(F,'gondola' if i%2 else 'shelf_low',x,o-1.35-.1*(i%2),g+.03,rot=1.5708 if i%3==1 else 0);x+=1.55;i+=1
        put(F,'register',u1-.9 if seed%2 else u0+.9,o-.75,g+.03,rot=1.5708*(1 if seed%2 else -1))
        for i in range(n):
            if i==n//2:continue
            a,e=u0+w*i/n,u0+w*(i+1)/n
            if t=='drug' or i%2==0:cards(F,(a+e)/2,o+.012,g+.35,('fp%d'%c.integers(8) if t=='mini' else 'ps%d'%c.integers(4)),min(.62,e-a-.2))
    elif t in('wood','pub','cafe','ramen'):
        k=dict(wood='wood',pub='dgrn',cafe='dbrn',ramen='dred')[t];shell(F,u0,u1,g+.03,zs,dp,dict(wood='lwood',pub='dbrn',cafe='bei',ramen='lwood')[t],'step','brn' if t!='ramen' else 'wht',o,1,True)
        cube(loc(F,m,b+1.0,g+.03),'wood' if t!='pub' else 'dbrn',-w*.40,w*.40,-.22,.22,0,1.02,.015);[stool(loc(F,x,b+1.55,g+.03),i) for i,x in enumerate(np.arange(u0+.7,u1-.5,.62))]
        [bottle(loc(F,x,b+.14,g+1.55+.42*(i%2)),i,near=False) for i,x in enumerate(np.arange(u0+.4,u1-.4,.10))];[cube(loc(F,m,b,z),'dbrn',-w*.42,w*.42,0,.26,-.03,0,.003) for z in(g+1.55,g+1.97)]
        if w>2.6:[table2(loc(F,x,o-.62,g+.03,1.5708)) for x in np.arange(u0+.9,u1-.6,1.75)]
        n=max(2,int(round(w/1.05)));dr=c.integers(n);sl=.78;uu=[u0+w*i/n for i in range(n+1)]
        for i in range(n):
            a,e=uu[i],uu[i+1]
            if i==dr:fbx(F,k,a+.06,e-.06,o-.03,o+.02,g+.06,g+.42,'ftk');F.q('kglasst',a,e,g+.42,g+2.1,o);fbx(F,k,a+.05,a+.12,o-.03,o+.02,g+.05,g+2.1,'flrk');fbx(F,k,e-.12,e-.05,o-.03,o+.02,g+.05,g+2.1,'flrk');pipe([F.p(e-.15,o+.06,g+.9),F.p(e-.15,o+.06,g+1.35)],.013,6,'chr')
            else:
                fbx(F,k,a,e,o-.10,o+.02,g-.3,g+sl,'ftk');[fbx(F,'dbrn' if t!='wood' else 'brn',x-.006,x+.006,o+.018,o+.024,g-.1,g+sl-.03,'f') for x in np.arange(a+.09,e,.105)];F.q('kglasst',a,e,g+sl,g+2.1,o);fbx(F,k,a-.02,e+.02,o-.10,o+.06,g+sl,g+sl+.045,'flrtbk')
                if t in('wood','ramen'):[fbx(F,k,x-.012,x+.012,o-.02,o+.02,g+sl,g+2.1,'flrk') for x in np.linspace(a,e,5)[1:-1]]
        for x in uu:fbx(F,k,max(u0,x-.05),min(u1,x+.05),o-.06,o+.05,g-.2,zs,'flrk')
        fbx(F,k,u0,u1,o-.06,o+.05,g+2.1,g+2.2,'fbtk');F.q('kglasst',u0,u1,g+2.2,zs,o)
        if t in('wood','ramen'):noren(F,seed%8,uu[dr]+.05,uu[dr+1]-.05,g+2.12,.46,o+.09,3,seed)
        cards(F,uu[dr]-.0+.5*(-1 if dr else 1)*1.+(0 if dr else w/n+.0),o+.06,g+1.05,'mn%d'%(seed%3),.42)
        if t!='cafe':[lantern_y(loc(F,x,o+.35,g+2.75),int(x*3)%10,.15,.42) for x in np.arange(u0+.35,u1-.2,.72)]
    elif t=='lobby':
        shell(F,u0,u1,g+.06,zs,2.6,'lgry','hall',lamps=1);P4('zna_at',[F.p(m-.55,o-2.58,g+.06),F.p(m+.55,o-2.58,g+.06),F.p(m+.55,o-2.58,g+2.2),F.p(m-.55,o-2.58,g+2.2)],None,uv=A3K['elv']);sg(F,'dir',u0+.32,.44,g+1.0,o-.35,True);n=2 if w>1.7 else 1;glaz(F,u0,u1,g+.06,zs,n,o,'stl',g+2.25,(0,));G=Face(F.p(u1-.02,o-.4,0)[:2],F.p(u1-.02,o-2.2,0)[:2]);G=G if G.n@F.d<0 else Face(G.b,G.a);P4('zna_at',[G.p(.3,.01,g+.9),G.p(1.3,.01,g+.9),G.p(1.3,.01,g+1.75),G.p(.3,.01,g+1.75)],None,uv=A3K['mail'])
    elif t=='steel':fbx(F,'gry',u0,u1,o-.1,o-.05,g,zs,'f');P4('zna_at',[F.p(m-.45,o-.04,g),F.p(m+.45,o-.04,g),F.p(m+.45,o-.04,min(zs,g+2.05)),F.p(m-.45,o-.04,min(zs,g+2.05))],None,uv=A3K['door'])
def roofkit(P,z,seed,sgk=None):
    """옥상: 난간벽 윗면, 물탱크, 냉방기, 승강기 탑"""
    g=np.random.default_rng(seed);q=P.buffer(-1.6)
    if q.is_empty:return
    ring('zna_con',P.buffer(-.18,join_style=2),z-.9,z,True,None,3.6,9.);sheet('zg_conc',P,z-.9,3.);sheet('zg_steel',P.difference(P.buffer(-.18,join_style=2)),z+.0,2.);x0,y0,x1,y1=q.bounds
    for i in range(int(min(14,q.area/16))):
        x,y=g.uniform(x0,x1),g.uniform(y0,y1)
        if q.contains(Point(x,y)):L=Loc((x,y,z-.9),(.98,-.2,0),(.2,.98,0));cube(L,('lgry','gry','crm')[i%3],-.9,.9,-.45,.45,.1,1.5+.5*(i%2),.03);rev(L.at(.35,0,1.5+.5*(i%2)),[(.36,0),(.38,.12),(.30,.13),(.001,.05)],'dgry',12)
    c=q.representative_point();L=Loc((c.x,c.y,z-.9),(.98,-.2,0),(.2,.98,0))
    if P.area>90:prism('zna_con',Polygon([L.pt([a,b,0.])[:2] for a,b in((-2.4,-2),(2.4,-2),(2.4,2),(-2.4,2))]),z-.9,z+2.9,'zg_conc',None,3.6)
def fil(P,i,r,n=6):
    """꼭짓점 i를 반지름 r로 둥글게"""
    P=[np.array(p,float) for p in P];p,a,b=P[i],P[i-1],P[(i+1)%len(P)];u,v=(a-p)/np.hypot(*(a-p)),(b-p)/np.hypot(*(b-p));t=r/np.tan(np.arccos(u@v)/2);s,e=p+u*t,p+v*t;return P[:i]+[(1-q)**2*s+2*q*(1-q)*p+q*q*e for q in np.linspace(0,1,n+1)]+P[i+1:]
