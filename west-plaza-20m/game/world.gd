class_name PlazaWorld
extends Node3D
## plaza.bin을 메시·충돌·재질로 바꾸고, 바닥과 천장의 평면 반사 카메라를 관리한다.
const CEIL_H := 2.9
const L_MAIN := 1        # 레이어 1: 일반
const L_FLOOR := 2       # 레이어 2: 바닥(바닥 반사에서 제외)
const L_CEIL := 4        # 레이어 3: 천장 위쪽(천장 반사에서 제외)
const L_FLAG := 1 << 9   # 반사 카메라 표시
# 이름: [텍스처, 색조, 발광, 광택, f0, 환경 흐림, 평면반사(1 바닥 2 천장), 흐림폭, 요철]
const MAT := {
	"floor":["floor",Color(0.37,0.365,0.37),0.0,1.0,0.06,2,1,0.26,0.05],
	"floor2":["floor2",Color(0.66,0.66,0.66),0.0,0.65,0.035,2,1,0.075,0.04],
	"odfloor":["odfloor",Color(0.80,0.80,0.80),0.0,0.8,0.04,2,1,0.07,0.04],
	"kfloor":["kfloor",Color(0.72,0.73,0.74),0.0,0.9,0.045,2,1,0.06,0.03],
	"kapron":["kfloor",Color(0.36,0.37,0.38),0.0,0.9,0.045,2,1,0.06,0.03],
	"jfloor2":["jfloor2",Color(0.80,0.80,0.79),0.0,0.9,0.045,2,1,0.06,0.03],
	"bfloor":["bfloor",Color(0.80,0.80,0.79),0.0,1.0,0.05,2,1,0.06,0.03],
	"bhall":["bhall",Color(0.84,0.84,0.83),0.0,1.0,0.05,2,1,0.06,0.03],
	"bceil":["kceil",Color(0.88,0.88,0.87),0.0,1.0,0.05,2,2,0.05,0.0],
	"pfloor":["mfloor",Color(0.76,0.76,0.75),0.0,0.8,0.04,2,1,0.07,0.05],
	"kceil2":["kceil",Color(0.92,0.93,0.93),0.0,1.0,0.05,2,2,0.05,0.0],
	"mfloor":["mfloor",Color(0.80,0.80,0.79),0.0,0.8,0.04,2,1,0.07,0.05],
	"mapron":["kfloor",Color(0.44,0.44,0.445),0.0,0.6,0.04,2,1,0.09,0.03],
	"mceil":["mceil",Color(0.84,0.83,0.80),0.0,1.0,0.07,2,2,0.05,0.0],
	"mceil2":["mceil2",Color(0.82,0.81,0.79),0.0,1.0,0.07,2,2,0.05,0.0],
	"cobble":["cobble",Color(0.72,0.735,0.77),0.0,0.8,0.04,2,1,0.10,0.10],
	"jrfloor":["jrfloor",Color(0.80,0.80,0.80),0.0,1.0,0.045,2,1,0.05,0.02],
	"j12par":["j12par",Color(0.80,0.79,0.80),0.0,1.0,0.04,2,1,0.05,0.02],
	"j11floor":["j11floor",Color(0.72,0.73,0.70),0.0,1.0,0.045,2,1,0.05,0.02],
	"j9gray":["jrfloor",Color(0.52,0.54,0.555),0.0,1.0,0.045,2,1,0.05,0.02],
	"jrdark":["jrdark",Color(0.85,0.85,0.88),0.0,1.0,0.045,2,1,0.05,0.02],
	"pinkfloor":["pinkfloor",Color(0.82,0.82,0.82),0.0,0.8,0.04,2,1,0.08,0.04],
	"terr":["terr",Color(0.80,0.80,0.80),0.0,0.5,0.035,2,1,0.10,0.04],
	"asphalt":["asphalt",Color(0.36,0.33,0.29),0.0,0.4,0.03,2,1,0.09,0.08],
	"ceil":["ceil",Color(1.22,1.22,1.24),0.0,1.0,0.10,2,2,0.17,0.0],
	"concrete":["concrete",Color(0.80,0.78,0.74),0.0,0.12,0.04,5],
	"white":["white",Color(1,1,1),0.0,0.25,0.04,4],
	"gloss":["white",Color(0.84,0.85,0.90),0.0,0.7,0.045,3.0],
	"green":["green",Color(1,1,1),0.0,0.8,0.05,2.2],
	"steel":["steel",Color(0.8,0.8,0.82),0.0,0.8,0.42,3.2],
	"tactile":["tactile",Color(0.42,0.42,0.52),0.0,0.5,0.04,4],
	"wood":["wood",Color(1,1,1),0.0,0.8,0.05,2.5],
	"walltile":["walltile",Color(1.35,1.38,1.42),0.0,0.35,0.04,4],
	"stone":["floor",Color(0.95,0.93,0.9),0.0,0.4,0.04,4],
	"step":["floor",Color(0.62,0.61,0.59),0.0,0.4,0.04,4],
	"granite":["floor",Color(0.72,0.7,0.68),0.0,0.6,0.04,3],
	"dark":["",Color(0.03,0.03,0.03)],
	"groove":["",Color(0.42,0.36,0.29)],
	"seam":["",Color(0.72,0.60,0.46)],
	"rubber":["",Color(0.06,0.06,0.06),0.0,0.4,0.04,4],
	"shaft":["walltile",Color(1.1,1.05,0.95)],
	"paint":["",Color(0.75,0.72,0.62)],
	"cone":["",Color(0.38,0.54,0.42),0.6,0.5,0.06,3],
	"coneoff":["",Color(0.05,0.05,0.05),0.0,0.5,0.05,3],
	"trim":["",Color(0.75,0.75,0.72),0.0,0.5,0.05,3],
	"sign":["atlas",Color(0.9,0.9,0.9),0.0,0.4,0.04,4],
	"locker":["steel",Color(1.1,1.09,1.05),0.0,0.4,0.05,4],
	"lockface":["atlas",Color(1,1,1),0.0,0.5,0.05,3],
	"door":["steel",Color(0.42,0.43,0.38),0.0,0.5,0.06,4],
	"ad":["atlas",Color(1,1,1),1.5,0.8,0.04,1.0],
	"panel":["",Color(1.0,0.985,1.06),3.0,0.5,0.04,2],
	"signlit":["atlas",Color(1,1,1.04),0.85,0.6,0.04,2],
	"lamp":["",Color(1.0,0.95,0.84),14.0],
	"tube":["",Color(1.0,0.97,0.9),9.0],
	"sky":["",Color(0.95,0.96,1.10),8.0],
	"shopglow":["atlas",Color(1.0,0.97,0.92),1.0],
}
const FLOORS := ["floor","floor2","asphalt","cobble","odfloor","jrfloor","jrdark","pinkfloor","terr","kfloor","kapron","mfloor","mapron","jfloor2","j11floor","j12par","pfloor","bfloor","bhall","j9gray"]
const LEVEL := {"kfloor":0.60,"kapron":0.60,"mfloor":-2.10,"mapron":-2.10,"jfloor2":0.60,"pfloor":-2.40,"bfloor":-3.88,"bhall":-3.88}      # 바닥 높이(없으면 0)
const CEIL_LEVEL := {"mceil":-2.10,"mceil2":-2.10,"kceil2":0.60,"bceil":-3.88}                                # 이 바닥에 서 있을 때만 거울처럼 비치는 천장
const CEIL_LOW := 0.63
const CEIL_B2 := -0.58     # 게이오 승강장 천장
const PART_SHIFT := 3      # 둘째 파일의 모형은 레이어 4~6(셋째는 7~9)을 써서, 아래층 거울에 위층이 가리지 않게 한다
const CEIL_KEIO := 3.10    # 게이오 개찰구 안쪽의 낮은 천장
const PART_Y := [0.0,-3.88,0.0]                                                # 구역마다의 바닥 높이와 주변 그림을 본 자리
const PART_O := [Vector3(-0.2,1.5,-0.8),Vector3(-14.0,-2.2,91.5),Vector3(126.0,1.6,6.0)]
var ceil_key := 99.0
const CEILS := ["ceil","mceil","mceil2","kceil2","bceil","seam","groove","dark","cone","coneoff","trim","lamp","shaft"]
var info := {}
var mirrors := []
var part_raised := []     # 둘째 파일 구역의 [높이, 외곽]
var raised := []          # 바닥이 높은 구역(게이오 쪽): [높이, 외곽]
var floor_mats := {}
var ceil_mats := {}
var floor_z := 99.0
var tri_total := 0
var cache := {}
var parts := []           # 둘째 파일부터의 설명(keio_b2.json ...)
func _cached(n:String,data:=false)->Texture2D:
	if not cache.has(n): cache[n]=_tex(n,data)
	return cache[n]
