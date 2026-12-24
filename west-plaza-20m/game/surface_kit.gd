class_name SurfaceKit
extends RefCounted
## 표면 묶음: 재질의 결과 얼룩, 데칼, 트림 시트, 안개, 먼지. 쓰는 법은 tools/surf/README.md
## world.gd가 부르는 순서: setup -> 재질마다 apply -> 구역마다 read(일꾼 스레드에서도 됨), attach -> 매 프레임 tick
const FOG := Vector2(0.0018,8.0)      # 실내 안개: 1m마다의 짙기, 시작 거리(추정, 눈으로 정함)
const DECAL_FAR := 62.0               # 칸 가운데까지의 거리. 셰이더가 44m에서 다 흐리므로 칸의 반(약 17m)을 더했다
const TRIM_FAR := 70.0
const LAYER := 1 << 12                # 큰 카메라에만 보이고 거울에는 비치지 않는 묶음
const COPY := ["lift_tex","lift_k","lift_n","lift_box","look_xz","look_y","look_gain","look_n","look_pivot","exposure","env_tex"]
static var fx := Vector4(1,1,1,1)     # 재질의 결, 안개, 데칼, 먼지
var world:Node3D
var conf := {}
var quad:ArrayMesh
var dust:MultiMeshInstance3D
var dust_mat:ShaderMaterial
var own := {}
static func set_fx(v:Vector4)->void:
	fx=v; RenderingServer.global_shader_parameter_set("surf_fx",v)
func _tex(n:String,data:=false)->Texture2D:
	if world.has_method("tex"): return world.tex(n,data)
	return world._cached(n,data)
func setup(w:Node3D)->void:
	world=w
	var e := OS.get_environment("SURF_FX")          # 시험용: "1,1,1,1"
	if e!="": var a := e.split_floats(","); fx=Vector4(a[0],a[1],a[2],a[3])
	set_fx(fx)
	if FileAccess.file_exists("res://data/surface.json"): conf=JSON.parse_string(FileAccess.get_file_as_string("res://data/surface.json"))
	quad=ArrayMesh.new(); var a := []; a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=PackedVector3Array([Vector3(-0.5,0,-0.5),Vector3(0.5,0,-0.5),Vector3(0.5,0,0.5),Vector3(-0.5,0,0.5)])
	a[Mesh.ARRAY_TEX_UV]=PackedVector2Array([Vector2(0,0),Vector2(1,0),Vector2(1,1),Vector2(0,1)]); a[Mesh.ARRAY_INDEX]=PackedInt32Array([0,1,2,0,2,3])
	quad.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	_make_dust()
## 구역의 설정. 나눈 구역(z_ogado_N5)에 제 것이 없으면 묶음(z_ogado)의 것을 쓴다
func _zone_conf(zone:String)->Dictionary:
	var z:Dictionary=conf.get("zones",{})
	if z.has(zone) or not world.units.has(zone): return z.get(zone,{})
	return z.get(world.units[zone].inf.get("group",""),{})
## 재질 하나에 결을 입힌다
func apply(m:ShaderMaterial,mat:String,zone:String)->void:
	if conf.is_empty(): return
	var z := _zone_conf(zone)
	if not mat in conf.nofog:
		var f:Array=z.get("fog",[FOG.x,FOG.y]); m.set_shader_parameter("fog",Vector2(f[0],f[1]))
	var c = conf.classes.get(z.get("mats",{}).get(mat,conf.mats.get(mat,"none")))
	if c==null: return
	var w := float(z.get("wear",1.0))               # 구역의 낡은 정도
	m.set_shader_parameter("surf",1); m.set_shader_parameter("detail_tex",_tex("surf_"+c.tex)); m.set_shader_parameter("macro_tex",_tex("surf_macro"))
	m.set_shader_parameter("s_det",Vector4(1.0/float(c.m),c.n,c.a,c.g)); m.set_shader_parameter("s_mac",Vector4(c.blot*w,c.strk*w,c.scuf*w,c.rel))
## 구역의 데칼과 트림 파일을 읽는다. 노드와 재질은 만들지 않으므로 일꾼 스레드에서 불러도 된다
func read(zone:String)->Dictionary:
	var p := "res://data/surf/%s"%zone
	if not FileAccess.file_exists(p+".json"): return {}
	var inf:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(p+".json"))
	var b := FileAccess.get_file_as_bytes(p+".bin") if FileAccess.file_exists(p+".bin") else FileAccess.get_file_as_bytes(p+".bin.gz").decompress_dynamic(-1,FileAccess.COMPRESSION_GZIP)
	var cut := func(a): return b.slice(int(a[0]),int(a[0])+int(a[1]))
	var d := {decals=[],strips=[]}
	var jr:bool = zone in world.lift_info.get("jr",[])
	for c in inf.decals: var f:PackedFloat32Array=cut.call(c.d).to_float32_array(); d.decals.append([f,int(c.n),_decal_box(f,jr),c.cell])
	for s in inf.strips:
		var a := []; a.resize(Mesh.ARRAY_MAX)
		a[Mesh.ARRAY_VERTEX]=cut.call(s.v).to_vector3_array(); a[Mesh.ARRAY_NORMAL]=cut.call(s.nm).to_vector3_array(); a[Mesh.ARRAY_TEX_UV]=cut.call(s.uv).to_vector2_array()
		a[Mesh.ARRAY_COLOR]=cut.call(s.c).to_color_array(); a[Mesh.ARRAY_INDEX]=cut.call(s.i).to_int32_array(); d.strips.append([s.kind,a,_mesh_box(a[Mesh.ARRAY_VERTEX],jr),s.cell])
	return d
