extends SceneTree
## 자동 보행 검사: 1) 0.4m 격자로 캡슐이 설 수 있는 곳을 채워 막힌 구석이 없는지, 2) 실제로 경로를 걸어 목표에 닿는지, 3) 기둥·벽을 뚫지 못하는지
const S := 0.4
const X0 := -13.0; const X1 := 63.0; const Z0 := -30.0; const Z1 := 117.0   # 광장, JR 개찰구, 남쪽 오다큐 개찰구까지(Godot 좌표)
const ROUTE := [Vector3(1.6,0,8.5),Vector3(12.0,0,-0.5),Vector3(20.0,0,0.0),Vector3(33.5,0,0.5),Vector3(39.5,0,8.0),Vector3(44.0,0,8.0),Vector3(44.0,0,14.0),Vector3(38.0,0,17.5),Vector3(35.8,0,26.0),Vector3(38.0,0,17.5),Vector3(45.5,0,20.3),Vector3(50.0,0,20.5),Vector3(53.0,0,8.0),Vector3(50.0,0,20.5),Vector3(45.5,0,20.3),Vector3(39.5,0,2.0),Vector3(38.5,0,-10.0),Vector3(33.0,0,-12.0),Vector3(33.0,0,-2.0),Vector3(26.0,0,2.5),Vector3(23.0,0,5.0),Vector3(23.0,0,13.0),Vector3(26.3,0,16.5),Vector3(25.7,0,21.8),Vector3(26.3,0,16.5),Vector3(22.3,0,14.5),Vector3(20.0,0,30.0),Vector3(18.0,0,50.0),Vector3(21.0,0,82.0),Vector3(20.0,0,95.0),Vector3(26.0,0,100.0),Vector3(35.0,0,100.0),Vector3(34.9,0,105.0),Vector3(30.0,0,110.0),Vector3(34.9,0,105.0),Vector3(35.0,0,100.0),Vector3(36.0,0,75.0),Vector3(30.0,0,51.0),Vector3(18.0,0,42.0),Vector3(10.4,0,30.0),Vector3(12.5,0,14.0),Vector3(12.0,0,-0.5),Vector3(6.8,0,-3.0),Vector3(6.5,0,-10.5),Vector3(6.8,0,-3.0),Vector3(1.0,0,3.2),Vector3(-6.0,0,2.0),Vector3(-6.0,0,-3.5),Vector3(-1.0,0,-3.5),Vector3(5.0,0,-2.0),Vector3(3.0,0,-9.0),Vector3(0.45,0,-8.6),Vector3(1.0,0,-13.2)]
var fail := 0
func check(ok:bool,msg:String)->void:
	print(("PASS " if ok else "FAIL ")+msg); if not ok: fail+=1
