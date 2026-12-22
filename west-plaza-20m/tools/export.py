"""Godot이 읽는 plaza.bin/plaza.json 저장. 좌표: Godot x=동, y=위, z=남. 원점=(−120, 200)"""
import numpy as np,pickle,json,os
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/data/')
D=pickle.load(open(os.environ.get('WORK','/tmp/w')+'/scene.pkl','rb'));K=pickle.load(open(os.environ.get('WORK','/tmp/w')+'/bake.pkl','rb'));M=D['mesh']
g=lambda v:np.stack([v[...,0]+120,v[...,2],-(v[...,1]-200)],-1).astype('<f4')
gn=lambda v:np.stack([v[...,0],v[...,2],-v[...,1]],-1).astype('<f4')
buf=bytearray();man={'surfaces':[],'lamps':[[a+120,z,-(b-200)] for a,b,z,_ in D['lamps']],'columns':[[c[0]+120,-(c[1]-200),c[2],c[3] if len(c)>3 else 0.] for c in D['cols']],'raised':[dict(z=z,slope=s,poly=[[float(x)+120,-(float(y)-200)] for x,y in q]) for z,s,q in D['raised']],'solids':[[[float(x)+120,-(float(y)-200)] for x,y in q] for q in D['solids']],'outline':[[float(x)+120,-(float(y)-200)] for x,y in D['outline']],'tris':D['tri']}
def put(a):
    o=len(buf);buf.extend(a.tobytes());return [o,a.nbytes]
o=0;H=K['lm'].shape[0]
for m,n in zip(K['names'],K['lens']):
    s=M[m];uv2=s['lm'].copy().astype('f4');k=uv2[:,0]>=0;uv2[k,1]*=4096/H
    col=np.sqrt(np.clip(K['vc'][o:o+n]/16,0,1));c=np.zeros((n,4),'u1');c[:,:3]=np.round(col*255);c[:,3]=255;o+=n
    man['surfaces'].append(dict(name=m,n=n,v=put(g(s['v'])),nm=put(gn(s['n'])),uv=put(s['uv'].astype('<f4')),uv2=put(uv2),c=put(c),i=put(s['f'][:,::-1].astype('<i4'))))
man['collision']=put(g(D['col']).reshape(-1,3))
hf=lambda a:np.concatenate([a,np.ones(a.shape[:2]+(1,),a.dtype)],-1).astype('<f2')
man['lightmap']=dict(w=4096,h=H,d=put(hf(K['lm'])));man['env']=dict(w=1024,h=512,d=put(hf(K['env'])))
open(O+'plaza.bin','wb').write(buf);json.dump(man,open(O+'plaza.json','w'));print(len(buf)/1e6,'MB')
