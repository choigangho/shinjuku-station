"""가부키초 구역(z_kabukist)이 앞면 없이 남겨 둔 벽(zkb_side)의 자리를 읽어 side.json에 적는다. 쓰는 법: python3 prep_side.py <z_kabukist가 있는 data 폴더>"""
import json,sys,os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));d=sys.argv[1];J=json.load(open(d+'/z_kabukist.json'));b=open(d+'/z_kabukist.bin','rb').read();S={}
for s in J['surfaces']:
    if s['name']!='zkb_side':continue
    v=np.frombuffer(b,'<f4',s['v'][1]//4,s['v'][0]).reshape(-1,3);n=np.frombuffer(b,'<f4',s['nm'][1]//4,s['nm'][0]).reshape(-1,3);i=np.frombuffer(b,'<i4',s['i'][1]//4,s['i'][0]).reshape(-1,3);W=np.c_[v[:,0]-120,200-v[:,2],v[:,1]]
    for t in i:
        q=W[t].astype(float);nn=np.array([n[t[0]][0],-n[t[0]][2]]);d_=np.array([-nn[1],nn[0]]);u=q[:,:2]@d_;a,c=q[u.argmin(),:2],q[u.argmax(),:2]
        if max(a[0],c[0])<20 and np.hypot(*(c-a))>.5:S[tuple(np.r_[a,c].round(2))]=[*a.round(3),*c.round(3),float(q[:,2].max().round(3))]
json.dump(sorted(S.values()),open(D+'/side.json','w'));print(len(S))
