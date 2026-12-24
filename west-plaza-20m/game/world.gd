class_name PlazaWorld
extends Node3D
## 구역을 메시·충돌·재질로 바꾸고, 카메라 둘레에서 보이는 구역만 올려 두며(스트리밍), 바닥과 천장의 평면 반사 카메라를 관리한다.
## 충돌면은 켤 때 모두 올린다. 그리는 모형, 라이트맵, 텍스처는 구역마다 다른 스레드에서 읽어 올리고, 멀어지면 내린다(tools/stream.py가 만든 stream/ 자료).
const CELL := 24.0         # 모형을 자르는 칸 한 변(m). tools/stream.py의 CELL과 같아야 한다
const KEEP := 20.0         # 필요 없어진 뒤에도 이만큼(초) 남겨 둔다
const JUMP := 12.0         # 카메라가 한 번에 이만큼 움직이면(순간 이동) 다 올릴 때까지 기다린다
const LOADERS := 4         # 한꺼번에 읽는 구역 수
const ATTACH_MS := 3.0     # 한 화면에서 구역을 붙이는 데 쓰는 시간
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
var mir_gain := {}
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
enum {OFF,READING,READY,ON}
var units := {}           # 구역 이름 -> {name, inf, part, zone, state, node, data ...}
var order := []           # 읽은 순서의 구역
var pvs := {}             # 자리 칸 -> [[구역 번호, 보이는 광선 수], ...]
var pvs_units := []
var pvs_occ := {}            # 구역마다 가림 벽의 [점 수, 세모 수]
var pvs_new := []
var pvs_cell := Vector3.ONE
var draw_cells := {}      # 자리 칸 -> 그릴 칸 번호들
var cell_ids := []        # 번호 -> [구역 이름, 칸]
var cell_known := {}
var shown := {}
var shown_at = null
var draw_all := true
var phys_only := false
var soft := false          # 그래픽카드 없이 그리는 중인가
var expo := 1.0
var relief := {}      # 재질 이름 -> (요철 세기, 물기)
var mats := {}
var shader:Shader
var white:Texture2D
var props                 # prop_inst.gd가 있으면
var kit                   # surface_kit.gd가 있으면
var kit_tex := []         # 표면 묶음이 함께 쓰는 그림: 걷다가 처음 쓸 때 멈칫하지 않게 켤 때 올려 둔다
var lock := Mutex.new()
var busy := {}            # 다른 스레드가 읽고 있는 일 번호 -> 구역
var tick := -1e9
var cam_was := Vector3(1e9,0,0)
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
## 텍스처 하나. 압축본(stream/tex)이 있으면 그것을, 없으면 원본 png를 읽는다. 쓰는 재질이 모두 사라지면 저절로 내려간다. 아무 스레드에서나 불러도 된다
func tex(n:String,data:=false)->Texture2D:
	lock.lock(); var w:WeakRef=cache.get(n); var t:Texture2D=w.get_ref() if w!=null else null; lock.unlock()
	if t!=null: return t
	t=_packed("res://stream/tex/%s.bct"%n)
	if t==null:
		var im := Image.load_from_file(ProjectSettings.globalize_path("res://tex/%s.png"%n)); im.generate_mipmaps(data); t=ImageTexture.create_from_image(im)
	lock.lock(); cache[n]=weakref(t); lock.unlock(); return t
func _packed(p:String)->Texture2D:                        # tools/pack.gd가 만든 압축 그림
	var f := FileAccess.open(p,FileAccess.READ) if FileAccess.file_exists(p) else null
	if f==null: return null
	var w := f.get_32(); var h := f.get_32(); var fm := f.get_32(); var mip := f.get_32(); f.seek(24)
	var im := Image.create_from_data(w,h,mip>0,fm,f.get_buffer(f.get_length()-24))
	if soft: im.decompress()                              # 그래픽카드 없이(소프트웨어로) 그릴 때는 압축된 그림을 읽는 것이 몇 배 느려 풀어서 쓴다
	return ImageTexture.create_from_image(im)
func _bytes(n:String)->PackedByteArray:
	return FileAccess.get_file_as_bytes("res://data/%s.bin"%n) if FileAccess.file_exists("res://data/%s.bin"%n) \
		else FileAccess.get_file_as_bytes("res://data/%s.bin.gz"%n).decompress_dynamic(-1,FileAccess.COMPRESSION_GZIP)   # 저장소에는 줄인 파일만 있음
