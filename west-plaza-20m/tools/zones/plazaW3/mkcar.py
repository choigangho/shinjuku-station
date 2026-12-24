"""지붕이 높은 왜건형 택시(지어낸 차종). 앞이 -x, 가운데 바닥이 원점. props/npz/pz_taxi_k(검정), pz_taxi_b(짙은 회색)로 저장. 치수는 흔한 소형 왜건에 맞춘 추정"""
import numpy as np,os,sys,json
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE+'/../..'];from mesh import Builder;from kit import Fr
P=HERE+'/../../../props/'
def build(paint):
    B=Builder();ip=lambda x,T:np.interp(x,*np.array(T).T)
    TOP=[(-2.20,.60),(-2.17,.74),(-2.08,.86),(-1.9,.935),(-1.6,1.0),(-1.30,1.055),(-.62,1.62),(-.45,1.69),(-.1,1.735),(.6,1.75),(1.35,1.735),(1.80,1.69),(1.93,1.62),(2.13,1.08),(2.19,.95),(2.20,.60)]
    WID=[(-2.20,.60),(-2.17,.70),(-2.08,.775),(-1.9,.815),(-1.5,.838),(0,.847),(1.6,.84),(2.0,.815),(2.14,.77),(2.20,.70)]
    BOT=[(-2.20,.34),(-2.1,.22),(-1.8,.19),(1.8,.19),(2.1,.26),(2.20,.40)]
    BELT=lambda x:.965+.03*(x+1.3)/3.4
    X=np.array([-2.20,-2.185,-2.16,-2.12,-2.06,-1.98,-1.88,-1.75,-1.6,-1.45,-1.36,-1.30,-1.24,-1.12,-1.0,-.88,-.76,-.66,-.62,-.55,-.45,-.36,-.28,-.10,.1,.27,.35,.55,.8,.98,1.06,1.2,1.4,1.55,1.63,1.72,1.80,1.88,1.93,2.0,2.07,2.13,2.16,2.185,2.20]);K=15;half=[]
    for x in X:
        zt,w,zb,be=ip(x,TOP),ip(x,WID),ip(x,BOT),BELT(x);cab=zt>be+.03;s=[]
        ze=be if cab else zt-.035
        for t in np.linspace(0,1,7):z=zb+(ze-zb)*t;u=(z-.62)/.42;y=w*(1-.045*u*u)-(.03*max(0,1-t*6))-.012*np.exp(-((z-.80)/.03)**2);s.append((y,z))
        yb=s[-1][0]
        if cab:
            h=(zt-be);r=min(.09,h*.35);yr=yb-.02-h*.20;s+=[(yb-.018,be+.022),(yb-.018-(yb-.018-yr)*.5,be+(h-r)*.5),(yr,zt-r),(yr-.03,zt-r*.45),(yr-.085,zt-.012*min(1,h)),(yr*.62,zt+.012),(yr*.3,zt+.018),(0,zt+.02)]
        else:s+=[(yb-.006,ze+.012),(yb-.02,ze+.022),(yb-.045,ze+.030),(yb-.10,zt),(yb*.7,zt+.008),(yb*.45,zt+.012),(yb*.2,zt+.014),(0,zt+.015)]
        half.append(s)
    G=np.array([[(x,y,z) for y,z in s] for x,s in zip(X,half)]);ni,nk=G.shape[:2];PIL=[(-.36,-.28),(.27,.35),(.98,1.06),(1.63,1.72)]
    def matof(i,k):
        x=(X[i]+X[i+1])/2;
        if k in(7,8) and -.74<x<1.88 and not any(a<x<b for a,b in PIL) and (x>-.62 or k==7 and x>-.76):return 'prop_glassblack'
        if k>=10 and -1.30<x<-.62:return 'prop_glassblack'
        if k>=10 and 1.93<x<2.12:return 'prop_glassblack'
        if k==0:return 'prop_black'
        return paint
    WX=(-1.36,1.36);wz=.325;ra=.375
    for sg in(1,-1):
        V=G*np.array([1,sg,1]);du=np.gradient(V,axis=0);dv=np.gradient(V,axis=1);N=np.cross(du,dv);N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9);ctr=np.array([0,0,.7]);N*=np.where(((V-ctr)*N).sum(-1,keepdims=True)<0,-1,1)
        Fm={}
        for i in range(ni-1):
            for k in range(nk-1):
                c=(V[i,k]+V[i+1,k+1])/2
                if k<6 and any(np.hypot(c[0]-w,c[2]-wz)<ra-.02 for w in WX):continue
                a,b,cc,d=i*nk+k,(i+1)*nk+k,(i+1)*nk+k+1,i*nk+k+1;Fm.setdefault(matof(i,k),[]).extend([[a,b,cc],[a,cc,d]])
        VV,NN=V.reshape(-1,3),N.reshape(-1,3)
        for m,F in Fm.items():u,iv=np.unique(np.array(F),return_inverse=True);B.addfix(m,VV[u],NN[u],np.zeros((len(u),2)),iv.reshape(-1,3))
        ys=lambda x,z:ip(x,WID)*(1-.045*((z-.62)/.42)**2)
        for w in WX:                                                                            # 바퀴, 흙받이 테, 바퀴집
            t=np.linspace(np.radians(-18),np.radians(198),25);inn=[];
            for r0,r1,y0,y1,m,n in((ra-.05,ra+.022,.006,.008,'prop_black',None),(ra-.05,ra-.05,.006,-.20,'prop_black',1)):
                V2=[(w+r*np.cos(a),sg*(ys(np.clip(w+r*np.cos(a),-2.1,2.1),min(1,max(.25,wz+r*np.sin(a))))+y),wz+r*np.sin(a)) for r,y in((r0,y0),(r1,y1)) for a in t];q=len(t);N2=np.tile([0,sg,0.],(2*q,1)) if n is None else np.array([(-np.cos(a),0,-np.sin(a)) for a in t]*2);B.addfix(m,V2,N2,np.zeros((2*q,2)),[f for j in range(q-1) for f in([j,j+1,j+q+1],[j,j+q+1,j+q])])
            V2=[(w+(ra-.03)*np.cos(a),sg*.62,wz+(ra-.03)*np.sin(a)) for a in np.linspace(0,2*np.pi,25)[:-1]]+[(w,sg*.62,wz)];B.addfix('prop_black',V2,np.tile([0,sg,0.],(25,1)),np.zeros((25,2)),[[j,(j+1)%24,24] for j in range(24)])
            def ring(prof,m,seg=28):
                for (r0,y0),(r1,y1) in zip(prof,prof[1:]):
                    a=np.linspace(0,2*np.pi,seg+1);nr,ny=(y1-y0),-(r1-r0);l=np.hypot(nr,ny) or 1;nr/=l;ny/=l
                    if ny<0 or(ny==0 and nr<0):nr,ny=-nr,-ny
                    V3=[(w+r*np.cos(b),sg*y,wz+r*np.sin(b)) for r,y in((r0,y0),(r1,y1)) for b in a];N3=[(nr*np.cos(b),sg*ny,nr*np.sin(b)) for b in a]*2;B.addfix(m,V3,N3,np.zeros((2*seg+2,2)),[f for j in range(seg) for f in([j,j+1,j+seg+2],[j,j+seg+2,j+seg+1])])
            ring([(.315,.64),(.325,.68),(.325,.80),(.31,.822),(.225,.826)],'prop_rubber');ring([(.225,.822),(.205,.806),(.19,.80),(.07,.815),(.05,.828),(0,.830)],'prop_steel')
            for a in np.arange(5)*2*np.pi/5+.3:                                                    # 휠의 구멍
                V4=[(w+r*np.cos(a+b),sg*(.808+.002),wz+r*np.sin(a+b)) for r,b in((.09,-.16),(.175,-.26),(.175,.26),(.09,.16))];B.addfix('prop_black',V4,np.tile([0,sg,0.],(4,1)),np.zeros((4,2)),[[0,1,2],[0,2,3]])
        def line(xf,z0,z1,m='prop_black',w=.007,n=9,o=.0022):                                      # 문 틈: 겉면을 따라가는 가는 선
            zz=np.linspace(z0,z1,n);V5=[(xf(z)+s,sg*(np.interp(z,*np.array([(q[2],q[1]) for q in G[np.abs(X-xf(z)).argmin()][:10]]).T)+o),z) for s in(-w/2,w/2) for z in zz];B.addfix(m,V5,np.tile([0,sg,.0],(2*n,1)),np.zeros((2*n,2)),[f for j in range(n-1) for f in([j,j+1,j+n+1],[j,j+n+1,j+n])])
        for x,a,b in((-.98,.26,.96),(.31,.24,1.60),(1.40,.72,.98)):line(lambda z,x=x:x,a,b)
        F=Fr(B,(0,0),(0,-sg))
        for x in(.05,.62):                                                                        # 손잡이
            y=ys(x,.86);c=B;ax=np.array([1,0.]);B.box('prop_steel',(x,sg*(y+.012),.852),(.075,0),(0,.010),.022,bottom=True)
        for x0,x1,z in((-1.0,1.05,.27),):B.box('prop_black',((x0+x1)/2,sg*.825,z-.05),((x1-x0)/2,0),(0,.012),.06,bottom=True)
        B.box(paint,(-.90,sg*.945,.985),(.055,.0),(0,.085),.135,bottom=True);B.box('prop_black',(-.86,sg*.86,.97),(.03,0),(0,.05),.05,bottom=True);B.quad('prop_glassblack',(-.8445,sg*.945-.075,1.0),(0,.15,0),(0,0,.105))
        for zz_,m,x,w_ in((.70,'prop_headlamp',-2.135,.16),(.52,'prop_white',-2.175,.05)):                 # 앞등
            V6=[];y0,y1=.52,.76
            for t in np.linspace(0,1,6):
                y=y0+(y1-y0)*t;xx=np.interp(y,[.60,.70,.775,.82],[-2.205,-2.175,-2.085,-1.93]);V6+=[(xx-.006,sg*y,zz_-w_/2*(.9 if m!='prop_headlamp' else .6+.4*t)),(xx-.006+.03,sg*y,zz_+w_/2)]
            B.addfix(m,V6,np.tile([-.95,sg*.3,.1],(12,1)),np.zeros((12,2)),[f for j in range(5) for f in([2*j,2*j+1,2*j+3],[2*j,2*j+3,2*j+2])])
        V7=[];                                                                                  # 뒷등(세로)
        for t in np.linspace(0,1,6):z=.86+.50*t;xx=np.interp(z,[.95,1.08,1.62],[2.19,2.13,1.93]);V7+=[(xx+.008,sg*.69,z),(xx-.03,sg*.775,z)]
        B.addfix('prop_ledr',V7,np.tile([.93,sg*.35,.1],(12,1)),np.zeros((12,2)),[f for j in range(5) for f in([2*j,2*j+1,2*j+3],[2*j,2*j+3,2*j+2])])
    B.box('prop_black',(-2.203,0,.36),(.008,0),(0,.46),.16);[B.box('prop_steel',(-2.213,0,.385+k*.045),(.006,0),(0,.44),.010,bottom=True) for k in range(3)];B.box('prop_steel',(-2.196,0,.655),(.012,0),(0,.42),.018,bottom=True)
    for sx,xx,zc in((-1,-2.224,.47),(1,2.206,.78)):                                              # 번호판(지어낸 번호, 공용 소품 그림)
        V8=[(xx,-sx*.165,zc-.0825),(xx,sx*.165,zc-.0825),(xx,-sx*.165,zc+.0825),(xx,sx*.165,zc+.0825)];B.addfix('prop_print',V8,np.tile([sx,0,0.],(4,1)),[(.8088,.6829),(.8889,.6829),(.8088,.6428),(.8889,.6428)],[[0,1,3],[0,3,2]])
    for z,m in((.20,'prop_black'),):B.box(m,(-2.10,0,z),(.08,0),(0,.62),.10,bottom=True);B.box(m,(2.125,0,z+.02),(.08,0),(0,.70),.22,bottom=True);B.box(m,(1.95,0,z),(.12,0),(0,.66),.10,bottom=True)
    B.box('prop_black',(0,0,.17),(1.95,0),(0,.60),.05,bottom=True)
    B.box('prop_lit',(-.30,0,1.735),(.045,0),(0,.16),.10);B.box('prop_black',(-.30,0,1.725),(.06,0),(0,.18),.018)      # 지붕등
    B.box('prop_yellow',(-.95,.0,1.16),(.0,.0),(.0,.0),.0) if 0 else None
    M=B.done();c=np.array([[sx*2.2,sy*.86,z] for z in(0,1.7) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]);o={'col':c[None]}
    for m,g in M.items():o.update({f'{m}/v':g['v'],f'{m}/n':g['n'],f'{m}/uv':g['uv'],f'{m}/f':g['f']})
    return o,sum(len(g['f']) for g in M.values())
if __name__=='__main__':
    I=json.load(open(P+'props.json'))
    for n,p in(('pz_taxi_k','prop_paint_black'),('pz_taxi_b','prop_charcoal')):
        o,t=build(p);np.savez_compressed(f'{P}npz/{n}.npz',**o);I[n]=dict(I['taxi_black'],tris=t) if isinstance(I['taxi_black'],dict) else I['taxi_black'];print(n,t)
    json.dump(I,open(P+'props.json','w'),ensure_ascii=False,indent=0)
