extends SceneTree
## 걸으며 스트리밍 검사: 본체 길(walk.gd의 ROUTE)을 빠른 걸음(3.2m/s, 실제 시간)으로 지나가며, 그 자리에서 보일 수 있는 칸의 구역이 아직 안 올라온 때와, 한 화면에서 구역을 붙이느라 쓴 시간을 잰다.
## 환경 변수: SPEED=3.2, SECONDS=60, FROM=0(몇 번째 지점부터), JOIN=이음매 이름(joins.json의 길을 걷는다). 2% 넘게 빈 채로 보이면 실패
func _initialize()->void: run.call_deferred()
func run()->void:
	if not OS.has_environment("SOFT"): OS.set_environment("SOFT","0")      # 실제 그래픽카드처럼 압축된 텍스처를 그대로 올린다(풀어서 올리면 메모리와 읽는 시간이 몇 배)
	root.size=Vector2i(96,96); root.content_scale_mode=Window.CONTENT_SCALE_MODE_DISABLED
	var w := PlazaWorld.new(); root.add_child(w); w.setup(root.size); var c := Camera3D.new(); c.fov=90; c.near=0.05; c.far=1600; c.cull_mask=0x7FFF; root.add_child(c); c.current=true
	var P := []; var j := OS.get_environment("JOIN")
	if j!="": P=JSON.parse_string(FileAccess.get_file_as_string("res://tests/joins.json"))[j].map(func(v): return w.lifted(Vector3(v[0]+120,v[2]+1.6,200-v[1])))
	else: P=Array(load("res://tests/walk.gd").get_script_constant_map().ROUTE).slice(int(OS.get_environment("FROM"))).map(func(v): return w.lifted(v+Vector3(0,1.6,0)))
	var sp := float(OS.get_environment("SPEED")) if OS.has_environment("SPEED") else 3.2; var end := float(OS.get_environment("SECONDS")) if OS.has_environment("SECONDS") else 60.0
	c.position=P[0]; w.update_mirrors(c); await process_frame
	RenderingServer.render_loop_enabled=OS.get_environment("DRAW")=="1"      # 그리지 않고 스트리밍만 돌린다(그래픽카드 없는 곳에서는 그리는 시간이 너무 길다)
	var i := 1; var t := Time.get_ticks_usec(); var t0 := t; var frames := 0; var miss := 0; var ms := []; var names := {}; var loads := 0; var peak := 0.0; var was := {}; var far := 0.0
	while i<P.size() and (t-t0)/1e6<end:
		var n := Time.get_ticks_usec(); var step := sp*(n-t)/1e6; t=n; far+=step
		while i<P.size() and step>0.0:
			var d:Vector3=P[i]-c.position
			if d.length()<=step: step-=d.length(); c.position=P[i]; i+=1
			else: c.position+=d.normalized()*step; step=0.0
		if i<P.size():
			var d:Vector3=P[i]-c.position
			if Vector2(d.x,d.z).length()>0.1: c.look_at(c.position+Vector3(d.x,0,d.z))
		var a := Time.get_ticks_usec(); w.stream(c); RenderingServer.force_sync(); ms.append((Time.get_ticks_usec()-a)/1000.0); w.update_mirrors(c); frames+=1; var bad := false
		for k in w.shown: if w.units[k[0]].state!=PlazaWorld.ON: bad=true; names[k[0]]=names.get(k[0],0)+1
		miss+=int(bad)
		for u in w.order:
			if u.state==PlazaWorld.OFF: was.erase(u.name)
			elif u.state==PlazaWorld.ON and not was.has(u.name): was[u.name]=1; loads+=1
		peak=maxf(peak,RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_VIDEO_MEM_USED)/1048576.0); OS.delay_msec(8); await process_frame
	ms.sort(); print("걸은 길 %.0fm, 화면 %d장(1초 %.0f장), 빈 채로 보인 화면 %d %s, 올린 구역 %d번, 붙이는 시간 보통 %.2fms 99%% %.1fms 최대 %.1fms, 그래픽 메모리 최대 %dMB"%[far,frames,frames/((t-t0)/1e6),miss,names if miss else "",loads,ms[ms.size()/2],ms[int(ms.size()*0.99)],ms[-1],peak]); quit(1 if miss>frames*0.02 else 0)
