class_name PlazaWorld
extends Node3D
## plaza.bin을 메시·충돌·재질로 바꾸고, 바닥과 천장의 평면 반사 카메라를 관리한다.
const CEIL_H := 2.9
const L_MAIN := 1        # 레이어 1: 일반
const L_FLOOR := 2       # 레이어 2: 바닥(바닥 반사에서 제외)
const L_CEIL := 4        # 레이어 3: 천장 위쪽(천장 반사에서 제외)
const L_FLAG := 1 << 19   # 반사 카메라 표시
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
const CEIL_B2S := -1.01    # 그 남쪽(z 156.4부터)의 낮은 천장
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
var zone_parts := []      # 따로 만든 구역: {inf, nodes, poly, z0, z1}. 카메라가 들어간 구역만 거울에 비친다
var zone_now := -2
var look := {}            # data/look.json: 구역별 빛 배율과 재질 색 맞춤(없으면 그대로)
var lift_info := {}       # data/lift.json: 지은 높이를 실제 높이로 옮기는 표(tools/lift.py). 없으면 지은 높이 그대로
var lift_raw := PackedByteArray()
var lift_tex:Texture2DArray
var lift_tex2:Texture2DArray       # JR 승강장과 열차가 쓰는 둘째 표(lift_info.jr에 적힌 구역)
var parts := []           # 둘째 파일부터의 설명(keio_b2.json ...)
func _load_lift()->void:
	if not FileAccess.file_exists("res://data/lift.json"): return
	lift_info=JSON.parse_string(FileAccess.get_file_as_string("res://data/lift.json")); lift_raw=_bytes("lift")
	var nx := int(lift_info.nx); var ny := int(lift_info.ny); var im:Array[Image]=[]
	for k in lift_info.knots.size(): im.append(Image.create_from_data(nx,ny,false,Image.FORMAT_RH,lift_raw.slice(k*nx*ny*2,(k+1)*nx*ny*2)))
	lift_tex=Texture2DArray.new(); lift_tex.create_from_images(im)
	if lift_info.has("jr"):
		im=[]; var o:int=lift_info.knots.size()*nx*ny*2
		for k in lift_info.knots.size(): im.append(Image.create_from_data(nx,ny,false,Image.FORMAT_RH,lift_raw.slice(o+k*nx*ny*2,o+(k+1)*nx*ny*2)))
		lift_tex2=Texture2DArray.new(); lift_tex2.create_from_images(im)
## 지은 자리 p가 실제 높이에 맞추어 얼마나 올라가나(m)
func lift(p:Vector3,jr:=false)->float:
	if lift_info.is_empty(): return 0.0
	var ks:Array=lift_info.knots; var n := ks.size()
	if p.y<=ks[0] or p.y>=ks[n-1]: return 0.0
	var k := 0
	while k<n-2 and p.y>=ks[k+1]: k+=1
	var nx := int(lift_info.nx); var ny := int(lift_info.ny); var x := clampf(p.x-120.0-lift_info.x0,0.0,nx-1.001); var y := clampf(200.0-p.z-lift_info.y0,0.0,ny-1.001)
	var i := int(x); var j := int(y); var a := x-i; var b := y-j; var r := [0.0,0.0]
	for m in 2:
		var o := ((k+m+(n if jr else 0))*nx*ny+j*nx+i)*2
		r[m]=lerpf(lerpf(lift_raw.decode_half(o),lift_raw.decode_half(o+2),a),lerpf(lift_raw.decode_half(o+nx*2),lift_raw.decode_half(o+nx*2+2),a),b)
	return lerpf(r[0],r[1],(p.y-ks[k])/(ks[k+1]-ks[k]))