func _initialize()->void: run.call_deferred()
func run()->void:
	var w := PlazaWorld.new(); root.add_child(w); w.setup(Vector2i(64,64))
	var p := PlazaPlayer.new(); p.auto=true; root.add_child(p); p.position=ROUTE[0]+Vector3(0,0.05,0)
	for i in 5: await physics_frame
	var sp := p.get_world_3d().direct_space_state; var sh := CapsuleShape3D.new(); sh.radius=0.25; sh.height=1.5
	var q := PhysicsShapeQueryParameters3D.new(); q.shape=sh; q.exclude=[p.get_rid()]
	var open := {}; var nofloor := 0
	var ol := PackedVector2Array(); for v in w.info.outline: ol.append(Vector2(v[0],v[1]))
	for i in int((X1-X0)/S)+1:
		for j in int((Z1-Z0)/S)+1:
			var c := Vector3(X0+i*S,1.02,Z0+j*S); q.transform=Transform3D(Basis(),c)
			var inside := not Geometry2D.is_point_in_polygon(Vector2(c.x,c.z),ol)                                   # 속이 빈 기둥 안쪽은 제외
			for k in w.info.columns: inside = inside or Vector2(k[0]-c.x,k[1]-c.z).length()<k[2]
			for g in w.info.solids:                               # 실내지도의 벽 덩어리 속도 제외
				var pg := PackedVector2Array(); for v in g: pg.append(Vector2(v[0],v[1]))
				inside = inside or Geometry2D.is_point_in_polygon(Vector2(c.x,c.z),pg)
			if not inside and sp.intersect_shape(q,1).is_empty():
				var r := PhysicsRayQueryParameters3D.create(c+Vector3(0.013,0,0.017),c+Vector3(0.013,-1.6,0.017)); r.exclude=[p.get_rid()]
				if sp.intersect_ray(r).is_empty(): nofloor+=1; print('떨어진 바닥 ',c)
				open[Vector2i(i,j)]=true
	var st := Vector2i(roundi((1.0-X0)/S),roundi((3.2-Z0)/S)); var seen := {st:true}; var todo := [st]
	while todo.size()>0:
		var a:Vector2i=todo.pop_back()
		for d in [Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
			if open.has(a+d) and not seen.has(a+d): seen[a+d]=true; todo.append(a+d)
	var lost := []
	for k in open: if not seen.has(k): lost.append([snappedf(X0+k.x*S,0.1),snappedf(Z0+k.y*S,0.1)])
	var rest := {}; var tiny := 0; for k in open: if not seen.has(k): rest[k]=true
	while rest.size()>0:                                       # 떨어진 구석마다 크기와 자리
		var a0:Vector2i=rest.keys()[0]; var td := [a0]; rest.erase(a0); var n0 := 0; var lo:=a0; var hi:=a0
		while td.size()>0:
			var a:Vector2i=td.pop_back(); n0+=1; lo=Vector2i(mini(lo.x,a.x),mini(lo.y,a.y)); hi=Vector2i(maxi(hi.x,a.x),maxi(hi.y,a.y))
			for d in [Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				if rest.has(a+d): rest.erase(a+d); td.append(a+d)
		if n0<=2: tiny+=n0
		print("떨어진 구석 %d칸 x %.1f~%.1f z %.1f~%.1f"%[n0,X0+lo.x*S,X0+hi.x*S,Z0+lo.y*S,Z0+hi.y*S])
	check(nofloor==0,"바닥 없는 칸 %d / 설 수 있는 칸 %d"%[nofloor,open.size()])
	check(seen.size()+tiny==open.size(),"이어진 칸 %d / %d (격자보다 좁은 틈 %d칸 제외)"%[seen.size(),open.size(),tiny])
	var steps := 0; var len := 0.0
	for k in range(1,ROUTE.size()):
		var g:Vector3=ROUTE[k]; var n := 0; var last := p.position
		while Vector2(p.position.x-g.x,p.position.z-g.z).length()>0.2 and n<1500:
			p.auto_dir=Vector3(g.x-p.position.x,0,g.z-p.position.z).normalized(); await physics_frame; n+=1; len+=p.position.distance_to(last); last=p.position
		steps+=n; check(n<1500,"지점 %d 도착 (%.1f, %.2f, %.1f) %.1f초"%[k,p.position.x,p.position.y,p.position.z,n/60.0])
	check(p.position.y>1.2,"북쪽 계단을 올라감, 높이 %.2f m"%p.position.y); print("걸은 거리 %.1f m"%len)
	var thru := 0; var tried := 0
	for c in w.info.columns:                                   # 기둥마다 네 방향에서 밀어 보기
		var o := Vector3(c[0],0,c[1])
		var part := false; for k in 8: part = part or not Geometry2D.is_point_in_polygon(Vector2(o.x,o.z)+Vector2.from_angle(k*PI/4)*c[2],ol)   # 구역 끝에 걸친 기둥은 제외
		if part: continue
		if o.x<X0 or o.x>X1 or o.z<Z0 or o.z>Z1 or not Geometry2D.is_point_in_polygon(Vector2(o.x,o.z),ol): continue
		for k in 4:
			var d := Vector3(1,0,0).rotated(Vector3.UP,k*PI/2); p.position=o-d*(c[2]+0.8)+Vector3(0,0.05,0)
			q.transform=Transform3D(Basis(),p.position+Vector3(0,0.97,0))
			if not sp.intersect_shape(q,1).is_empty(): continue
			p.velocity=Vector3.ZERO; p.auto_dir=d; tried+=1; var mn:=9.0
			for i in 90: await physics_frame; mn=minf(mn,Vector2(p.position.x-o.x,p.position.z-o.z).length())
			if mn<c[2]+0.15: thru+=1; print('뚫린 기둥 ',c,' ',k,' ',mn)
	check(thru==0 and tried>0,"기둥 뚫림 %d / %d회"%[thru,tried])
	print("삼각형 ",w.tri_total," 실패 ",fail); quit(1 if fail else 0)
