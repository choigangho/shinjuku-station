"""차량 한 량. 자기 좌표: x 앞뒤(가운데 0), y 왼쪽, z 레일 윗면에서의 높이(m).
폭 2.95, 바닥 높이 1.13, 지붕 3.62, 연결면 사이 20.0은 공개 제원. 나머지(문 자리, 창, 좌석, 대차)는 추정값이다.
다른 크기의 차량은 styles.json의 body에 적는다(shape). 폭과 높이는 fit이 다 만든 차량을 늘이고 줄여 맞춘다."""
import numpy as np
from mesh import Builder
WP=[(.95,1.385),(1.13,1.415),(1.55,1.475),(3.10,1.475),(3.34,1.405)]          # 옆면의 높이별 반폭
RP=[(1.405,3.34),(1.27,3.45),(.95,3.55),(.5,3.605),(0.,3.62)]                 # 지붕 곡선(반쪽)
FL,TOP=1.13,3.34;HL=9.75;DW=1.30;DZ=2.98;DC=(-7.41,-2.47,2.47,7.41);TH=.09;IT=3.04;CE=3.36
wid=lambda z:float(np.interp(z,[p[0] for p in WP],[p[1] for p in WP]))
STD=dict(pitch=20.,width=2.95,floor=1.13,kz=1.,taper=0.,doors=[-7.41,-2.47,2.47,7.41],win=1.10,seat=3.22,endseat=1.40,wheel=.43,bogie=6.9,panto=True,pf=1.,ac=1.)
def shape(sty):return {**STD,**sty.get('body',{})}
def fit(G,sty,plat=None):
    """다 만든 차량을 그 노선의 폭과 높이에 맞춘다. plat: 승강장 바닥의 레일 위 높이. 차 바닥을 그보다 3cm 위에 둔다"""
    b=shape(sty)
    if 'body' not in sty:return G,lambda q:q
    fl=min(b['floor'],plat+.03) if plat else b['floor'];ky=b['width']/2.95;kz=b['kz']
    def zf(z):return np.where(z<FL,z*fl/FL,fl+(z-FL)*kz)
    def yf(y,z):return y*ky*(1-b['taper']*np.clip((z-1.9)/1.44,0,1.2)**2)
    G={{'zy_at':'zy_at2','zy_atlit':'zy_atlit2'}.get(k,k):g for k,g in G.items()}
    for k,g in G.items():
        v=g['v'].copy();v[:,1]=yf(v[:,1],v[:,2])
        if k!='zy_wheel':v[:,2]=zf(v[:,2])
        n=g['n']/np.array([1.,ky,kz]);g['v']=v;g['n']=n/np.linalg.norm(n,axis=1)[:,None]
    return G,lambda q:(q[0],float(yf(q[1],q[2])),float(zf(np.float64(q[2]))))