func lifted(p:Vector3,jr:=false)->Vector3: return Vector3(p.x,p.y+lift(p,jr),p.z)
## 거꾸로: 실제 자리에서 지은 자리를 찾는다(거울이 어느 바닥인지 고를 때)
func unlifted(p:Vector3)->Vector3:
	if lift_info.is_empty(): return p
	var lo := p.y-2.0; var hi := p.y+2.0
	for i in 14:
		var m := (lo+hi)/2.0
		if m+lift(Vector3(p.x,m,p.z))<p.y: lo=m
		else: hi=m
	return Vector3(p.x,(lo+hi)/2.0,p.z)
## 표의 굽은 곳에 걸친 큰 세모를 한 변 m칸으로 나눈다(lift.json의 split: [세모 번호, m])
func _split(a:Array,sp:Array)->void:
	var ix:PackedInt32Array=a[Mesh.ARRAY_INDEX]; var vs:PackedVector3Array=a[Mesh.ARRAY_VERTEX]; var ns:PackedVector3Array=a[Mesh.ARRAY_NORMAL]; var ua:PackedVector2Array=a[Mesh.ARRAY_TEX_UV]; var ub:PackedVector2Array=a[Mesh.ARRAY_TEX_UV2]; var cs:PackedColorArray=a[Mesh.ARRAY_COLOR]
	for e in sp:
		var t := int(e[0])*3; var m := int(e[1]); var A := ix[t]; var B := ix[t+1]; var C := ix[t+2]; var o := vs.size()
		for i in m+1: for j in m+1-i:
			var u := float(i)/m; var v := float(j)/m; var w := 1.0-u-v
			vs.append(vs[A]*w+vs[B]*u+vs[C]*v); ns.append(ns[A]); ua.append(ua[A]*w+ua[B]*u+ua[C]*v); ub.append(ub[A]*w+ub[B]*u+ub[C]*v); cs.append(cs[A]*w+cs[B]*u+cs[C]*v)
		var at := func(i:int,j:int)->int: return o+i*(m+1)-i*(i-1)/2+j
		for i in m: for j in m-i:
			ix.append_array([at.call(i,j),at.call(i+1,j),at.call(i,j+1)])
			if j<m-i-1: ix.append_array([at.call(i+1,j),at.call(i+1,j+1),at.call(i,j+1)])
		ix[t+1]=A; ix[t+2]=A                                      # 원래 세모는 없앤다
	a[Mesh.ARRAY_INDEX]=ix; a[Mesh.ARRAY_VERTEX]=vs; a[Mesh.ARRAY_NORMAL]=ns; a[Mesh.ARRAY_TEX_UV]=ua; a[Mesh.ARRAY_TEX_UV2]=ub; a[Mesh.ARRAY_COLOR]=cs
func _split_faces(cf:PackedVector3Array,sp:Array)->PackedVector3Array:
	for e in sp:
		var t := int(e[0])*3; var m := int(e[1]); var A := cf[t]; var B := cf[t+1]; var C := cf[t+2]; var at := func(i:int,j:int)->Vector3: return A+(B-A)*(float(i)/m)+(C-A)*(float(j)/m)
		var first := true
		for i in m: for j in m-i:
			var q := [at.call(i,j),at.call(i+1,j),at.call(i,j+1)]
			if first: first=false; for k in 3: cf[t+k]=q[k]
			else: cf.append_array(q)
			if j<m-i-1: cf.append_array([at.call(i+1,j),at.call(i+1,j+1),at.call(i,j+1)])
	return cf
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
	var only := OS.get_environment("ZONE_ONLY")          # 시험용: 따로 만든 구역 하나만 불러오기
	info = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%(only if only!="" else "plaza")))
	if FileAccess.file_exists("res://data/look.json"): look=JSON.parse_string(FileAccess.get_file_as_string("res://data/look.json"))
	_load_lift()
	exposure*=float(look.get("exposure",1.0))
	for i in 2:
		var vp := SubViewport.new(); vp.size=size/2; vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS; vp.msaa_3d=Viewport.MSAA_DISABLED
		vp.world_3d=get_viewport().find_world_3d(); add_child(vp)
		var c := Camera3D.new(); vp.add_child(c)
		c.cull_mask = L_FLAG | L_MAIN | (L_CEIL if i==0 else L_FLOOR)
		var e := Environment.new(); e.background_mode=Environment.BG_COLOR; e.background_color=Color.BLACK; e.tonemap_mode=Environment.TONE_MAPPER_LINEAR; c.environment=e
		mirrors.append([vp,c])
	if only!="": _load(info,_bytes(only),3,exposure); return
	var b := _bytes("plaza")
	_load(info,b,0,exposure); b.clear()
	for k in info.get("parts",[]).size():
		var pi:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%info.parts[k])); parts.append(pi)
		_load(pi,_bytes(info.parts[k]),k+1,exposure)
	var zl = JSON.parse_string(FileAccess.get_file_as_string("res://data/zones.json")) if FileAccess.file_exists("res://data/zones.json") else []
	for n in zl:                                          # 따로 만들어 합친 구역들
		var zi:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%n)); parts.append(zi)
		_load(zi,_bytes(n),3,exposure)
	if FileAccess.file_exists("res://data/temp_walls.json"):          # 아직 없는 구역으로 트인 곳을 막는 가림막. 그 구역을 합칠 때 줄을 지운다
		for w in JSON.parse_string(FileAccess.get_file_as_string("res://data/temp_walls.json")): _temp_wall(w)
