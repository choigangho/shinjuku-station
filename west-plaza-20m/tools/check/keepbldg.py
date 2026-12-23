"""z_jrp15를 JOIN=1로 다시 지으면 빠지는 먼 건물(zp_bldg)을 19차 저장본에서 옮긴다"""
import json,sys
old,new=sys.argv[1:3];J=json.load(open(old+'/z_jrp15.json'));N=json.load(open(new+'/z_jrp15.json'));b=open(old+'/z_jrp15.bin','rb').read()
if any(s['name']=='zp_bldg' for s in N['surfaces']):sys.exit('이미 있음')
with open(new+'/z_jrp15.bin','ab') as f:
    for s in J['surfaces']:
        if s['name']!='zp_bldg':continue
        t=dict(s)
        for k,v in s.items():
            if isinstance(v,list):t[k]=[f.tell(),v[1]];f.write(b[v[0]:v[0]+v[1]])
        N['surfaces'].append(t)
json.dump(N,open(new+'/z_jrp15.json','w'))
