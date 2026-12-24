extends SceneTree
## 표면 묶음의 비용 재기: 같은 시점을 설정마다 여러 장 그려 한 장의 시간을 견준다. 인자: 시점 이름...  (SHOTS=views.json 절대 경로)
func _initialize()->void: run.call_deferred()
func run()->void:
	root.size=Vector2i(int(OS.get_environment("BW")),int(OS.get_environment("BW"))*9/16); root.content_scale_mode=Window.CONTENT_SCALE_MODE_DISABLED
	var w := PlazaWorld.new(); root.add_child(w); w.setup(root.size); var e := WorldEnvironment.new(); e.environment=PlazaWorld.make_env(); root.add_child(e)
	var c := Camera3D.new(); c.fov=75; c.near=0.05; c.far=1600; c.cull_mask=0x7FFF; root.add_child(c); c.current=true; var V:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SHOTS")))
	var F := {"끔":Vector4(0,0,0,0),"재질":Vector4(1,0,0,0),"데칼":Vector4(0,0,1,0),"안개":Vector4(0,1,0,0),"먼지":Vector4(0,0,0,1),"모두":Vector4(1,1,1,1)}
	for k in OS.get_cmdline_user_args():
		var v:Array=V[k]; c.basis=Basis(Vector3.UP,deg_to_rad(-v[2]))*Basis(Vector3.RIGHT,deg_to_rad(v[1])); c.position=w.lifted(Vector3(v[3]+120,v[5],200-v[4])); w.update_mirrors(c); var s := k+": "; var sum := {}
		for r in 3:                                    # 순서의 영향을 줄이려고 돌아가며 세 번
			for f in F:
				SurfaceKit.set_fx(F[f]); w.update_mirrors(c); await process_frame
				var t := Time.get_ticks_usec(); await process_frame
				RenderingServer.force_sync(); sum[f]=sum.get(f,[])+[(Time.get_ticks_usec()-t)/2000.0]
		for f in F: sum[f].sort(); s+="%s %.0fms  "%[f,sum[f][1]]
		print(s," 그리기 ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)," 세모 ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME))
	quit()