func _temp_wall(w:Dictionary)->void:                          # a, b: 지도 좌표 두 점, z: [바닥, 위끝]
	var p := Vector3(w.a[0]+120.0,w.z[0],200.0-w.a[1]); var q := Vector3(w.b[0]+120.0,w.z[0],200.0-w.b[1]); var d := q-p; var h:float=w.z[1]-w.z[0]
	var mi := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size=Vector3(d.length()+0.1,h,0.06); mi.mesh=bm; mi.layers=L_MAIN<<(PART_SHIFT*4)      # 거울에는 비치지 않는다
	var m := StandardMaterial3D.new(); m.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED; m.albedo_color=Color(0.40,0.40,0.39); mi.material_override=m; mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.transform=Transform3D(Basis(Vector3.UP,atan2(-d.z,d.x)),(p+q)/2.0+Vector3(0,h/2.0,0)); add_child(mi)
	var sb := StaticBody3D.new(); var cs := CollisionShape3D.new(); var bs := BoxShape3D.new(); bs.size=bm.size; cs.shape=bs; sb.add_child(cs); mi.add_child(sb)
func _load(inf:Dictionary,b:PackedByteArray,part:int,exposure:float)->void:
	var phys_only := OS.get_environment("PHYS_ONLY")!=""        # 보행 검사용: 화면에 그리는 모형은 빼고 충돌면만(메모리와 시간을 아낌)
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
		if x.has("planar"): mats[k]+=[int(x.planar),float(x.get("blur_px",0.06)),float(x.get("bump",0.03 if int(x.planar)==1 else 0.0))]
	var zn = inf.get("zone"); var zrec := {}
	if zn!=null: zrec={inf=inf,zone=zn,nodes=[],floors=[],ceils=[],poly=PackedVector2Array(inf.outline.map(func(v): return Vector2(v[0],v[1])))}; zone_parts.append(zrec)
	var nm:String = zn.name if zn!=null else ("plaza" if part==0 else info.parts[part-1]); var spl:Dictionary=lift_info.get("split",{}).get(nm,{}); var jr:bool=nm in lift_info.get("jr",[]); var si := -1
	for s in inf.surfaces:
		si+=1
		if phys_only: tri_total+=int(s.i[1])/12; continue
		var a := []; a.resize(Mesh.ARRAY_MAX)
		a[Mesh.ARRAY_VERTEX]=cut.call(s.v).to_vector3_array(); a[Mesh.ARRAY_NORMAL]=cut.call(s.nm).to_vector3_array()
		a[Mesh.ARRAY_TEX_UV]=cut.call(s.uv).to_vector2_array(); a[Mesh.ARRAY_TEX_UV2]=cut.call(s.uv2).to_vector2_array()
		var cb:PackedByteArray=cut.call(s.c); var cc:=PackedColorArray(); cc.resize(int(s.n))
		for k in int(s.n): cc[k]=Color8(cb[k*4],cb[k*4+1],cb[k*4+2])
		if s.name=="kglasst" and not lift_info.is_empty():      # 이 셰이더를 쓰지 않는 유리는 여기서 옮긴다
			var gv:PackedVector3Array=a[Mesh.ARRAY_VERTEX]; for k in gv.size(): gv[k]=lifted(gv[k],jr)
			a[Mesh.ARRAY_VERTEX]=gv
		a[Mesh.ARRAY_COLOR]=cc; a[Mesh.ARRAY_INDEX]=cut.call(s.i).to_int32_array(); tri_total+=a[Mesh.ARRAY_INDEX].size()/3
		if spl.has(str(si)): _split(a,spl[str(si)])
		var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
		var d:Array=mats[s.name]; var mt := ShaderMaterial.new(); mt.shader=sh
		if d[0]!="" and not cache.has(d[0]): cache[d[0]]=_tex(d[0])
		mt.set_shader_parameter("albedo_tex",cache[d[0]] if d[0]!="" else white)
		mt.set_shader_parameter("lightmap",lm); mt.set_shader_parameter("env_tex",env_tex); mt.set_shader_parameter("exposure",exposure); mt.set_shader_parameter("base_y",PART_Y[part] if zn==null else float(zn.floor)); mt.set_shader_parameter("env_o",PART_O[part] if zn==null else Vector3(zn.env[0]+120.0,zn.env[2],-(zn.env[1]-200.0)))
		var lt:Array=look.get("tint",{}).get(s.name,[1,1,1])
		mt.set_shader_parameter("tint",Vector3(d[1].r*lt[0],d[1].g*lt[1],d[1].b*lt[2]))
		_set_look(mt,s.name)
		if lift_tex!=null:
			var kn := PackedFloat32Array(lift_info.knots); kn.resize(32)
			mt.set_shader_parameter("lift_tex",lift_tex2 if jr else lift_tex); mt.set_shader_parameter("lift_k",kn); mt.set_shader_parameter("lift_n",lift_info.knots.size()); mt.set_shader_parameter("lift_box",Vector4(lift_info.x0,lift_info.y0,lift_info.nx,lift_info.ny))
		if d.size()>2: mt.set_shader_parameter("emission",d[2])
		if d.size()>3:
			mt.set_shader_parameter("gloss",d[3]); mt.set_shader_parameter("f0",d[4]); mt.set_shader_parameter("env_blur",float(d[5]))
		if d.size()>6:
			mt.set_shader_parameter("planar",d[6]); mt.set_shader_parameter("mirror_tex",mirrors[d[6]-1][0].get_texture()); mt.set_shader_parameter("blur_px",d[7]); mt.set_shader_parameter("bump",d[8])
			mt.set_shader_parameter("panel_origin",Vector2(-119.991+120.0,-(200.857-200.0)))
			if zn!=null: mt.set_shader_parameter("planar",0); (zrec.floors if d[6]==1 else zrec.ceils).append([mt,s.name])
			elif d[6]==1: floor_mats["%s|%d"%[s.name,part]]=mt
			else: ceil_mats["%s|%d"%[s.name,part]]=mt
			if d[6]==1: mt.set_shader_parameter("normal_tex",_cached(d[0]+"_n",true))
		var mi := MeshInstance3D.new(); mi.name=s.name; mi.mesh=m; mi.material_override=mt; mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.extra_cull_margin=2.0      # 셰이더가 옮기는 만큼 여유
		if s.name=="kglasst":                              # 난간의 초록빛 유리: 비치는 재질
			var gm := StandardMaterial3D.new(); gm.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA; gm.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED; gm.albedo_color=Color(0.50,0.70,0.66,0.30); mi.material_override=gm
		var pl:int = d[6] if d.size()>6 else 0
		var ly := L_FLOOR if s.name in FLOORS or pl==1 else (L_CEIL if s.name in CEILS or pl==2 else L_MAIN)
		mi.layers = ly << (PART_SHIFT*(part if zn==null else 4)); add_child(mi)      # 따로 만든 구역: 들어가 있을 때만 3번 묶음, 평소에는 4번 묶음
		if zn!=null: zrec.nodes.append([mi,ly])
	for r in inf.get("raised",[]):
		if r.slope: continue
		var pg := PackedVector2Array(); for v in r.poly: pg.append(Vector2(v[0],v[1]))
		if zn==null: (part_raised if part==1 else raised).append([float(r.z),pg])
	var body := StaticBody3D.new(); var cs := CollisionShape3D.new(); var sp := ConcavePolygonShape3D.new(); sp.backface_collision=true
	var cf:PackedVector3Array=cut.call(inf.collision).to_vector3_array()
	if spl.has("collision"): cf=_split_faces(cf,spl["collision"])
	if not lift_info.is_empty(): for k in cf.size(): cf[k]=lifted(cf[k],jr)
	sp.set_faces(cf); cs.shape=sp; body.add_child(cs); add_child(body)
