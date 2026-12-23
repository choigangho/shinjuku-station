"""서쪽 지상 광장 구역(z_westground)의 하늘을 옮기고 키운다. 다시 굽지 않는다.
쓰는 법: python3 tools/patch_sky.py <game/data 폴더> [가운데 x 가운데 y 반지름]   (지도 좌표, 기본 -115 -58 760. 도청 쪽 길과 가부키초 북쪽 먼 건물까지 덮는 값). 여러 번 돌려도 결과가 같다"""
import sys,json,numpy as np
D=sys.argv[1].rstrip('/');cx,cy,R=[float(v) for v in sys.argv[2:5]] if len(sys.argv)>4 else (-115.,-58.,760.)
s=next(s for s in json.load(open(D+'/z_westground.json'))['surfaces'] if s['name']=='zg_sky')
b=bytearray(open(D+'/z_westground.bin','rb').read());o,n=s['v'];v=np.frombuffer(bytes(b[o:o+n]),'<f4').reshape(-1,3).copy()
c=(v.min(0)+v.max(0))/2;r=(v[:,0].max()-v[:,0].min())/2;k=R/r
v[:,0]=(v[:,0]-c[0])*k+cx+120;v[:,2]=(v[:,2]-c[2])*k-(cy-200);v[:,1]*=k
# 신주쿠산초메역(지하, 가운데에서 동쪽으로 약 680m)이 돔의 아랫단을 지나므로 그쪽 아랫단만 높이 -2m로 접어 올린다. 안 그러면 승강장 끝에 하늘이 비친다
az=np.degrees(np.arctan2(200-v[:,2]-cy,v[:,0]-120-cx));v[(v[:,1]<0)&(az>6)&(az<29),1]=-2.
b[o:o+n]=v.astype('<f4').tobytes();open(D+'/z_westground.bin','wb').write(b);print('하늘 반지름 %.0f -> %.0f, 가운데 지도 (%.0f, %.0f)'%(r,R,cx,cy))