func setup(size:Vector2i,exposure:=1.28)->void:
	var only := OS.get_environment("ZONE_ONLY")          # 시험용: 따로 만든 구역 하나만 불러오기
	phys_only=OS.get_environment("PHYS_ONLY")!=""        # 보행 검사용: 화면에 그리는 모형은 빼고 충돌면만(메모리와 시간을 아낌)
	info = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%(only if only!="" else "plaza")))
	if FileAccess.file_exists("res://data/look.json"): look=JSON.parse_string(FileAccess.get_file_as_string("res://data/look.json"))
	soft=RenderingServer.get_video_adapter_name().contains("llvmpipe") or RenderingServer.get_video_adapter_name().contains("SwiftShader"); if OS.has_environment("SOFT"): soft=OS.get_environment("SOFT")=="1"
	_load_lift()
	expo=exposure*float(look.get("exposure",1.0)); shader=load("res://surface.gdshader")
	white=ImageTexture.create_from_image(Image.create_from_data(1,1,false,Image.FORMAT_RGB8,PackedByteArray([255,255,255])))
	mats=MAT.duplicate(); var extra:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/mats.json"))
	for k in extra:
		var x:Dictionary=extra[k]; mats[k]=[x.tex,Color(x.tint[0],x.tint[1],x.tint[2]),x.emission,x.gloss,x.f0,x.env_blur]
		if x.has("nmap"): relief[k]=Vector2(float(x.nmap),float(x.get("wet",0.0)))      # 그림의 요철(<그림>_n.png: R·G 기울기, B 광택)과 바닥에 고인 물기
		if x.has("planar"): mats[k]+=[int(x.planar),float(x.get("blur_px",0.06)),float(x.get("bump",0.03 if int(x.planar)==1 else 0.0))]
		if x.has("mir"): mir_gain[k]=float(x.mir)            # 거울에 비칠 때만 더 밝게: 화면에서는 하얗게 잘리는 등의 진짜 세기
	for i in 2:
		var vp := SubViewport.new(); vp.size=size/2; vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS; vp.msaa_3d=Viewport.MSAA_DISABLED
		vp.world_3d=get_viewport().find_world_3d(); vp.use_occlusion_culling=false; add_child(vp)      # 거울 카메라는 바닥 밑에 있어 가림 벽을 쓰면 다 가려진다
		var c := Camera3D.new(); vp.add_child(c)
		c.cull_mask = L_FLAG | L_MAIN | (L_CEIL if i==0 else L_FLOOR)
		var e := Environment.new(); e.background_mode=Environment.BG_COLOR; e.background_color=Color.BLACK; e.tonemap_mode=Environment.TONE_MAPPER_LINEAR; c.environment=e
		# 거울 그림을 작게 줄여 미리 흐린 것. 바닥과 천장의 넓은 번짐은 이것을 몇 번만 읽어도 알갱이가 보이지 않는다
		var sv := SubViewport.new(); sv.size=Vector2i(maxi(size.x/6,64),maxi(size.y/6,64)); sv.render_target_update_mode=SubViewport.UPDATE_ALWAYS; sv.disable_3d=true; add_child(sv)
		var cr := ColorRect.new(); cr.size=Vector2(sv.size); var sm := ShaderMaterial.new(); sm.shader=load("res://mirror_blur.gdshader"); sm.set_shader_parameter("src",vp.get_texture()); cr.material=sm; sv.add_child(cr)
		mirrors.append([vp,c,sv])
	get_viewport().use_occlusion_culling=OS.get_environment("OCCLUSION")!="0" and OS.get_environment("STREAM")!="all"
	RenderingServer.viewport_set_occlusion_rays_per_thread(1024); RenderingServer.viewport_set_occlusion_culling_build_quality(RenderingServer.VIEWPORT_OCCLUSION_BUILD_QUALITY_HIGH)
	if ResourceLoader.exists("res://prop_inst.gd"): props=load("res://prop_inst.gd").new(); props.setup(self,"res://stream/inst/")      # 반복 소품(tools/stream.py가 묶어 둔 것)
	if ResourceLoader.exists("res://surface_kit.gd"): kit=load("res://surface_kit.gd").new(); kit.setup(self)      # 데칼과 트림
	if kit!=null and not phys_only:
		for f in DirAccess.get_files_at("res://tex"): if f.begins_with("surf_") and f.ends_with(".png"): kit_tex.append(tex(f.get_basename(),f.ends_with("_n.png")))
	if only!="": _register(only,info,3)
	else:
		_register("plaza",info,0)
		for k in info.get("parts",[]).size():
			var pi:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%info.parts[k])); parts.append(pi); _register(info.parts[k],pi,k+1)
		for n in (JSON.parse_string(FileAccess.get_file_as_string("res://data/zones.json")) if FileAccess.file_exists("res://data/zones.json") else []):      # 따로 만들어 합친 구역들
			var zi:Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%n)); parts.append(zi); _register(n,zi,3)
	if only=="" and OS.get_environment("STREAM")!="0" and FileAccess.file_exists("res://stream/pvs.json"):
		var pv:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://stream/pvs.json")); pvs_units=pv.units; var old := []; for i in pv.units.size(): var u=units.get(pv.units[i]); if u==null or u.head.is_empty() or u.head.stamp[0]!=pv.stamps[i]: old.append(pv.units[i])      # 표를 만든 뒤에 바뀐 구역: 늘 올리고 늘 그린다
		pvs_new=order.filter(func(u): return u.name in old or not (u.name in pv.units)); pvs_cell=Vector3(pv.cell[0],pv.cell[1],pv.cell[2]); cell_ids=pv.ck.map(func(k): return [pv.units[int(k[0])],Vector4i(int(k[1]),int(k[2]),int(k[3]),int(k[4]))])
		for k in cell_ids: if not (k[0] in old): cell_known[k]=true
		for n in pv.get("occ",{}): if not (n in old): pvs_occ[n]=pv.occ[n]
		for k in pv.cells:
			var q:PackedStringArray=k.split(","); var v := Vector3i(int(q[0]),int(q[1]),int(q[2])); pvs[v]=pv.cells[k]; draw_cells[v]=pv.draw[k]
	if only=="" and FileAccess.file_exists("res://data/temp_walls.json"):          # 아직 없는 구역으로 트인 곳을 막는 가림막. 그 구역을 합칠 때 줄을 지운다
		for w in JSON.parse_string(FileAccess.get_file_as_string("res://data/temp_walls.json")): _temp_wall(w)
	if pvs.is_empty() and not phys_only: _want_all(); _load_now()                # 보이는 구역 표가 없으면 예전처럼 모두 올려 둔다