func _set_look(mt:ShaderMaterial,mat:String)->void:
	var xz := PackedVector4Array(); var yy := PackedVector4Array(); var gg := PackedVector3Array()
	for z in look.get("zones",[]):                     # 상자는 지도 좌표(JR신주쿠역 원점, 북쪽이 +)로 적혀 있다
		var b:Array=z.box; var g:Array=z.gain
		xz.append(Vector4(b[0]+120.0,b[1]+120.0,200.0-b[3],200.0-b[2])); yy.append(Vector4(b[4],b[5],z.feather,z.contrast)); gg.append(Vector3(log(g[0]),log(g[1]),log(g[2])))
	var n := xz.size(); assert(n<=72)
	if n>0:
		xz.resize(72); yy.resize(72); gg.resize(72)
		mt.set_shader_parameter("look_xz",xz); mt.set_shader_parameter("look_y",yy); mt.set_shader_parameter("look_gain",gg)
	mt.set_shader_parameter("look_n",n); mt.set_shader_parameter("look_pivot",float(look.get("pivot",2.5)))
	mt.set_shader_parameter("emission_scale",float(look.get("emission",{}).get(mat,1.0)))
static func make_env()->Environment:
	var e := Environment.new(); e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.9,0.95,1.0)
	e.tonemap_mode=Environment.TONE_MAPPER_REINHARDT; e.tonemap_white=4.0; e.glow_enabled=true; e.glow_intensity=0.4; e.glow_bloom=0.03; e.glow_hdr_threshold=1.3
	return e
