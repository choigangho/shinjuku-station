"""개찰구 안쪽 기둥 옆(x -65.95~-65.3, y 202.4)에 덧댄 판은 기둥 뒷면에 가려 까맣게 구워진다. 바로 앞 기둥 앞면(같은 재질)의 밝기를 빌려 쓴다.
export_w5.py, seam_fade.py, lift.py, place.py를 다 돌린 뒤 한 번. 쓰는 법: python3 fix_slit.py <data 폴더>"""
import sys,json,numpy as np
D=sys.argv[1]+'/plaza_W5';j=json.load(open(D+'.json'));b=np.memmap(D+'.bin','u1','r+');s=[s for s in j['surfaces'] if s['name']=='white'][0]
g=lambda k,t,w:b[s[k][0]:sum(s[k])].view(t).reshape(-1,w)
v=np.array(g('v','<f4',3));n=np.array(g('nm','<f4',3));u=g('uv2','<f4',2);c=g('c','u1',4);x,y,z=v[:,0]-120,200-v[:,2],v[:,1]
ln=lambda x:202.40+(x+65.95)*.09/.65
a=np.flatnonzero((x>-65.96)&(x<-65.29)&(np.abs(y-ln(x))<.004)&(n[:,2]>.9));w=np.flatnonzero((x>-66.02)&(x<-65.6)&(y>201.87)&(y<201.97)&(n[:,2]>.9)&(u[:,0]>=0))
print('덧댄 판 점',len(a),'기둥 앞면 점',len(w));assert len(a) and len(w)
um=(u[w,0].min()+u[w,0].max())/2;q=np.polyfit(z[w],u[w,1],1)                                    # 기둥 앞면의 같은 높이
for i in a:u[i]=(um,np.polyval(q,z[i]))
b.flush()