## 가림에 쓰는 상자: 높이표로 옮긴 자리에 딱 맞게. 셰이더가 카메라 쪽으로 당기는 만큼(45m에서 약 6cm)만 여유를 둔다
const PAD := 0.06
func _decal_box(f:PackedFloat32Array,jr:bool)->AABB:
	var lo := Vector3.INF; var hi := -Vector3.INF
	for k in range(0,f.size(),20):
		var p := Vector3(f[k+3],f[k+7],f[k+11]); var x := Vector3(f[k],f[k+4],f[k+8])*0.5; var z := Vector3(f[k+2],f[k+6],f[k+10])*0.5
		for q in [p+x+z,p+x-z,p-x+z,p-x-z]: var v:Vector3=world.lifted(q,jr); lo=lo.min(v); hi=hi.max(v)
	return AABB(lo,hi-lo).grow(PAD)
func _mesh_box(vs:PackedVector3Array,jr:bool)->AABB:
	var lo := Vector3.INF; var hi := -Vector3.INF
	for q in vs: var v:Vector3=world.lifted(q,jr); lo=lo.min(v); hi=hi.max(v)
	return AABB(lo,hi-lo).grow(PAD)
## read의 결과를 구역 노드 밑에 붙인다. 구역 노드를 지우면 함께 사라진다
func attach(zone:String,node:Node3D,d:Dictionary)->void:
	if d.is_empty(): return
	var src:ShaderMaterial=world.kit_source(zone) if world.has_method("kit_source") else null      # 스트리밍 판: 가까운 빛 상자만 가진 재질
	if src==null: for n in node.find_children("*","MeshInstance3D",true,false): if n.material_override is ShaderMaterial and not n.has_meta("surf"): src=n.material_override; break
	var dm := _mat("surf_decal",src,zone); dm.set_shader_parameter("decal_tex",_tex("surf_decal"))
	for c in d.decals:
		var mm := MultiMesh.new(); mm.transform_format=MultiMesh.TRANSFORM_3D; mm.use_colors=true; mm.use_custom_data=true; mm.mesh=quad; mm.instance_count=c[1]; mm.buffer=c[0]
		var i := MultiMeshInstance3D.new(); i.multimesh=mm; i.material_override=dm; _put(i,_cell(zone,node,c[3]),DECAL_FAR,c[2])
	if d.strips.is_empty(): return
	var tm := _mat("surface",src,zone); var gm := _mat("surf_grime",src,zone); gm.set_shader_parameter("macro_tex",_tex("surf_macro"))
	tm.set_shader_parameter("albedo_tex",_tex("surf_trim")); tm.set_shader_parameter("normal_tex",_tex("surf_trim_n",true)); tm.set_shader_parameter("detail_tex",_tex("surf_metal")); tm.set_shader_parameter("macro_tex",_tex("surf_macro"))
	tm.set_shader_parameter("surf",1); tm.set_shader_parameter("nmap",1.0); tm.set_shader_parameter("gloss_a",true); tm.set_shader_parameter("gloss",0.8); tm.set_shader_parameter("f0",0.12); tm.set_shader_parameter("env_blur",3.0)
	tm.set_shader_parameter("s_det",Vector4(2.0,0.2,0.4,0.6)); tm.set_shader_parameter("s_mac",Vector4(0.12,0.05,0.10,0.0))
	for s in d.strips:
		var me := ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,s[1])
		var i := MeshInstance3D.new(); i.mesh=me; i.material_override=tm if s[0]=="trim" else gm; _put(i,_cell(zone,node,s[3]),TRIM_FAR if s[0]=="trim" else DECAL_FAR,s[2])
## 스트리밍 판에서는 칸 노드 밑에 붙여, 그 칸이 안 보이는 자리에서는 함께 꺼지게 한다
func _cell(zone:String,node:Node3D,c:Array)->Node3D:
	if not (world.has_method("cell_node") and "units" in world and world.units.has(zone)): return node
	var n:Node3D=world.cell_node(world.units[zone],Vector4i(0,int(c[0]),int(c[1]),int(c[2]))); return n if n!=null else node
func _put(i:GeometryInstance3D,node:Node3D,far:float,box:AABB)->void:
	i.set_meta("surf",true); i.layers=LAYER; i.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; i.custom_aabb=box; i.extra_cull_margin=0.0; i.visibility_range_end=far; node.add_child(i)
func _mat(sh:String,src:ShaderMaterial,zone:String)->ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader=load("res://%s.gdshader"%sh)
	if src!=null: for p in COPY: m.set_shader_parameter(p,src.get_shader_parameter(p))
	var f:Array=_zone_conf(zone).get("fog",[FOG.x,FOG.y]); m.set_shader_parameter("fog",Vector2(f[0],f[1])); return m
## 먼지: 카메라 둘레 8m 상자 안에서 되풀이되는 작은 점 600개. 계산은 모두 셰이더에서 한다
func _make_dust()->void:
	var mm := MultiMesh.new(); mm.transform_format=MultiMesh.TRANSFORM_3D; mm.use_custom_data=true; mm.mesh=quad; mm.instance_count=600; var r := RandomNumberGenerator.new(); r.seed=7
	for i in 600: mm.set_instance_transform(i,Transform3D()); mm.set_instance_custom_data(i,Color(r.randf(),r.randf(),r.randf(),r.randf()))
	mm.custom_aabb=AABB(Vector3(-4,-4,-4),Vector3(8,8,8)); dust_mat=ShaderMaterial.new(); dust_mat.shader=load("res://surf_dust.gdshader")
	dust=MultiMeshInstance3D.new(); dust.multimesh=mm; dust.material_override=dust_mat; dust.layers=LAYER; dust.visible=false; world.add_child(dust)
func tick(cam:Camera3D)->void:
	dust.visible=fx.w>0.0
	if dust.visible: dust.global_position=cam.global_position