func _temp_wall(w:Dictionary)->void:                          # a, b: 지도 좌표 두 점, z: [바닥, 위끝]
	var p := Vector3(w.a[0]+120.0,w.z[0],200.0-w.a[1]); var q := Vector3(w.b[0]+120.0,w.z[0],200.0-w.b[1]); var d := q-p; var h:float=w.z[1]-w.z[0]
	var mi := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size=Vector3(d.length()+0.1,h,0.06); mi.mesh=bm; mi.layers=L_MAIN<<(PART_SHIFT*4)      # 거울에는 비치지 않는다
	var m := StandardMaterial3D.new(); m.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED; m.albedo_color=Color(0.40,0.40,0.39); mi.material_override=m; mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.transform=Transform3D(Basis(Vector3.UP,atan2(-d.z,d.x)),(p+q)/2.0+Vector3(0,h/2.0,0)); add_child(mi)
	var sb := StaticBody3D.new(); var cs := CollisionShape3D.new(); var bs := BoxShape3D.new(); bs.size=bm.size; cs.shape=bs; sb.add_child(cs); mi.add_child(sb)
## 구역을 목록에 올린다. 충돌면과 설명만 읽고, 그리는 모형은 필요할 때 읽는다
## 큰 구역은 tools/split.py가 작업 구역 여러 파일로 나눠 둔다: 머리(inf)에는 길과 외곽만 있고 units에 작업 구역 이름이 있다. 거울과 바닥 높이는 묶음이 함께 쓴다
func _register(n:String,inf:Dictionary,part:int)->void:
	if not inf.has("units"): _register_unit(n,inf,part); return
	var first:Dictionary={}
	for k in inf.units:
		var ui:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%k)); _register_unit(k,ui,part,first)
		if first.is_empty(): first=units[k]
func _register_unit(n:String,inf:Dictionary,part:int,first:={})->void:
	var u := {name=n,inf=inf,part=part,zone=inf.get("zone"),jr=n in lift_info.get("jr",[]),state=OFF,want=false,last=-1e9,node=null,rec={},head={},box=Rect2(),mats=[]}      # box: 구역의 외곽. 나눈 구역은 near가 제 몫의 자리
	if FileAccess.file_exists("res://stream/%s.json"%n) and FileAccess.file_exists("res://stream/%s.bin"%n):
		var h:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://stream/%s.json"%n)); var p := "res://data/%s.bin"%n
		if not FileAccess.file_exists(p) or (FileAccess.open(p,FileAccess.READ).get_length()==int(h.stamp[1])):
			if OS.get_environment("STREAM")!="raw": u.head=h
		else: push_warning("%s: stream/ 자료가 낡아 원본을 읽습니다. tools/stream.py를 돌리세요"%n)
	for s in inf.surfaces: tri_total+=int(s.i[1])/12
	var o := PackedVector2Array(inf.outline.map(func(v): return Vector2(v[0],v[1]))); u.box=Rect2(o[0],Vector2.ZERO)
	for v in o: u.box=u.box.expand(v)
	u.near=u.box; if inf.has("box"): u.near=Rect2(inf.box[0],inf.box[1],inf.box[2]-inf.box[0],inf.box[3]-inf.box[1])
	if u.zone!=null:
		if first.is_empty(): u.rec={inf=inf,zone=u.zone,nodes=[],floors=[],ceils=[],poly=o,box=u.box}; zone_parts.append(u.rec)
		else: u.rec=first.rec
	for r in (inf.get("raised",[]) if first.is_empty() else []):
		if r.slope or u.zone!=null: continue
		(part_raised if part==1 else raised).append([float(r.z),PackedVector2Array(r.poly.map(func(v): return Vector2(v[0],v[1])))])
	var cf:PackedVector3Array
	if u.head.is_empty():
		var b := _bytes(n); cf=b.slice(int(inf.collision[0]),int(inf.collision[0])+int(inf.collision[1])).to_vector3_array(); var spl:Dictionary=lift_info.get("split",{}).get(n,{})
		if spl.has("collision"): cf=_split_faces(cf,spl["collision"])
		if not lift_info.is_empty(): for k in cf.size(): cf[k]=lifted(cf[k],u.jr)
	else: cf=_part(FileAccess.open("res://stream/%s.bin"%n,FileAccess.READ),u.head.collision).to_vector3_array()
	var body := StaticBody3D.new(); var cs := CollisionShape3D.new(); var sp := ConcavePolygonShape3D.new(); sp.backface_collision=true
	sp.set_faces(cf); cs.shape=sp; body.add_child(cs); add_child(body)
	units[n]=u; order.append(u)
