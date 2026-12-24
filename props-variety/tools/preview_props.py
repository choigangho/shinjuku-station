"""preview_props.py 이름 [이름@각도,...] : 저마다 앞옆·뒤옆 두 각도로 찍는다"""
import sys,json,os,subprocess,glob,math,numpy as np
from PIL import Image
out=sys.argv[1];N=sys.argv[2:];P=[];C=[];x=0;W,H_=1000,560
for k in N:
    z=np.load(f'/tmp/pv/npz/{k}.npz');V=np.concatenate([z[a] for a in z if a.endswith('/v')]);lo,hi=V.min(0),V.max(0);R=max(np.hypot(*(hi-lo)[:2]),(hi-lo)[2]*1.75);c=(lo+hi)/2
    for a in(38,215):
        x+=R*.75+.6;P.append([k,x,-3.2,a,0]);d=R*.5/math.tan(math.radians(20))/1.78*1.12*1.0+R*.18;C.append([x,-3.2-d-.3,c[2]+d*.24,x,-3.2,c[2],40,W,H_]);x+=R*.75+.6
Z=max(4.2,max(np.concatenate([np.load(f'/tmp/pv/npz/{k}.npz')[a] for a in np.load(f'/tmp/pv/npz/{k}.npz') if a.endswith('/v')])[:,2].max() for k in N)+1.5)
json.dump(dict(room=[-1,x+1,-16,0],Z=Z,props=P,cams=C),open('/tmp/pv/sc.json','w'),default=float)
for f in glob.glob('/tmp/pv/out/*.png'):os.remove(f)
subprocess.run(['python3','/tmp/pv/tools/preview.py','/tmp/pv/sc.json'],check=True,stdout=subprocess.DEVNULL)
print(subprocess.run('GALLIUM_OVERRIDE_CPU_CAPS=sse4.1 xvfb-run -a /tmp/gd/Godot_v4.8-stable_linux.x86_64  --audio-driver Dummy --path /tmp/pv/preview --rendering-method gl_compatibility -s res://shot.gd -- /tmp/pv/out 2>&1 | grep -iE "script|error" | head -5',shell=True,capture_output=True,text=True).stdout)
o=Image.new('RGB',(W*2,H_*len(N)))
for i in range(len(C)):o.paste(Image.open(f'/tmp/pv/out/{i}.png').convert('RGB'),(i%2*W,i//2*H_))
o.save(f'/tmp/ref/{out}.jpg',quality=90);print(o.size)