## 따로 만든 구역 안에 있으면 그 구역의 바닥과 천장 높이로 거울을 맞춘다. 재질의 level/ceil이 여러 높이면 발밑 높이와 같은 것만 비친다
func _zone_mirrors(cam:Camera3D)->bool:
	var g := unlifted(cam.global_position); var hit := -1; var fz := 0.0
	for i in zone_parts.size():
		var z:Dictionary=zone_parts[i]; var lo:float=z.zone.floor
		if not Geometry2D.is_point_in_polygon(Vector2(g.x,g.z),z.poly): continue
		for h in z.zone.get("levels",[lo]): if g.y>h+0.3 and g.y<h+float(z.zone.get("height",4.0)) and (hit!=i or absf(g.y-1.6-h)<absf(g.y-1.6-fz)): hit=i; fz=h      # 높이가 조금씩 다른 바닥이 이어지면 눈높이에서 1.6m 아래에 가까운 것
	if hit!=zone_now:
		for i in zone_parts.size():
			for n in zone_parts[i].nodes: n[0].layers=n[1]<<(PART_SHIFT*(3 if i==hit else 4))
			for m in zone_parts[i].floors+zone_parts[i].ceils: m[0].set_shader_parameter("planar",0)
		zone_now=hit; floor_z=99.0
	if hit<0: return false
	var z:Dictionary=zone_parts[hit]; var ch:float=fz+float(z.zone.ceil)
	var lv:Dictionary=z.zone.get("mat_level",{}); var cl:Dictionary=z.zone.get("ceil_of",{})      # mat_level: 바닥 재질의 높이, ceil_of: 바닥 높이별 천장 높이(글자)
	for k in cl: if is_equal_approx(float(k),fz): ch=float(cl[k])
	for m in z.floors: m[0].set_shader_parameter("planar",1 if is_equal_approx(float(lv.get(m[1],z.zone.floor)),fz) else 0)
	for m in z.ceils: m[0].set_shader_parameter("planar",2 if is_equal_approx(float(lv.get(m[1],ch)),ch) else 0)
	for i in 2:
		mirrors[i][1].cull_mask = L_FLAG | ((L_MAIN | (L_CEIL if i==0 else L_FLOOR))<<(PART_SHIFT*3)); _aim(mirrors[i][1],cam,fz if i==0 else ch)
	return true