func _tex(n:String,data:=false)->Texture2D:
	var im := Image.load_from_file(ProjectSettings.globalize_path("res://tex/%s.png"%n))
	im.generate_mipmaps(data)
	return ImageTexture.create_from_image(im)
func _bytes(n:String)->PackedByteArray:
	return FileAccess.get_file_as_bytes("res://data/%s.bin"%n) if FileAccess.file_exists("res://data/%s.bin"%n) \
		else FileAccess.get_file_as_bytes("res://data/%s.bin.gz"%n).decompress_dynamic(-1,FileAccess.COMPRESSION_GZIP)   # 저장소에는 줄인 파일만 있음
func setup(size:Vector2i,exposure:=1.28)->void:
	info = JSON.parse_string(FileAccess.get_file_as_string("res://data/plaza.json"))
	for i in 2:
		var vp := SubViewport.new(); vp.size=size/2; vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS; vp.msaa_3d=Viewport.MSAA_DISABLED
		vp.world_3d=get_viewport().find_world_3d(); add_child(vp)
		var c := Camera3D.new(); vp.add_child(c)
		c.cull_mask = L_FLAG | L_MAIN | (L_CEIL if i==0 else L_FLOOR)
		var e := Environment.new(); e.background_mode=Environment.BG_COLOR; e.background_color=Color.BLACK; e.tonemap_mode=Environment.TONE_MAPPER_LINEAR; c.environment=e
		mirrors.append([vp,c])
	var b := _bytes("plaza")
	_load(info,b,0,exposure); b.clear()
	for k in info.get("parts",[]).size():
		var pi:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%info.parts[k])); parts.append(pi)
		_load(pi,_bytes(info.parts[k]),k+1,exposure)