static func _part(f:FileAccess,a:Array)->PackedByteArray: f.seek(int(a[0])); return f.get_buffer(int(a[1]))
## --- 읽기(다른 스레드) ---
func _read(u:Dictionary)->void:
	var d := {}; var inf:Dictionary=u.inf; var n:String=u.name; var b := PackedByteArray()
	if u.head.is_empty(): b=_bytes(n)
	var lm := _packed("res://stream/%s.lm"%n) if not u.head.is_empty() else null; var ev := _packed("res://stream/%s.env"%n) if not u.head.is_empty() else null
	if lm==null or ev==null:
		if b.is_empty(): b=_bytes(n)
		var cut := func(a): return b.slice(int(a[0]),int(a[0])+int(a[1]))
		lm=ImageTexture.create_from_image(Image.create_from_data(int(inf.lightmap.w),int(inf.lightmap.h),false,Image.FORMAT_RGBAH,cut.call(inf.lightmap.d)))
		var ei := Image.create_from_data(int(inf.env.w),int(inf.env.h),false,Image.FORMAT_RGBAH,cut.call(inf.env.d)); ei.generate_mipmaps(); ev=ImageTexture.create_from_image(ei)
	if inf.has("dirvol"):                                 # 빛의 방향 상자(tools/relight.py)
		var dv:Dictionary=inf.dirvol; var vb := FileAccess.open("res://data/%s.bin"%n,FileAccess.READ) if b.is_empty() and FileAccess.file_exists("res://data/%s.bin"%n) else null
		if b.is_empty() and vb==null: b=_bytes(n)
		var vd:PackedByteArray=_part(vb,dv.d) if vb!=null else b.slice(int(dv.d[0]),int(dv.d[0])+int(dv.d[1])); var sl:Array[Image]=[]; var sz:int=int(dv.n[0])*int(dv.n[1])*3
		for z in int(dv.n[2]): sl.append(Image.create_from_data(int(dv.n[0]),int(dv.n[1]),false,Image.FORMAT_RGB8,vd.slice(z*sz,(z+1)*sz)))
		d.dir=ImageTexture3D.new(); d.dir.create(Image.FORMAT_RGB8,int(dv.n[0]),int(dv.n[1]),int(dv.n[2]),false,sl)
	d.lm=lm; d.env=ev; d.chunks=_read_chunks(u) if not u.head.is_empty() else _read_raw(u,b); d.tex={}
	for c in d.chunks:                                    # 재질이 쓰는 텍스처도 여기서 읽어 둔다
		var m:Array=mats[c[1]]
		if m[0]!="" and not d.tex.has(m[0]): d.tex[m[0]]=tex(m[0])
		if (relief.has(c[1]) or m.size()>6 and m[6]==1) and not d.tex.has(m[0]+"_n"): d.tex[m[0]+"_n"]=tex(m[0]+"_n",true)
	var il:Array=u.head.inst.list if u.head.get("inst")!=null else inf.get("inst",[])      # 묶은 소품(stream/inst/)
	if props!=null and not il.is_empty():
		if u.head.get("inst")==null:
			if b.is_empty(): b=_bytes(n)
			d.props=props.read(inf,b,CELL)
		else: d.props=props.read({zone=inf.get("zone"),inst=il},_part(FileAccess.open("res://stream/%s.bin"%n,FileAccess.READ),u.head.inst.d),CELL)
		for e in il:
			var m:Array=mats[props.lib[int(e.mesh)].mat]; if m[0]!="" and not d.tex.has(m[0]): d.tex[m[0]]=tex(m[0])
	if kit!=null: d.kit=kit.read(n)
	lock.lock(); u.data=d; lock.unlock()
## stream/ 자료: 이미 그래픽카드가 읽는 모양이라 그대로 넘긴다. 돌려줌: [메시, 재질 이름, 배경인가]
func _read_chunks(u:Dictionary)->Array:
	var f := FileAccess.open("res://stream/%s.bin"%u.name,FileAccess.READ); var out := []; var h:Dictionary=u.head
	for c in h.chunks:
		var m := ArrayMesh.new(); var bx:Array=c.box
		m.set("_surfaces",[{format=int(h.fmt),primitive=Mesh.PRIMITIVE_TRIANGLES,vertex_data=_part(f,c.v),attribute_data=_part(f,c.a),vertex_count=int(c.n),index_data=_part(f,c.i),index_count=int(c.t)*3,aabb=AABB(Vector3(bx[0],bx[1],bx[2]),Vector3(bx[3],bx[4],bx[5])),uv_scale=Vector4.ZERO}])
		out.append([m,c.m,int(c.k[0])==1,Vector4i(int(c.k[0]),int(c.k[1]),int(c.k[2]),int(c.k[3]))])
	var oc:Array=pvs_occ.get(u.name,[0,0])
	if oc[1]>0:
		var ob := FileAccess.get_file_as_bytes("res://stream/%s.occ"%u.name); var no:int=int(oc[0])*12
		if ob.size()==no+int(oc[1])*12: u.occ=ArrayOccluder3D.new(); u.occ.set_arrays(ob.slice(0,no).to_vector3_array(),ob.slice(no).to_int32_array())
	return out