def car(sty,name,AT,no,cab=False,panto=False,openy=(-1,),light='zy_head',cap=9):
    BD=shape(sty);HL=BD['pitch']/2-.25;DC=BD['doors'];WN=[(p+q)/2 for p,q in zip(DC,DC[1:])];WH=BD['win'];WR=BD['wheel'];multi=sty['type']=='multi';dl=DC[-1]+DW/2;kx=HL/9.75
    C=Builder();band='zy_c_'+name;seat='zy_s_'+name;dots=sty['type']=='dots';at=lambda k,o,du,dv,m='zy_at':C.quad(m,o,du,dv,uv=AT[k],sub=(max(1,int(np.linalg.norm(du)/.4)),max(1,int(np.linalg.norm(dv)/.4))))
    def q(m,o,du,dv,s=.55,uvm=1.):C.quad(m,o,du,dv,uvm=uvm,sub=(max(1,int(np.ceil(np.linalg.norm(du)/s-.01))),max(1,int(np.ceil(np.linalg.norm(dv)/s-.01)))))
    def bx(m,x0,x1,y0,y1,z0,z1,bottom=False,s=.6):
        for o,du,dv in(((x0,y0,z0),(x1-x0,0,0),(0,0,z1-z0)),((x1,y0,z0),(0,y1-y0,0),(0,0,z1-z0)),((x1,y1,z0),(x0-x1,0,0),(0,0,z1-z0)),((x0,y1,z0),(0,y0-y1,0),(0,0,z1-z0)),((x0,y0,z1),(x1-x0,0,0),(0,y1-y0,0)))+((((x0,y1,z0),(x1-x0,0,0),(0,y0-y1,0)),) if bottom else ()):q(m,o,du,dv,s)
    X1=HL-.33 if cab else HL;cx=HL-1.47                                              # 운전실이 있는 쪽 끝, 객실 칸막이
    # 옆면의 구멍: (x0,x1,z0,z1,종류)
    H=[(c-DW/2,c+DW/2,FL,DZ,'door') for c in DC]+[(c-WH,c+WH,1.93,2.83,'win') for c in WN]+[(e-.27,e+.27,1.93,2.83,'win') for e in((.85-HL,) if cab else(.85-HL,HL-.85))]
    if cab:H.append((HL-1.2,HL-.8,2.0,2.85,'dark'))
    zs=sorted({.95,FL,1.42,1.55,1.80,1.93,2.0,2.83,2.85,DZ,3.10,TOP}|({z for q in sty['side'] for z in q[:2]} if multi else set()));xs=sorted({-HL,X1}|{v for h in H for v in h[:2]})
    hit=lambda x,z:next((h for h in H if h[0]<x<h[1] and h[2]<z<h[3]),None)
    CM=lambda k:'zy_%s_%s'%(k,name) if len(k)==1 else k                           # 색 이름: c, d, e는 그 노선의 색
    def mat(x,z):
        if multi:return next((CM(k) for a,b_,k in sty['side'] if a<z<b_),'zy_susd' if z<1.42 and not sty.get('paint') else CM(sty.get('paint','zy_sus')))
        if z>3.10:return band
        if dots:return band if any(abs(x-c)<DW/2 for c in DC) and z>DZ else 'zy_sus'
        return band if 1.42<z<1.80 else 'zy_susd' if z<1.42 else 'zy_sus'
    def panel(sg,f,z0,z1,x0,x1,m,out,s=.6):
        """옆면 조각. out이면 바깥을, 아니면 안쪽을 본다"""
        a,b=sg*f(z0),sg*f(z1);fw=(sg<0)==out
        q(m,(x0 if fw else x1,a,z0),((x1-x0) if fw else (x0-x1),0,0),(0,b-a,z1-z0),s)
    inn=lambda z:wid(z)-TH
    for sg in(-1,1):
        op=sg in openy
        for x0,x1 in zip(xs,xs[1:]):
            run=None
            for z0,z1 in zip(zs,zs[1:]):
                h=hit((x0+x1)/2,(z0+z1)/2)
                if h is None:panel(sg,wid,z0,z1,x0,x1,mat((x0+x1)/2,(z0+z1)/2),True)
                if z0>=FL and z1<=DZ+.001 and h is None and (not cab or x1<=cx+.4):panel(sg,inn,z0,z1,x0,min(x1,cx) if cab else x1,'zy_wall',False)
        panel(sg,inn,DZ,IT,-HL+.1,cx if cab else HL-.1,'zy_wall',False)
        for x0,x1,z0,z1,k in H:
            zz=[z for z in zs if z0<=z<=z1]
            if k=='dark':
                a=wid(2.4)-.012;q('zy_glass',(x0 if sg<0 else x1,sg*a,z0),((x1-x0) if sg<0 else (x0-x1),0,0),(0,0,z1-z0));continue
            d=TH if k=='win' or op else .05;fr='zy_frame'
            for a,b in zip(zz,zz[1:]):                                          # 구멍 옆 테
                o,i=(wid(a),wid(b)),(wid(a)-d,wid(b)-d)
                for x,s in((x0,1),(x1,-1)):
                    V=np.array([(x,sg*o[0],a),(x,sg*i[0],a),(x,sg*i[1],b),(x,sg*o[1],b)]);C.addfix(fr,V,np.tile((float(s),0,0),(4,1)),V[:,[1,2]],[[0,1,2],[0,2,3]])
            w0,w1=wid(z0),wid(z1)
            q('zy_sill' if k=='door' else fr,*(((x0,-w0,z0),(x1-x0,0,0),(0,d,0)) if sg<0 else ((x0,w0-d,z0),(x1-x0,0,0),(0,d,0))))
            q(fr,*(((x1,-w1,z1),(x0-x1,0,0),(0,d,0)) if sg<0 else ((x1,w1-d,z1),(x0-x1,0,0),(0,d,0))))
            e=.03;pr=.008                                                       # 바깥 테두리
            for u0,u1,v0,v1 in((x0-e,x0,z0-(e if k=='win' else 0),z1+e),(x1,x1+e,z0-(e if k=='win' else 0),z1+e),(x0,x1,z1,z1+e))+(((x0,x1,z0-e,z0),) if k=='win' else ()):
                for a,b in zip(sorted({v0,v1}|{z for z in zs if v0<z<v1}),sorted({v0,v1}|{z for z in zs if v0<z<v1})[1:]):panel(sg,lambda z:wid(z)+pr,a,b,u0,u1,fr,True,2.)
            if k=='win':                                                        # 유리: 바깥에서만 보이는 한 겹(안에서는 밖이 보인다)
                for a,b in zip(zz,zz[1:]):panel(sg,lambda z:wid(z)-.03,a,b,x0,x1,'zy_glass',True,1.2)
            if k=='win' and x1-x0>1:
                xm=x0+(x1-x0)*.42;ym=sg*(wid(2.4)-.03);bx('zy_black',xm-.025,xm+.025,ym-.02,ym+.02,z0,z1)
            if k=='door' and not op:                                            # 닫힌 문 두 짝: 창 구멍이 있는 판
                xm=(x0+x1)/2
                for l0,l1,s in((x0,xm-.006,1),(xm+.006,x1,-1)):
                    w=(l0+l1)/2;h0,h1=w-.19,w+.19;v0,v1=1.88,2.80;f=lambda z:wid(z)-.05
                    zl=sorted({FL,1.42,1.55,v0,v1,DZ}|({z for q in sty['side'] for z in q[:2] if FL<z<DZ} if multi and sty.get('leafband') else set()))
                    for u0,u1 in((l0,h0),(h0,h1),(h1,l1)):
                        for a,b in zip(zl,zl[1:]):
                            if u0==h0 and a>=v0 and b<=v1:panel(sg,lambda z:f(z)-.01,a,b,u0,u1,'zy_glass',True);continue
                            if dots:
                                A=AT['leaf_'+name];tu=lambda x:(A[0]+(A[2]-A[0])*((l1-x) if s<0 else (x-l0))/(l1-l0));tv=lambda z:A[3]+(A[1]-A[3])*(z-FL)/(DZ-FL)
                                V=np.array([(u0,sg*f(a),a),(u1,sg*f(a),a),(u1,sg*f(b),b),(u0,sg*f(b),b)]);C.addfix('zy_at',V,np.tile((0,float(sg),0),(4,1)),[(tu(u0),tv(a)),(tu(u1),tv(a)),(tu(u1),tv(b)),(tu(u0),tv(b))],[[0,1,2],[0,2,3]])
                            else:panel(sg,f,a,b,u0,u1,mat(0,(a+b)/2) if multi and sty.get('leafband') else CM(sty.get('leaf','zy_sus')),True)
                            panel(sg,lambda z:f(z)-.035,a,b,u0,u1,'zy_wall',False)
                    for u0,u1,a,b in((h0-.02,h0,v0-.02,v1+.02),(h1,h1+.02,v0-.02,v1+.02),(h0,h1,v0-.02,v0),(h0,h1,v1,v1+.02)):panel(sg,lambda z:f(z)+.004,a,b,u0,u1,'zy_black',True,2.)
                panel(sg,lambda z:wid(z)-.055,FL,1.55,xm-.006,xm+.006,'zy_black',True,2.);panel(sg,lambda z:wid(z)-.055,1.55,DZ,xm-.006,xm+.006,'zy_black',True,2.)
        # 옆 행선지 화면, 호차 번호
        w=wid(2.9)+.01;s_=1. if sg<0 else -1.;sx=-((DC[2] if len(DC)>3 else DC[1])+DW/2+.40);at('side_'+name,(sx*s_-.0,sg*w,2.875),(.44*s_,0,0),(0,0,.11),'zy_atlit')
        at(f'no{no}',((-1.55 if len(DC)>3 else 1.05)*s_ ,sg*(w+.002),2.56),(.13*s_,0,0),(0,0,.13))
    # 지붕, 양 끝
    for (a,za),(b,zb) in zip(RP,RP[1:]):
        for sg in(-1,1):
            if sg<0:q('zy_roof',(-HL,-a,za),(HL+X1,0,0),(0,a-b,zb-za),1.6)
            else:q('zy_roof',(X1,a,za),(-HL-X1,0,0),(0,b-a,zb-za),1.6)
    def endcap(x,s,m='zy_susd'):
        P=[(w,z) for z,w in WP]+[(a,z) for a,z in RP[1:]];V=np.array([(x,-a,z) for a,z in P]+[(x,a,z) for a,z in P]);n=len(P);F=[f for i in range(n-1) for f in((i,i+1,n+i+1),(i,n+i+1,n+i))];C.addfix(m,V,np.tile((float(s),0,0),(2*n,1)),V[:,1:],F)
    endcap(-HL,-1,CM(sty['paint']) if sty.get('paint') else 'zy_susd')
    if not cab:endcap(HL,1,CM(sty['paint']) if sty.get('paint') else 'zy_susd')
    for s in(-1,)+(() if cab else(1,)):                                         # 연결 통로 주름막(반쪽)
        for i in range(3):a=HL+.01+i*.08;bx('zy_black',*sorted((s*a,s*(a+.06))),-.52,.52,.98,3.05)
        bx('zy_under',*sorted((s*HL,s*(HL+.25))),-.12,.12,.72,.92)
    # 지붕 위
    for y0,y1,z in((-.95,.95,3.55+.31*BD['ac']),(-.72,.72,3.55+.40*BD['ac'])):bx('zy_ac',-1.75+(.12 if y1<.9 else 0),1.75-(.12 if y1<.9 else 0),y0,y1,3.50,z,s=1.)
    for x in(-6.4*kx,6.0*kx):bx('zy_ac',x-.55,x+.55,-.4,.4,3.55,3.55+.23*BD['ac'],s=2.)
    if panto and BD['panto']:
        x=-6.6*kx;h=lambda z:3.86+(z-3.86)*BD['pf']                       # pf: 접은 정도(전차선 높이에 맞춘다)
        for y in(-.62,.62):C.tube('zy_under',[(x-.9,y,3.86),(x+.9,y,3.86)],.03,5)
        for a in(-.8,.8):C.tube('zy_under',[(x+a,-.62,3.86),(x+a,.62,3.86)],.03,5);[C.tube('zy_ac',[(x+a,y,3.55),(x+a,y,3.86)],.05,6) for y in(-.62,.62)]
        C.tube('zy_under',[(x-.6,0,h(3.9)),(x+.75,0,h(4.42))],.035,6);C.tube('zy_under',[(x+.75,0,h(4.42)),(x-.1,-.3,h(4.94))],.02,5);C.tube('zy_under',[(x+.75,0,h(4.42)),(x-.1,.3,h(4.94))],.02,5)
        for a in(-.22,.02):C.tube('zy_under',[(x+a,-.85,h(4.86)),(x+a,-.6,h(4.97)),(x+a,.6,h(4.97)),(x+a,.85,h(4.86))],.018,5)
    # 바닥 아래
    q('zy_under',(-HL,1.38,.95),(HL+X1,0,0),(0,-2.76,0),2.)
    for a,b_,w,z in((-4.9,-2.6,1.22,.40),(-2.2,.6,1.28,.34),(1.0,2.7,1.15,.45),(3.1,4.9,1.25,.38)):bx('zy_under',a*kx,b_*kx,-w,w,z,.95,True,1.2)
    for c in(-BD['bogie'],BD['bogie']):
        bx('zy_under',c-1.55,c+1.55,-1.12,-.96,.42,.62,True,1.);bx('zy_under',c-1.55,c+1.55,.96,1.12,.42,.62,True,1.);bx('zy_under',c-.35,c+.35,-1.1,1.1,.45,.85,True,1.)
        for w in(-1.05,1.05):
            for sg in(-1,1):
                y=sg*.60;a=np.linspace(0,2*np.pi,19);ring=np.c_[np.full(19,c+w)+WR*np.cos(a),np.zeros(19),WR+WR*np.sin(a)]
                C.addfix('zy_wheel',np.r_[ring+[0,y+.065,0],ring+[0,y-.065,0]],np.tile(np.c_[np.cos(a),0*a,np.sin(a)],(2,1)),np.zeros((38,2)),[f for i in range(18) for f in((i,i+1,i+20),(i,i+20,i+19))])
                for t in(-1,1):V=np.r_[[[c+w,y+t*.065,WR]],ring+[0,y+t*.065,0]];C.addfix('zy_wheel',V,np.tile((0,float(t),0),(20,1)),V[:,[0,2]],[(0,i+1,i+2) for i in range(18)])
            C.tube('zy_wheel',[(c+w,-.6,WR),(c+w,.6,WR)],.08,6)
    # 객실 안
    a0,a1=-HL+.1,(cx if cab else HL-.1);L=a1-a0;fw=inn(FL)
    q('zy_floor',(a0,-fw,FL),(L,0,0),(0,2*fw,0),.55,.9)
    for sg in(-1,1):
        w=inn(IT)
        if sg<0:q('zy_ceil',(a1,-w,IT),(-L,0,0),(0,w-1.02,CE-IT),.6)
        else:q('zy_ceil',(a0,w,IT),(L,0,0),(0,1.02-w,CE-IT),.6)
    for y0,y1 in((-1.02,-.68),(-.68,-.52),(-.52,-.06),(.06,.52),(.52,.68),(.68,1.02)):q('zy_ceil',(a1,y0,CE),(-L,0,0),(0,y1-y0,0),.6)
    q('zy_strapd',(a1,-.06,CE),(-L,0,0),(0,.12,0),2.)
    lamps=[]
    for y in(-.60,.60):
        x=a0+.35
        while x+2.1<a1:q('zy_led',(x+2.1,y-.07,CE-.008),(-2.1,0,0),(0,.14,0),1.1);lamps.append((x+1.05,y,CE-.05));x+=2.32
    for x,s in((a0,1),(a1,-1)):                                                  # 끝 벽과 통로 문
        eh=lambda z:inn(z) if z<=IT else float(np.interp(z,[IT,CE],[inn(IT),1.02]));DT=FL+1.92
        for z,z2 in zip((FL,1.55,1.95,2.5,DT),(1.55,1.95,2.5,DT,CE)):                # 문이 있는 가운데는 비운다(가려진 점이 검게 구워지지 않게)
            g,g2=eh(z),eh(z2)
            for u,v in(((.43,.9),(.9,None),(-.9,-.43),(None,-.9)) if z<DT else ((None,-.9),(-.9,-.43),(-.43,0.),(0.,.43),(.43,.9),(.9,None))):
                a=lambda t,G,lo:(-G if lo else G) if t is None else t
                V=np.array([(x,a(u,g,True),z),(x,a(v,g,False),z),(x,a(v,g2,False),z2),(x,a(u,g2,True),z2)]);C.addfix('zy_wall',V,np.tile((float(s),0,0),(4,1)),V[:,1:],[[0,1,2],[0,2,3]])
        o=(lambda y,z,w,h,k:((x+s*k,y+w/2 if s<0 else y-w/2,z),(0,-w if s<0 else w,0),(0,0,h)))
        q('zy_part',*o(0,FL,.86,.45,.012));q('zy_part',*o(0,FL+1.75,.86,.17,.012));[q('zy_part',*o(y,FL+.45,.14,1.3,.012)) for y in(-.36,.36)];q('zy_glass',*o(0,FL+.45,.58,1.3,.006));q('zy_pole',*o(.36,FL+.85,.025,.3,.03))
        at('ad%d'%(no%6),*o(.95 if s>0 else -.95,2.35,.52,.37,.012))
    ec,el=BD.get('endc',8.86),BD['endseat'];secs=[(c,BD['seat'],0) for c in WN]+[(-ec,el,1)]+([] if cab else[(ec,el,1)])
    for sg in(-1,1):
        y=lambda d:sg*(1.30-d)                                                   # d: 벽에서 떨어진 거리
        Y=lambda a,b:sorted((y(a),y(b)))
        for c,l,end in secs:
            x0,x1=c-l/2,c+l/2;m='zy_prio' if end and no%2 else seat
            bx('zy_part',x0,x1,*Y(0,.40),FL+.10,FL+.34);bx(m,x0,x1,*Y(0,.52),FL+.34,FL+.44,True)
            o=(x0,y(.13),FL+.44) if sg<0 else (x1,y(.13),FL+.44);dx=(1. if sg>0 else -1.)
            q(m,(x1,y(.13),FL+.44) if sg<0 else (x0,y(.13),FL+.44),((x0-x1) if sg<0 else (x1-x0),0,0),(0,sg*.07,.46),.6,.46);q(m,(x0,min(y(.06),y(0)),FL+.90),(x1-x0,0,0),(0,.06,0),2.,.46)
            for e in([x0,x1] if not end else [x1 if c<0 else x0]):
                bx('zy_part',e-.02,e+.02,*Y(0,.56),FL+.25,FL+1.32,True);C.tube('zy_pole',[(e,y(.56),FL+.25),(e,y(.56),FL+1.4),(e,y(.42),FL+1.75),(e,y(.42),CE-.03)],.016,6)
            if not end:
                for g in((-.69,.69) if l<3.5 else(-l/6,l/6)):C.tube('zy_pole',[(c+g,y(.50),FL+.44),(c+g,y(.62),FL+.9),(c+g,y(.62),FL+1.4),(c+g,y(.40),FL+1.78)],.015,6)
            bx('zy_pole',x0,x1,*Y(.02,.36),FL+1.78,FL+1.80,True,1.);C.tube('zy_pole',[(x0,y(.38),FL+1.83),(x1,y(.38),FL+1.83)],.014,5)
            C.tube('zy_pole',[(x0,y(.52),FL+1.97),(x1,y(.52),FL+1.97)],.014,5)
            n=(7 if l<3.5 else int(l/.46)) if not end else 3
            for i in range(n):
                xx=x0+(i+.5)*l/n;yy=y(.52);bx('zy_strapd',xx-.012,xx+.012,yy-.006,yy+.006,FL+1.76,FL+1.97,s=2.)
                a=np.linspace(0,2*np.pi,7);C.tube('zy_strap',np.c_[np.full(7,xx),yy+.055*np.sin(a),FL+1.70+.06*np.cos(a)],.009,4)
            for i in range(2 if not end else 1):
                ww=.52;xx=c+(i-.5)*1.5-ww/2 if not end else c-ww/2;w=inn(3.02)-.02
                at('ad%d'%((no+i+int(c)+(sg>0)*3)%6),(xx if sg>0 else xx+ww,sg*(w-.0),2.99),(ww if sg>0 else -ww,0,0),(0,-sg*.20,.30))
            if end:at('prio',(c-.2 if sg>0 else c+.2,sg*(inn(2.4)-.006),2.45),(.4 if sg>0 else -.4,0,0),(0,0,.2)) if False else None
        for c in DC:                                                             # 문 위 화면과 문 옆 딱지, 가운데 손잡이 봉
            w=inn(3.0);at('lcd_'+name,(c-.24 if sg>0 else c+.24,sg*(w-.03),3.0),(.48 if sg>0 else -.48,0,0),(0,-sg*.05,.18),'zy_atlit')
    # 운전실
    if cab:
        ys=np.linspace(-1,1,15);nose=lambda u,z:X1+.42*(1-abs(u)**2.6)-.16*max(0,z-1.9)/1.4*(1-abs(u)**4)
        half=lambda z:wid(z) if z<=TOP else float(np.interp(z,[p[1] for p in RP],[p[0] for p in RP]))
        Z=sorted({.62,.95,1.13,1.40,1.80,1.95,2.4,2.95,3.08,3.34,3.45,3.55,3.62}|({z for q in sty['face'] for z in q[:2]} if multi else set()))
        def pt(u,z):return np.array([nose(u,z)-(.10 if z<.95 else 0),-u*max(half(max(z,.95)),.02),z])
        def nrm(u,z):
            u=float(np.clip(u,-.97,.97));z=float(np.clip(z,.97,3.58));a=pt(u+.02,z)-pt(u-.02,z);b=pt(u,z+.02)-pt(u,z-.02);n=np.cross(b,a);n/=np.linalg.norm(n);return n if n[0]>0 else -n
        for z0,z1 in zip(Z,Z[1:]):
            for i,(u0,u1) in enumerate(zip(ys,ys[1:])):
                u=abs(u0+u1)/2;zm=(z0+z1)/2
                if multi:m=next((CM(k) for a,b_,k,w in sty['face'] if a<zm<b_ and u<w),CM(sty.get('paint','zy_sus')))
                elif dots:m='zy_black' if zm<.95 else 'zy_glass' if 1.95<zm<3.34 and u<.86 else band
                else:m='zy_black' if zm<.95 else 'zy_glass' if 1.80<zm<3.34 and u<.86 else band if 1.40<zm<1.80 else 'zy_roof' if zm>3.34 else 'zy_susd' if zm<1.13 else 'zy_sus'
                if dots and 1.40<zm<1.95 and u<.86:continue
                V=np.array([pt(-u0,z0),pt(-u1,z0),pt(-u1,z1),pt(-u0,z1)]);C.addfix(m,V,[nrm(-u0,z0),nrm(-u1,z0),nrm(-u1,z1),nrm(-u0,z1)],V[:,1:],[[0,1,2],[0,2,3]])
        if dots:                                                                 # 아래로 갈수록 짙어지는 점무늬
            A=AT['face_'+name]
            for z0,z1 in((1.40,1.80),(1.80,1.95)):
                for u0,u1 in zip(ys[1:-1],ys[2:-1]):
                    V=np.array([pt(-u0,z0),pt(-u1,z0),pt(-u1,z1),pt(-u0,z1)]);n=np.cross(V[1]-V[0],V[2]-V[0]);n/=np.linalg.norm(n);n=n if n[0]>0 else -n
                    uv=[(A[0]+(A[2]-A[0])*(u+.86)/1.72,A[3]+(A[1]-A[3])*(z-1.40)/.55) for u,z in((u0,z0),(u1,z0),(u1,z1),(u0,z1))];C.addfix('zy_at',V,np.tile(n,(4,1)),uv,[[0,1,2],[0,2,3]])
        f=lambda u,z,w,h,k,m,pre=.012:(lambda x:at(k,(x,u-w/2,z),(0,w,0),(0,0,h),m) if k else q(m,(x,u-w/2,z),(0,w,0),(0,0,h)))(nose(0,z)+pre)
        f(0,3.10,.86,.17,'front_'+name,'zy_atlit')
        for y in(-1,1):
            if multi:hz,hy=sty['lamp']
            elif dots:hz,hy=3.12,.62
            else:hz,hy=1.56,.98
            x=nose(hy/1.45,hz)+.03;bx(light,x-.05,x,y*hy-.10,y*hy+.10,hz,hz+.12,s=2.)
        bx('zy_under',X1+.1,X1+.72,-.13,.13,.70,.95,True)
        C.tube('zy_black',[(nose(.1,2.0)+.03,-.15,1.98),(nose(.3,2.5)+.03,.35,2.55)],.012,4)
    return C,lamps