func _load(inf:Dictionary,b:PackedByteArray,part:int,exposure:float)->void:
	var cut := func(a): return b.slice(int(a[0]),int(a[0])+int(a[1]))
	var lm:Texture2D = ImageTexture.create_from_image(Image.create_from_data(int(inf.lightmap.w),int(inf.lightmap.h),false,Image.FORMAT_RGBAH,cut.call(inf.lightmap.d)))
	var ei := Image.create_from_data(int(inf.env.w),int(inf.env.h),false,Image.FORMAT_RGBAH,cut.call(inf.env.d)); ei.generate_mipmaps()
	var env_tex := ImageTexture.create_from_image(ei)          # 구역 가운데에서 본 주변 그림
	var sh := load("res://surface.gdshader")
	var white := ImageTexture.create_from_image(Image.create_from_data(1,1,false,Image.FORMAT_RGB8,PackedByteArray([255,255,255])))
	var mats := MAT.duplicate()
	var extra:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/mats.json"))
	for k in extra:
		var x:Dictionary=extra[k]; mats[k]=[x.tex,Color(x.tint[0],x.tint[1],x.tint[2]),x.emission,x.gloss,x.f0,x.env_blur]
	for s in inf.surfaces:
		var a := []; a.resize(Mesh.ARRAY_MAX)
		a[Mesh.ARRAY_VERTEX]=cut.call(s.v).to_vector3_array(); a[Mesh.ARRAY_NORMAL]=cut.call(s.nm).to_vector3_array()
		a[Mesh.ARRAY_TEX_UV]=cut.call(s.uv).to_vector2_array(); a[Mesh.ARRAY_TEX_UV2]=cut.call(s.uv2).to_vector2_array()
		var cb:PackedByteArray=cut.call(s.c); var cc:=PackedColorArray(); cc.resize(int(s.n))
		for k in int(s.n): cc[k]=Color8(cb[k*4],cb[k*4+1],cb[k*4+2])
		a[Mesh.ARRAY_COLOR]=cc; a[Mesh.ARRAY_INDEX]=cut.call(s.i).to_int32_array(); tri_total+=a[Mesh.ARRAY_INDEX].size()/3
		var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
		var d:Array=mats[s.name]; var mt := ShaderMaterial.new(); mt.shader=sh
		if d[0]!="" and not cache.has(d[0]): cache[d[0]]=_tex(d[0])
		mt.set_shader_parameter("albedo_tex",cache[d[0]] if d[0]!="" else white)
		mt.set_shader_parameter("lightmap",lm); mt.set_shader_parameter("env_tex",env_tex); mt.set_shader_parameter("exposure",exposure); mt.set_shader_parameter("base_y",PART_Y[part]); mt.set_shader_parameter("env_o",PART_O[part])
		mt.set_shader_parameter("tint",Vector3(d[1].r,d[1].g,d[1].b))
		if d.size()>2: mt.set_shader_parameter("emission",d[2])
		if d.size()>3:
			mt.set_shader_parameter("gloss",d[3]); mt.set_shader_parameter("f0",d[4]); mt.set_shader_parameter("env_blur",float(d[5]))
		if d.size()>6:
			mt.set_shader_parameter("planar",d[6]); mt.set_shader_parameter("mirror_tex",mirrors[d[6]-1][0].get_texture()); mt.set_shader_parameter("blur_px",d[7]); mt.set_shader_parameter("bump",d[8])
			mt.set_shader_parameter("panel_origin",Vector2(-119.991+120.0,-(200.857-200.0)))
			if d[6]==1: floor_mats["%s|%d"%[s.name,part]]=mt
			else: ceil_mats["%s|%d"%[s.name,part]]=mt
			if d[6]==1: mt.set_shader_parameter("normal_tex",_cached(d[0]+"_n",true))
		var mi := MeshInstance3D.new(); mi.name=s.name; mi.mesh=m; mi.material_override=mt; mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if s.name=="kglasst":                              # 난간의 초록빛 유리: 비치는 재질
			var gm := StandardMaterial3D.new(); gm.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA; gm.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED; gm.albedo_color=Color(0.50,0.70,0.66,0.30); mi.material_override=gm
		mi.layers = (L_FLOOR if s.name in FLOORS else (L_CEIL if s.name in CEILS else L_MAIN)) << (PART_SHIFT*part); add_child(mi)
	for r in inf.get("raised",[]):
		if r.slope: continue
		var pg := PackedVector2Array(); for v in r.poly: pg.append(Vector2(v[0],v[1]))
		(part_raised if part==1 else raised).append([float(r.z),pg])
	var body := StaticBody3D.new(); var cs := CollisionShape3D.new(); var sp := ConcavePolygonShape3D.new(); sp.backface_collision=true
	sp.set_faces(cut.call(inf.collision).to_vector3_array()); cs.shape=sp; body.add_child(cs); add_child(body)