## 원본 .bin: 자르지 않고 재질마다 하나로
func _read_raw(u:Dictionary,b:PackedByteArray)->Array:
	var out := []; var si := -1; var spl:Dictionary=lift_info.get("split",{}).get(u.name,{})
	var cut := func(a): return b.slice(int(a[0]),int(a[0])+int(a[1]))
	for s in u.inf.surfaces:
		si+=1; if int(s.i[1])==0: continue
		var a := []; a.resize(Mesh.ARRAY_MAX)
		a[Mesh.ARRAY_VERTEX]=cut.call(s.v).to_vector3_array(); a[Mesh.ARRAY_NORMAL]=cut.call(s.nm).to_vector3_array()
		a[Mesh.ARRAY_TEX_UV]=cut.call(s.uv).to_vector2_array(); a[Mesh.ARRAY_TEX_UV2]=cut.call(s.uv2).to_vector2_array()
		var cb:PackedByteArray=cut.call(s.c); var cc:=PackedColorArray(); cc.resize(int(s.n))
		for k in int(s.n): cc[k]=Color8(cb[k*4],cb[k*4+1],cb[k*4+2])
		if s.name=="kglasst" and not lift_info.is_empty():      # 이 셰이더를 쓰지 않는 유리는 여기서 옮긴다
			var gv:PackedVector3Array=a[Mesh.ARRAY_VERTEX]; for k in gv.size(): gv[k]=lifted(gv[k],u.jr)
			a[Mesh.ARRAY_VERTEX]=gv
		a[Mesh.ARRAY_COLOR]=cc; a[Mesh.ARRAY_INDEX]=cut.call(s.i).to_int32_array()
		if spl.has(str(si)): _split(a,spl[str(si)])
		var m := ArrayMesh.new(); m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a); var bx := m.get_aabb(); m.custom_aabb=bx.grow(2.0)      # 셰이더가 옮기는 만큼 여유
		out.append([m,s.name,true,null])
	return out
## --- 붙이기(주 스레드) ---
## 구역 u에서 쓸 재질을 만든다. far: 먼 배경(빛 상자를 모두 본다)
func make_material(mat:String,u:Dictionary,far:=true)->ShaderMaterial:
	var d:Array=mats[mat]; var mt := ShaderMaterial.new(); mt.shader=shader; var zn=u.zone
	mt.set_shader_parameter("albedo_tex",tex(d[0]) if d[0]!="" else white)
	mt.set_shader_parameter("lightmap",u.data.lm); mt.set_shader_parameter("env_tex",u.data.env); mt.set_shader_parameter("exposure",expo); mt.set_shader_parameter("base_y",PART_Y[u.part] if zn==null else float(zn.floor)); mt.set_shader_parameter("env_o",PART_O[u.part] if zn==null else Vector3(zn.env[0]+120.0,zn.env[2],-(zn.env[1]-200.0)))
	if u.inf.env.has("o"): mt.set_shader_parameter("env_o",Vector3(u.inf.env.o[0],u.inf.env.o[1],u.inf.env.o[2]))      # 작업 구역이 제 자리에서 본 주변 그림
	if u.data.has("dir"): var dv:Dictionary=u.inf.dirvol; mt.set_shader_parameter("dir_tex",u.data.dir); mt.set_shader_parameter("dir_n",Vector3(dv.n[0],dv.n[1],dv.n[2])); mt.set_shader_parameter("dir_o",Vector4(dv.o[0],dv.o[1],dv.o[2],dv.step))
	var lt:Array=look.get("tint",{}).get(mat,[1,1,1])
	mt.set_shader_parameter("tint",Vector3(d[1].r*lt[0],d[1].g*lt[1],d[1].b*lt[2]))
	_set_look(mt,mat,u.box if far else u.near.grow(30.0),far)
	if lift_tex!=null:
		var kn := PackedFloat32Array(lift_info.knots); kn.resize(32)
		mt.set_shader_parameter("lift_tex",lift_tex2 if u.jr else lift_tex); mt.set_shader_parameter("lift_k",kn); mt.set_shader_parameter("lift_n",lift_info.knots.size()); mt.set_shader_parameter("lift_box",Vector4(lift_info.x0,lift_info.y0,lift_info.nx,lift_info.ny))
	if d.size()>2: mt.set_shader_parameter("emission",d[2])
	if mir_gain.has(mat): mt.set_shader_parameter("mir_gain",mir_gain[mat])
	if d.size()>3:
		mt.set_shader_parameter("gloss",d[3]); mt.set_shader_parameter("f0",d[4]); mt.set_shader_parameter("env_blur",float(d[5]))
	if d.size()>6:
		mt.set_shader_parameter("planar",0 if zn!=null else d[6]); mt.set_shader_parameter("mirror_tex",mirrors[d[6]-1][0].get_texture()); mt.set_shader_parameter("mirror_soft",mirrors[d[6]-1][2].get_texture()); mt.set_shader_parameter("blur_px",d[7]); mt.set_shader_parameter("bump",d[8])
		mt.set_shader_parameter("panel_origin",Vector2(-119.991+120.0,-(200.857-200.0)))
		if zn!=null: (u.rec.floors if d[6]==1 else u.rec.ceils).append([mt,mat,u.name])
		else: (floor_mats if d[6]==1 else ceil_mats)["%s|%d|%d|%s"%[mat,u.part,int(far),u.name]]=mt
		if d[6]==1: mt.set_shader_parameter("normal_tex",tex(d[0]+"_n",true))
	if relief.has(mat): mt.set_shader_parameter("normal_tex",tex(d[0]+"_n",true)); mt.set_shader_parameter("nmap",relief[mat].x); mt.set_shader_parameter("wet",relief[mat].y); mt.set_shader_parameter("gloss_n",true)
	if kit!=null: kit.apply(mt,mat,u.name)
	return mt
