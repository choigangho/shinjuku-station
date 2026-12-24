"""sheet.py 이름 제목 cols [무리…|이름…] : 소품을 줄지어 놓고 찍는다"""
import sys,json,os,subprocess,glob
from PIL import Image,ImageDraw,ImageFont
J=json.load(open('/tmp/pv/props_add.json'));out=sys.argv[1];sel=sys.argv[2:]
N=[k for k,v in J.items() if any(v['kin']==s or k.startswith(s) for s in sel)]
N.sort(key=lambda k:('floor','table','wall','ceil').index(J[k]['kind']))
W=1560;H_=560;cams=[];P=[];x=0;rows=[];row=[];x=0.
# 한 줄(폭 6m)씩 서로 다른 방 자리에
def flush():
    global row,x
    if row:rows.append((row,x));row=[];x=0.
for k in N:
    v=J[k];w=v['max'][0]-v['min'][0]+.22
    if row and(x+w>(5.2 if v['kind']!='table' else 2.2) or J[row[-1][0]]['kind']!=v['kind']):flush()
    row.append((k,x-v['min'][0]+.11));x+=w
flush();X0=0;files=[]
sc=dict(room=[-1,0,-4,0],Z=3.4,props=[],cams=[])
for r,w in rows:
    for k,a in r:
        v=J[k];z=0
        if v['kind']=='floor':y=-.12-max(v['max'][1],0)
        elif v['kind']=='wall':y=0;z=1.35-(v['max'][2]+v['min'][2])/2
        elif v['kind']=='table':y=-.4;z=0
        else:y=-.5;z=2.3
        sc['props'].append([k,X0+a,y,(48 if v['kin']=='돌출간판' else 0),z])
    hmax=max(J[k]['max'][2] if J[k]['kind']!='wall' else 1.9 for k,_ in r);tbl=all(J[k]['kind']=='table' for k,_ in r)
    c=X0+w/2;import math
    d=max(w/2/math.tan(math.radians(22))/ (W/H_)*1.02,0.2)*1.0;hh=max(hmax,.4);d=max(d,hh/2/math.tan(math.radians(22))*1.12)
    if r and J[r[0][0]]['kind'] in('wall','ceil'):
        T=[(J[k]['min'][2]+(1.35-(J[k]['max'][2]+J[k]['min'][2])/2 if J[k]['kind']=='wall' else 2.3),J[k]['max'][2]+(1.35-(J[k]['max'][2]+J[k]['min'][2])/2 if J[k]['kind']=='wall' else 2.3)) for k,_ in r];lo,hh=min(t[0] for t in T),max(t[1] for t in T);zc=(lo+hh)/2;d=max(w/2/math.tan(math.radians(22))/(W/H_)*1.02,(hh-lo)/2/math.tan(math.radians(22))*1.12)
    else:zc=hh*.5
    sc['cams'].append([c+.0,-d-.5,zc+d*.22,c,-.2,zc,44,W,H_]);X0+=w+.6
sc['room'][1]=X0+1;sc['room'][2]=-6
os.makedirs('/tmp/pv/out',exist_ok=True)
for f in glob.glob('/tmp/pv/out/*.png'):os.remove(f)
json.dump(sc,open('/tmp/pv/sc.json','w'));subprocess.run(['python3','/tmp/pv/tools/preview.py','/tmp/pv/sc.json'],check=True)
q=subprocess.run('GALLIUM_OVERRIDE_CPU_CAPS=sse4.1 xvfb-run -a /tmp/gd/Godot_v4.8-stable_linux.x86_64  --audio-driver Dummy --path /tmp/pv/preview --rendering-method gl_compatibility -s res://shot.gd -- /tmp/pv/out 2>&1 | grep -iE "script|shader|error" | head',shell=True,capture_output=True,text=True);print(q.stdout)
im=[Image.open(f'/tmp/pv/out/{i}.png').convert('RGB') for i in range(len(rows))];o=Image.new('RGB',(W,H_*len(im)))
for i,a in enumerate(im):o.paste(a,(0,i*H_))
o.save(f'/tmp/ref/{out}.jpg',quality=90);print(o.size,[[k for k,_ in r] for r,_ in rows])
