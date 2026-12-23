# 신주쿠도리 구역의 간판·광고·진열 그림 z_shindori_atlas.png의 칸. (이름, 가로, 세로)
W,H=4096,2816
L=[]
L+=[('s%d'%i,500,72) for i in range(24)]
L+=[('v%d'%i,130,620) for i in range(16)]
L+=[('b%d'%i,420,420) for i in range(8)]
L+=[('p%d'%i,236,330) for i in range(12)]
L+=[('g%d'%i,500,250) for i in range(8)]
L+=[('w%d'%i,320,240) for i in range(6)]
L+=[('x'+k,300,70) for k in('A2','A4','B5','B6','B7')]+[('metro',300,300),('street0',420,110),('street1',420,110),('noent',160,160),('park',160,160),('cargo',120,360),('bus',150,150),('flag0',110,260),('flag1',110,260),('flag2',110,260),('clock',256,256),('koban',300,80),('map',330,250),('book',620,110),('book2',620,110),('drug',300,300),('mv',330,1000)]
AO={};x=y=rh=0
for k,w,h in sorted(L,key=lambda q:(-q[2],q[0])):
    if x+w+6>W:x=0;y+=rh+6;rh=0
    assert y+h<=H,(k,y,h);AO[k]=((x+2)/W,(y+2)/H,(x+w-2)/W,(y+h-2)/H);x+=w+6;rh=max(rh,h)
if __name__=='__main__':print(len(L),y+rh)