## 레이어를 정하고 구역 노드 밑의 칸 노드에 붙인다. k: (배경인가, 칸 x, 칸 z, 층). null이면 칸 표와 상관없이 늘 그린다
func _place(u:Dictionary,mi:GeometryInstance3D,mat:String,k=null)->void:
	var d:Array=mats[mat]; var pl:int = d[6] if d.size()>6 else 0; mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var ly := L_FLOOR if mat in FLOORS or pl==1 else (L_CEIL if mat in CEILS or pl==2 else L_MAIN)
	mi.layers = ly << (PART_SHIFT*(u.part if u.zone==null else (3 if zone_now>=0 and is_same(zone_parts[zone_now],u.rec) else 4))); cell_node(u,k).add_child(mi)      # 따로 만든 구역: 들어가 있을 때만 3번 묶음, 평소에는 4번 묶음
	if u.zone!=null: u.rec.nodes.append([mi,ly,u.name])
func cell_node(u:Dictionary,k)->Node3D:
	if k==null: return u.node
	if not u.cells.has(k): var n := Node3D.new(); u.cells[k]=n; u.node.add_child(n); n.visible=draw_all or not cell_known.has([u.name,k]) or shown.has([u.name,k])
	return u.cells[k]
## until(1/1000초)까지 붙이고, 다 붙였으면 true
func _attach(u:Dictionary,until:float)->bool:
	var d:Dictionary=u.data
	if u.node==null: u.node=Node3D.new(); u.node.name=u.name; add_child(u.node); u.cells={}; d.at=0; d.mats={}; d.tris=0
	while d.at<d.chunks.size():
		if Time.get_ticks_usec()>until*1000.0: return false
		var c:Array=d.chunks[d.at]; d.at+=1; var mt:Material; var k:String=c[1]+("|" if c[2] else "")
		if d.mats.has(k): mt=d.mats[k]
		elif c[1]=="kglasst":                             # 난간의 초록빛 유리: 비치는 재질
			mt=StandardMaterial3D.new(); mt.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA; mt.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED; mt.albedo_color=Color(0.50,0.70,0.66,0.30)
		else: mt=make_material(c[1],u,c[2])
		d.mats[k]=mt; var mi := MeshInstance3D.new(); mi.name=c[1];
		mi.mesh=c[0]; d.tris+=c[0].surface_get_array_index_len(0)/3; mi.material_override=mt; _place(u,mi,c[1],c[3])
		if c[1].begins_with("prop_pv"): mi.visibility_range_end=75.0; mi.visibility_range_end_margin=4.0      # 자잘한 소품은 75m 밖에서 그리지 않는다
	if d.has("props"):                                    # 소품 묶음과 표면 묶음은 나눠 붙일 수 없으니 한 화면에 하나씩만 한다
		for e in props.build(d.props,func(m): return make_material(m,u,false)): _place(u,e[0],e[1],e[0].get_meta("cell",null))
		d.erase("props")
		if until<INF: return false
	if kit!=null and d.has("kit"):
		kit.attach(u.name,u.node,d.kit); d.erase("kit")
		if until<INF: return false
	if u.has("occ"): var oc := OccluderInstance3D.new(); oc.occluder=u.occ; u.node.add_child(oc); u.erase("occ")
	d.chunks=[]; d.tex={}; zone_now=-2; floor_z=99.0; return true
## 구역의 가까운 모형이 쓰는 재질 하나(데칼이 높이표와 빛 상자를 베낄 때)
func kit_source(n:String)->ShaderMaterial:
	var m:Dictionary=units[n].data.get("mats",{})
	for k in m: if not k.ends_with("|") and m[k] is ShaderMaterial: return m[k]
	for k in m: if m[k] is ShaderMaterial: return m[k]
	return null
func _detach(u:Dictionary)->void:
	u.node.queue_free(); u.node=null; u.data={}; u.state=OFF
	if u.zone!=null: for t in ["nodes","floors","ceils"]: u.rec[t]=u.rec[t].filter(func(e): return e[2]!=u.name)
	else:
		for t in [floor_mats,ceil_mats]: for k in t.keys(): if k.get_slice("|",3)==u.name: t.erase(k)
