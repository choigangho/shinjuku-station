extends SceneTree
func _initialize()->void: run.call_deferred()
func run()->void:
	var out:String=OS.get_cmdline_user_args()[0]
	var J:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/s.json")); var b:=FileAccess.get_file_as_bytes("res://data/s.bin")
	var cut:=func(a): return b.slice(int(a[0]),int(a[0])+int(a[1]))
	root.content_scale_mode=Window.CONTENT_SCALE_MODE_DISABLED; root.msaa_3d=Viewport.MSAA_4X
	var ei:=Image.create_from_data(256,128,false,Image.FORMAT_RGBAH,cut.call(J.env)); ei.generate_mipmaps(); var env:=ImageTexture.create_from_image(ei)
	var W:=ImageTexture.create_from_image(Image.create_from_data(1,1,false,Image.FORMAT_RGB8,PackedByteArray([255,255,255]))); var tc:={}; var sh:=load("res://surface.gdshader")
	for s in J.surfaces:
		var a:=[]; a.resize(Mesh.ARRAY_MAX); a[Mesh.ARRAY_VERTEX]=cut.call(s.v).to_vector3_array(); a[Mesh.ARRAY_NORMAL]=cut.call(s.nm).to_vector3_array(); a[Mesh.ARRAY_TEX_UV]=cut.call(s.uv).to_vector2_array()
		var u:=PackedVector2Array(); u.resize(int(s.n)); u.fill(Vector2(-1,-1)); a[Mesh.ARRAY_TEX_UV2]=u
		var cb:PackedByteArray=cut.call(s.c); var cc:=PackedColorArray(); cc.resize(int(s.n))
		for k in int(s.n): cc[k]=Color8(cb[k*4],cb[k*4+1],cb[k*4+2])
		a[Mesh.ARRAY_COLOR]=cc; a[Mesh.ARRAY_INDEX]=cut.call(s.i).to_int32_array()
		var m:=ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a); var mt:=ShaderMaterial.new(); mt.shader=sh; var d:Dictionary=s.mat
		if d.tex!="" and not tc.has(d.tex):
			var im:=Image.load_from_file(J.tex+d.tex+".png"); im.generate_mipmaps(); tc[d.tex]=ImageTexture.create_from_image(im)
		mt.set_shader_parameter("albedo_tex",tc[d.tex] if d.tex!="" else W); mt.set_shader_parameter("env_tex",env); mt.set_shader_parameter("tint",Vector3(d.tint[0],d.tint[1],d.tint[2]))
		mt.set_shader_parameter("emission",d.emission); mt.set_shader_parameter("gloss",d.gloss); mt.set_shader_parameter("f0",d.f0); mt.set_shader_parameter("env_blur",float(d.env_blur))
		var mi:=MeshInstance3D.new(); mi.mesh=m; mi.material_override=mt; root.add_child(mi)
	var e:=Environment.new(); e.background_mode=Environment.BG_COLOR; e.background_color=Color(.25,.23,.2); e.tonemap_mode=Environment.TONE_MAPPER_FILMIC; e.tonemap_white=5.0; e.glow_enabled=true; e.glow_intensity=.4; e.glow_bloom=.02; e.glow_hdr_threshold=1.6
	var we:=WorldEnvironment.new(); we.environment=e; root.add_child(we); var c:=Camera3D.new(); c.near=.05; c.cull_mask=7; root.add_child(c); c.current=true
	for i in J.cams.size():
		var q:Array=J.cams[i]; root.size=Vector2i(int(q[7]),int(q[8])); c.fov=q[6]; c.look_at_from_position(Vector3(q[0],q[2],-q[1]),Vector3(q[3],q[5],-q[4]))
		for k in 3: await process_frame
		await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png("%s/%d.png"%[out,i])
	quit()