func _aim(c:Camera3D,cam:Camera3D,h:float)->void:
	h+=lift(Vector3(cam.global_position.x,h,cam.global_position.z))      # 카메라 밑의 실제 바닥 높이. 통로의 기울기(100m에 0.4m)는 무시한다
	var t := cam.global_transform; var f := func(v:Vector3): return Vector3(v.x,-v.y,v.z)
	var o := t.origin; o.y=2.0*h-o.y
	c.global_transform=Transform3D(Basis(-f.call(t.basis.x),f.call(t.basis.y),f.call(t.basis.z)),o)
	c.fov=cam.fov; c.keep_aspect=cam.keep_aspect; c.near=cam.near; c.far=cam.far
func update_mirrors(cam:Camera3D)->void:
	if _zone_mirrors(cam): return
	var cy := unlifted(cam.global_position).y
	var fz := 0.0                                      # 카메라가 선 바닥 높이에서 반사하고, 다른 높이의 바닥은 주변 그림으로 반사
	for r in raised: if Geometry2D.is_point_in_polygon(Vector2(cam.global_position.x,cam.global_position.z),r[1]): fz=r[0]
	var part := 0                                      # 승강장은 콩코스 바로 아래라 눈높이로 구별
	if cy<-0.6: for r in part_raised: if Geometry2D.is_point_in_polygon(Vector2(cam.global_position.x,cam.global_position.z),r[1]): fz=r[0]; part=1
	for i in 2:
		var lay:int = L_MAIN | (L_CEIL if i==0 else L_FLOOR)
		mirrors[i][1].cull_mask = L_FLAG | (lay<<PART_SHIFT if part==1 else lay|(lay<<(PART_SHIFT*2)))     # 같은 높이의 구역은 함께 비친다
	var ck := 0.6 if fz>0.5 and cam.global_position.z>93.0 else minf(fz,0.0)      # 어느 천장에 거울을 쓸지
	if fz!=floor_z or ck!=ceil_key:
		floor_z=fz; ceil_key=ck
		for k in floor_mats: floor_mats[k].set_shader_parameter("planar",1 if is_equal_approx(LEVEL.get(k.get_slice("|",0),0.0),fz) else 0)
		for k in ceil_mats: ceil_mats[k].set_shader_parameter("planar",2 if is_equal_approx(CEIL_LEVEL.get(k.get_slice("|",0),0.0),ck) else 0)
	for i in 2:
		var h := floor_z if i==0 else ((CEIL_B2S if cam.global_position.z>156.4 else CEIL_B2) if part==1 else CEIL_LOW if floor_z<-2.0 else (CEIL_KEIO if ceil_key>0.5 else CEIL_H)); _aim(mirrors[i][1],cam,h)