## --- 무엇을 올릴지 ---
func _want_all()->void: for u in order: u.want=true
func _near(p:Vector3)->void:                              # 카메라 자리 p(실제 높이) 둘레에서 보이는 구역에 표시한다
	if OS.get_environment("STREAM")=="all": _want_all(); _show([]); return      # 견줄 때 쓰는 기준: 모두 올리고 모두 그린다
	var f := p-Vector3(0,1.6,0); var c := Vector3i((f/pvs_cell).floor()); var l:Array=[]; var best := 1e9; var near := []
	for r in [1,3,8,30]:                                    # 발밑의 칸, 없으면(표에 없는 자리) 가장 가까운 칸과 그 둘레 3m
		var found := []
		for x in range(-r,r+1): for z in range(-r,r+1): for y in range(-mini(r,6),mini(r,6)+1):
			var q := c+Vector3i(x,y,z)
			if not pvs.has(q): continue
			var g:Vector3=((Vector3(q)+Vector3(0.5,0.5,0.5))*pvs_cell-f).abs(); var d := maxf(g.x-pvs_cell.x/2,0)+maxf(g.z-pvs_cell.z/2,0)+maxf(g.y-pvs_cell.y/2,0)*3.0
			found.append([d,q]); best=minf(best,d)
		if best>(6.0 if r==1 else 1e8): continue
		for e in found: if e[0]<maxf(0.8,best+3.0 if best>0.8 else 0.0): l.append_array(pvs[e[1]]); near.append(e[1])
		break
	if best>12.0: near=[]                                   # 걸을 수 있는 자리에서 먼 시험 화면: 칸을 가리지 않는다
	for u in order: u.want=not u.name.ends_with("_far") and u.near.grow(6.0).has_point(Vector2(p.x,p.z)) and u.zone!=null and p.y>float(u.zone.floor)-3.0 and p.y<float(u.zone.floor)+8.0; u.score=0.0
	_show(near)
	for e in l: var u=units.get(pvs_units[int(e[0])]); if u!=null: u.want=true; u.score=maxf(u.score,e[1])
	for k in shown: if units[k[0]].score<1e4: units[k[0]].score+=1e4                  # 지금 자리에서 보이는 것부터
	for u in pvs_new: u.want=true
## 지금 자리에서 보일 수 있는 칸만 켠다(거울에도 똑같이 듣는다). 걸을 수 있는 자리가 아니면 모두 켠다
func _show(near:Array)->void:
	if near==shown_at: return
	shown_at=near; var now := {}; for c in near: for i in draw_cells[c]: now[cell_ids[int(i)]]=true
	var all := near.is_empty() or OS.get_environment("CELLS")=="0"
	if all or draw_all:
		for u in order:
			if u.node==null: continue
			for k in u.cells: u.cells[k].visible=all or not cell_known.has([u.name,k]) or now.has([u.name,k])
	else:
		for a in shown: if not now.has(a): _cell_on(a,false)
		for a in now: if not shown.has(a): _cell_on(a,true)
	shown=now; draw_all=all
func _cell_on(a:Array,on:bool)->void: var u:Dictionary=units[a[0]]; if u.node!=null and u.cells.has(a[1]): u.cells[a[1]].visible=on
## 카메라 둘레의 구역을 올리고 내린다. update_mirrors가 매 화면 부른다
func stream(cam:Camera3D)->void:
	if phys_only or pvs.is_empty(): return
	var p := cam.global_position; var now := Time.get_ticks_msec()/1000.0
	if p.distance_to(cam_was)>JUMP:
		_near(p); cam_was=p; tick=now
		for u in order: if u.state==ON and not u.want: _detach(u)
		_load_now()
	elif now-tick>0.25: _near(p); tick=now
	cam_was=p
	for u in order:
		if u.want: u.last=now
		elif u.state==ON and now-u.last>KEEP: _detach(u); break      # 한 화면에 하나씩
	for t in busy.keys():
		if WorkerThreadPool.is_task_completed(t): WorkerThreadPool.wait_for_task_completion(t); busy[t].state=READY; busy.erase(t)
	if busy.size()<LOADERS:
		var best = null
		for u in order: if u.want and u.state==OFF and (best==null or u.score>best.score): best=u
		if best!=null: best.state=READING; busy[WorkerThreadPool.add_task(_read.bind(best),false,"구역 "+best.name)]=best
	var until := Time.get_ticks_usec()/1000.0+ATTACH_MS
	for u in order:
		if u.state!=READY: continue
		if not _attach(u,until): break
		u.state=ON
## 필요한 구역을 모두 올릴 때까지 기다린다(처음, 순간 이동, 시험 화면)
func _load_now()->void:
	for t in busy.keys(): _wait(t,false); busy[t].state=READY; busy.erase(t)
	var l := order.filter(func(u): return u.want and u.state==OFF)
	for i in range(0,l.size(),4):
		var g := l.slice(i,i+4); _wait(WorkerThreadPool.add_group_task(func(k): _read(g[k]),g.size()),true)
		for u in g: u.state=READY
		for u in order: if u.state==READY: _attach(u,INF); u.state=ON
func _wait(id:int,group:bool)->void:
	while not (WorkerThreadPool.is_group_task_completed(id) if group else WorkerThreadPool.is_task_completed(id)): RenderingServer.force_sync(); OS.delay_msec(1)      # 다른 스레드가 만든 텍스처와 메시를 그래픽카드로 넘긴다
	if group: WorkerThreadPool.wait_for_group_task_completion(id)
	else: WorkerThreadPool.wait_for_task_completion(id)
