extends SceneTree
## 성능 재기: 시점마다 그리기 호출, 삼각형, 한 장 그리는 시간을 재고 화면을 남긴다. 인자: 저장 폴더 [시점 이름...]. 시점은 views.json(지은 높이)
## 환경 변수 SIZE=900 화면 한 변, PNG=0 화면을 남기지 않음, OUT=파일 이름(기본 perf.json), VIEWS=다른 시점 파일
func _initialize()->void: run.call_deferred()
func mem()->float:
	var t := FileAccess.open("/proc/self/status",FileAccess.READ).get_buffer(2000).get_string_from_ascii(); var i := t.find("VmRSS:")
	return t.substr(i+6,20).strip_edges().get_slice(" ",0).to_float()/1024.0
func run()->void:
	var a := OS.get_cmdline_user_args(); var out:String=a[0]; var t0:=Time.get_ticks_msec(); var n := int(OS.get_environment("SIZE")) if OS.has_environment("SIZE") else 900
	root.size=Vector2i(n,n); root.content_scale_mode=Window.CONTENT_SCALE_MODE_DISABLED
	var w := PlazaWorld.new(); root.add_child(w); w.setup(root.size); var boot := Time.get_ticks_msec()-t0
	var e := WorldEnvironment.new(); e.environment=PlazaWorld.make_env(); root.add_child(e)
	var c := Camera3D.new(); c.fov=90; c.near=0.05; c.far=1600; c.cull_mask=0x7FFF; root.add_child(c); c.current=true
	w.update_mirrors(c); await create_timer(0.1).timeout
	var V:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("VIEWS") if OS.has_environment("VIEWS") else "res://tests/views.json")); var R := {}
	for k in (a.slice(1) if a.size()>1 else V.keys()):
		c.basis=Basis(Vector3.UP,deg_to_rad(-V[k][2]))*Basis(Vector3.RIGHT,deg_to_rad(V[k][1])); c.position=w.lifted(Vector3(V[k][3]+120,V[k][5],-(V[k][4]-200)))
		var t1 := Time.get_ticks_msec(); w.update_mirrors(c); var tl := Time.get_ticks_msec()-t1
		for i in 4: await process_frame
		await create_timer(0.15).timeout                                  # 가림 벽은 다른 스레드에서 준비된다
		await process_frame; await process_frame
		var t2 := Time.get_ticks_usec(); await process_frame; await RenderingServer.frame_post_draw; var im := root.get_texture().get_image(); var ft := (Time.get_ticks_usec()-t2)/1000.0
		R[k]={draws=RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME),tris=RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME),ms=ft,load_ms=tl,
			video_mb=RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_VIDEO_MEM_USED)/1048576.0,tex_mb=RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TEXTURE_MEM_USED)/1048576.0,buf_mb=RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_BUFFER_MEM_USED)/1048576.0,rss_mb=mem()}
		if w.has_method("stats"): R[k].merge(w.stats())
		if OS.get_environment("PNG")!="0": im.save_png("%s/%s.png"%[out,k])
	var f := FileAccess.open("%s/%s"%[out,OS.get_environment("OUT") if OS.has_environment("OUT") else "perf.json"],FileAccess.WRITE); f.store_string(JSON.stringify({boot_ms=boot,rss_mb=mem(),views=R},"\t")); f.close()
	print("켜는 데 ",boot," ms, 메모리 ",int(mem())," MB"); quit()