static func make_env()->Environment:
	var e := Environment.new(); e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.9,0.95,1.0)
	e.tonemap_mode=Environment.TONE_MAPPER_REINHARDT; e.tonemap_white=4.0; e.glow_enabled=true; e.glow_intensity=0.4; e.glow_bloom=0.03; e.glow_hdr_threshold=1.3
	return e
func update_mirrors(cam:Camera3D)->void:
	var fz := 0.0                                      # 카메라가 선 바닥 높이에서 반사하고, 다른 높이의 바닥은 주변 그림으로 반사
	for r in raised: if Geometry2D.is_point_in_polygon(Vector2(cam.global_position.x,cam.global_position.z),r[1]): fz=r[0]
	var part := 0                                      # 승강장은 콩코스 바로 아래라 눈높이로 구별
	if cam.global_position.y<-0.6: for r in part_raised: if Geometry2D.is_point_in_polygon(Vector2(cam.global_position.x,cam.global_position.z),r[1]): fz=r[0]; part=1
	for i in 2:
		var lay:int = L_MAIN | (L_CEIL if i==0 else L_FLOOR)
		mirrors[i][1].cull_mask = L_FLAG | (lay<<PART_SHIFT if part==1 else lay|(lay<<(PART_SHIFT*2)))     # 같은 높이의 구역은 함께 비친다
	var ck := 0.6 if fz>0.5 and cam.global_position.z>93.0 else minf(fz,0.0)      # 어느 천장에 거울을 쓸지
	if fz!=floor_z or ck!=ceil_key:
		floor_z=fz; ceil_key=ck
		for k in floor_mats: floor_mats[k].set_shader_parameter("planar",1 if is_equal_approx(LEVEL.get(k.get_slice("|",0),0.0),fz) else 0)
		for k in ceil_mats: ceil_mats[k].set_shader_parameter("planar",2 if is_equal_approx(CEIL_LEVEL.get(k.get_slice("|",0),0.0),ck) else 0)
	for i in 2:
		var h := floor_z if i==0 else (CEIL_B2 if part==1 else CEIL_LOW if floor_z<-2.0 else (CEIL_KEIO if ceil_key>0.5 else CEIL_H)); var c:Camera3D=mirrors[i][1]; var t := cam.global_transform
		var f := func(v:Vector3): return Vector3(v.x,-v.y,v.z)
		var o := t.origin; o.y=2.0*h-o.y
		c.global_transform=Transform3D(Basis(-f.call(t.basis.x),f.call(t.basis.y),f.call(t.basis.z)),o)
		c.fov=cam.fov; c.keep_aspect=cam.keep_aspect; c.near=cam.near; c.far=cam.far