func _exit_tree()->void:
	for t in busy.keys(): _wait(t,false)
	busy.clear()
func stats()->Dictionary:                                 # 재는 도구(tests/perf.gd)용
	var on := order.filter(func(u): return u.state==ON); var o := {units=on.size(),loaded_tris=on.reduce(func(a,u): return a+u.data.tris,0)}; var i := 0
	for v in [get_viewport(),mirrors[0][0],mirrors[1][0]]:
		var k:String=["main","floor","ceil"][i]; i+=1; var r:RID=v.get_viewport_rid()
		o[k+"_draws"]=RenderingServer.viewport_get_render_info(r,RenderingServer.VIEWPORT_RENDER_INFO_TYPE_VISIBLE,RenderingServer.VIEWPORT_RENDER_INFO_DRAW_CALLS_IN_FRAME); o[k+"_tris"]=RenderingServer.viewport_get_render_info(r,RenderingServer.VIEWPORT_RENDER_INFO_TYPE_VISIBLE,RenderingServer.VIEWPORT_RENDER_INFO_PRIMITIVES_IN_FRAME)
		if i>1 and v.render_target_update_mode==SubViewport.UPDATE_DISABLED: o[k+"_draws"]=0; o[k+"_tris"]=0
	return o
func _set_look(mt:ShaderMaterial,mat:String,box:=Rect2(-1e4,-1e4,2e4,2e4),all:=true)->void:      # box: 이 재질이 쓰이는 자리(Godot x, z). 가까운 빛 상자만 셰이더에 넘긴다
	var l := []
	for z in look.get("zones",[]):                     # 상자는 지도 좌표(JR신주쿠역 원점, 북쪽이 +)로 적혀 있다
		var b:Array=z.box; var r := Rect2(b[0]+120.0,200.0-b[3],b[1]-b[0],b[3]-b[2])
		l.append([Vector2(maxf(maxf(r.position.x-box.end.x,box.position.x-r.end.x),0.0),maxf(maxf(r.position.y-box.end.y,box.position.y-r.end.y),0.0)).length(),z])
	l.sort_custom(func(a,b): return a[0]<b[0])
	var xz := PackedVector4Array(); var yy := PackedVector4Array(); var gg := PackedVector3Array()
	for e in l:
		if xz.size()>=72 or (not all and xz.size()>=4 and e[0]>40.0): break
		var b:Array=e[1].box; var g:Array=e[1].gain
		xz.append(Vector4(b[0]+120.0,b[1]+120.0,200.0-b[3],200.0-b[2])); yy.append(Vector4(b[4],b[5],e[1].feather,e[1].contrast)); gg.append(Vector3(log(g[0]),log(g[1]),log(g[2])))
	var n := xz.size()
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
		if not z.box.has_point(Vector2(g.x,g.z)) or not Geometry2D.is_point_in_polygon(Vector2(g.x,g.z),z.poly): continue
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
	var on := [false,false]
	for m in z.floors: var q := is_equal_approx(float(lv.get(m[1],z.zone.floor)),fz); m[0].set_shader_parameter("planar",1 if q else 0); on[0]=on[0] or q
	for m in z.ceils: var q := is_equal_approx(float(lv.get(m[1],ch)),ch); m[0].set_shader_parameter("planar",2 if q else 0); on[1]=on[1] or q
	_mirror_on(on[0],on[1])
	for i in 2:
		mirrors[i][1].cull_mask = L_FLAG | ((L_MAIN | (L_CEIL if i==0 else L_FLOOR))<<(PART_SHIFT*3)); _aim(mirrors[i][1],cam,fz if i==0 else ch)
	return true
func _aim(c:Camera3D,cam:Camera3D,h:float)->void:
	h+=lift(Vector3(cam.global_position.x,h,cam.global_position.z))      # 카메라 밑의 실제 바닥 높이. 통로의 기울기(100m에 0.4m)는 무시한다
	var t := cam.global_transform; var f := func(v:Vector3): return Vector3(v.x,-v.y,v.z)
	var o := t.origin; o.y=2.0*h-o.y
	c.global_transform=Transform3D(Basis(-f.call(t.basis.x),f.call(t.basis.y),f.call(t.basis.z)),o)
	c.fov=cam.fov; c.keep_aspect=cam.keep_aspect; c.near=cam.near; c.far=cam.far
func _mirror_on(floor_on:bool,ceil_on:bool)->void:       # 비칠 재질이 없는 거울은 그리지 않는다
	for i in 2: for j in [0,2]: mirrors[i][j].render_target_update_mode=SubViewport.UPDATE_ALWAYS if (floor_on if i==0 else ceil_on) else SubViewport.UPDATE_DISABLED
func update_mirrors(cam:Camera3D)->void:
	stream(cam)
	if kit!=null: kit.tick(cam)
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
	_mirror_on(not floor_mats.is_empty(),not ceil_mats.is_empty())
	for i in 2:
		var h := floor_z if i==0 else ((CEIL_B2S if cam.global_position.z>156.4 else CEIL_B2) if part==1 else CEIL_LOW if floor_z<-2.0 else (CEIL_KEIO if ceil_key>0.5 else CEIL_H)); _aim(mirrors[i][1],cam,h)
