"""Godot이 읽는 plaza.bin/plaza.json 저장. 좌표: Godot x=동, y=위, z=남. 원점=(−120, 200)"""
import numpy as np,pickle,json,os
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/data/')
D=pickle.load(open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','rb'));K=pickle.load(open(os.environ.get('WORK','/tmp/w')+'/bake.pkl','rb'));M=D['mesh']
g=lambda v:np.stack([v[...,0]+120,v[...,2],-(v[...,1]-200)],-1).astype('<f4')
gn=lambda v:np.stack([v[...,0],v[...,2],-v[...,1]],-1).astype('<f4')
ZJ=D.get('zone');PARTS=(ZJ['name'],) if ZJ else ('plaza','keio_b2','jr_north')            # 파일 이름: 기본 구역, 게이오 승강장, JR 북쪽 통로
man={'parts':list(PARTS[1:]),'zone':ZJ,'route':[[a+120,z,-(b-200)] for a,b,z in (ZJ or {}).get('route',[])],'lamps':[[a+120,z,-(b-200)] for a,b,z,_ in D['lamps']],'tris':D['tri']}
pg=lambda q:[[float(x)+120,-(float(y)-200)] for x,y in q]
def zone(d):return dict(columns=[[c[0]+120,-(c[1]-200),c[2],c[3] if len(c)>3 else 0.] for c in d['cols']],raised=[dict(z=z,slope=s,poly=pg(q)) for z,s,q in d['raised']],solids=[pg(q) for q in d['solids']],outline=pg(d['outline']))
hf=lambda a:np.concatenate([a,np.ones(a.shape[:2]+(1,),a.dtype)],-1).astype('<f2')
for p,nm in enumerate(PARTS):
    buf=bytearray()
    def put(a):
        o=len(buf);buf.extend(a.tobytes());return [o,a.nbytes]
    if p:man={}
    man.update(zone(D if p==0 else D['zones'][p-1]));man['extra']=[zone(e) for e in (D.get('extra',[]) if p==0 else D['zones'][p-1].get('extra',[]))];man['surfaces']=[];o=0;H=K['lm'][p].shape[0]
    for m,n in zip(K['names'],K['lens']):
        base,_,q=m.partition('|');o+=n
        if int(q or 0)!=p or base in ('skyb',)+(('zp_sky','zp_bldg','zq_sky','zq_bldg') if os.environ.get('JOIN') else ()):continue                    # skyb: 빛 계산에만 쓰는 하늘 판(지상 광장이 생겨 화면에서는 뺌)
        s=M[m];uv2=s['lm'].copy().astype('f4');k=uv2[:,0]>=0;uv2[k,1]=(uv2[k,1]-p)*4096/H
        col=np.sqrt(np.clip(K['vc'][o-n:o]/16,0,1));c=np.zeros((n,4),'u1');c[:,:3]=np.round(col*255);c[:,3]=255
        man['surfaces'].append(dict(name=base,n=n,v=put(g(s['v'])),nm=put(gn(s['n'])),uv=put(s['uv'].astype('<f4')),uv2=put(uv2),c=put(c),i=put(s['f'][:,::-1].astype('<i4'))))
    man['collision']=put(g((D if p==0 else D['zones'][p-1])['col']).reshape(-1,3));man['lightmap']=dict(w=4096,h=H,d=put(hf(K['lm'][p])))
    man['env']=dict(w=1024,h=512,d=put(hf(K['env'][p])))
    open(O+nm+'.bin','wb').write(buf);json.dump(man,open(O+nm+'.json','w'));print(nm,round(len(buf)/1e6,1),'MB',end='  ')
print()
