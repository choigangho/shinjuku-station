class_name PropInst
extends RefCounted
## 반복되는 모양을 한 번만 두고 여러 자리에 그린다(tools/instance.py가 만든 inst_lib와 구역 json의 inst).
## 모양은 모든 구역이 함께 쓰고, 자리마다 다른 것은 위치·각도와 구운 빛뿐이다. 빛은 구역마다 작은 텍스처 하나에 담아 셰이더가 정점 번호로 읽는다.
## 쓰는 차례: setup() 한 번 -> 구역을 올릴 때마다 read()(일꾼 스레드) -> build()(주 스레드)
const W := 2048            # 빛 텍스처의 가로. surface.gdshader의 INST_W와 같게
static var lib := []       # [{name, mat, n, arrays, aabb, mesh}]
static var shader:Shader    # surface.gdshader에 INST를 켠 것
static var world            # 높이표(lift)를 아는 PlazaWorld. 없으면 지은 높이 그대로
static func setup(w=null,dir:="res://data/")->void:
	world=w
	lib=[]; shader=Shader.new(); shader.code="#define INST\n"+(load("res://surface.gdshader") as Shader).code; assert(shader.code.contains("#ifdef INST"))
	if not FileAccess.file_exists(dir+"inst_lib.json"): return
	var b := FileAccess.get_file_as_bytes(dir+"inst_lib.bin") if FileAccess.file_exists(dir+"inst_lib.bin") else FileAccess.get_file_as_bytes(dir+"inst_lib.bin.gz").decompress_dynamic(-1,FileAccess.COMPRESSION_GZIP)
	var cut := func(a): return b.slice(int(a[0]),int(a[0])+int(a[1]))
	for m in JSON.parse_string(FileAccess.get_file_as_string(dir+"inst_lib.json")).meshes:
		var a := []; a.resize(Mesh.ARRAY_MAX)
		a[Mesh.ARRAY_VERTEX]=cut.call(m.v).to_vector3_array(); a[Mesh.ARRAY_NORMAL]=cut.call(m.nm).to_vector3_array(); a[Mesh.ARRAY_TEX_UV]=cut.call(m.uv).to_vector2_array(); a[Mesh.ARRAY_INDEX]=cut.call(m.i).to_int32_array()
		var uv2 := PackedVector2Array(); uv2.resize(int(m.n)); uv2.fill(Vector2(-1,-1)); a[Mesh.ARRAY_TEX_UV2]=uv2      # -1: 라이트맵 대신 정점의 빛
		var me := ArrayMesh.new(); me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)      # 정점 차례를 바꾸면 빛이 어긋난다
		lib.append({name=m.name,mat=m.mat,n=int(m.n),tris=a[Mesh.ARRAY_INDEX].size()/3,mesh=me,aabb=me.get_aabb()})
## 자리 t에 놓인 상자를 높이표로 옮긴 뒤의 상자. 표가 1m 칸이라 긴 것은 2m마다 본다
static func _box(b:AABB,t:Transform3D,jr:bool)->AABB:
	if world==null: return t*b
	var n := Vector3i(ceili(b.size.x/2.0)+1,ceili(b.size.y/2.0)+1,ceili(b.size.z/2.0)+1); var out := AABB(); var first := true
	for i in n.x+1: for j in n.y+1: for k in n.z+1:
		var p:Vector3=t*(b.position+b.size*Vector3(float(i)/n.x,float(j)/n.y,float(k)/n.z)); p.y+=world.lift(p,jr)
		if first: out=AABB(p,Vector3.ZERO); first=false
		else: out=out.expand(p)
	return out
## 일꾼 스레드에서. inf: 구역 json, b: 구역 bin. cell: 칸의 한 변(PlazaWorld.CELL). 칸은 Vector3i(floor(x/cell), 층, floor(z/cell))이고 층은 zone.levels를 낮은 순으로 놓고 높이 >= 바닥-0.5인 마지막 번호. 노드와 텍스처는 만들지 않는다
static func read(inf:Dictionary,b:PackedByteArray,cell:=24.0)->Dictionary:
	var lv := []; if inf.get("zone")!=null: lv=inf.zone.get("levels",[]).duplicate(); lv.sort()
	var jr:bool=world!=null and inf.get("zone")!=null and inf.zone.name in world.lift_info.get("jr",[])
	var out := {groups=[],light=PackedByteArray(),rows=0,tris=0}
	var at := 0
	for it in inf.get("inst",[]):
		var L:Dictionary=lib[int(it.mesh)]; var n := int(it.count); var xf := b.slice(int(it.xf[0]),int(it.xf[0])+int(it.xf[1])).to_float32_array()
		var cells := {}
		for k in n:
			var p := Vector3(xf[k*4],xf[k*4+1],xf[k*4+2]); var f := 0
			for i in lv.size(): if p.y>=float(lv[i])-0.5: f=i
			var c := Vector3i(floori(p.x/cell),f,floori(p.z/cell))
			if not cells.has(c): cells[c]={mesh=int(it.mesh),cell=c,buf=PackedFloat32Array(),box=null}
			var g:Dictionary=cells[c]; var t := Transform3D(Basis(Vector3.UP,xf[k*4+3]),p); var o:int=at+k*int(L.n); var bs := t.basis
			# 뒤 네 칸은 INSTANCE_CUSTOM: x, y는 빛 텍스처의 자리(반정밀도로 줄어도 2048까지는 정확하다). z, w는 비어 있다
			g.buf.append_array([bs.x.x,bs.y.x,bs.z.x,p.x,bs.x.y,bs.y.y,bs.z.y,p.y,bs.x.z,bs.y.z,bs.z.z,p.z,o%W,o/W,0,0])
			var bx:AABB=_box(L.aabb,t,jr); g.box=bx if g.box==null else g.box.merge(bx)
		out.groups.append_array(cells.values()); out.light.append_array(b.slice(int(it.light[0]),int(it.light[0])+int(it.light[1]))); at+=n*L.n; out.tris+=n*int(L.tris)
	out.rows=(at+W-1)/W; assert(out.rows<=W); out.light.resize(out.rows*W*3)
	return out
## 주 스레드에서. mat: 재질 이름 -> ShaderMaterial. [[노드, 재질 이름, 칸], ...]
static func build(d:Dictionary,mat:Callable)->Array:
	var out := []
	if d.groups.is_empty(): return out
	var tex := ImageTexture.create_from_image(Image.create_from_data(W,d.rows,false,Image.FORMAT_RGB8,d.light)); var ms := {}
	for g in d.groups:
		var L:Dictionary=lib[g.mesh]
		if not ms.has(L.mat):
			var m:ShaderMaterial=mat.call(L.mat).duplicate(); m.shader=shader; m.set_shader_parameter("inst_light",tex); ms[L.mat]=m
		var mm := MultiMesh.new(); mm.transform_format=MultiMesh.TRANSFORM_3D; mm.use_custom_data=true; mm.mesh=L.mesh; mm.instance_count=g.buf.size()/16; mm.buffer=g.buf; mm.custom_aabb=g.box
		var mi := MultiMeshInstance3D.new(); mi.name="%s_%s"%[L.name,L.mat]; mi.multimesh=mm; mi.material_override=ms[L.mat]; mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; mi.extra_cull_margin=0.05      # 상자는 이미 옮긴 높이로 셈했다
		mi.set_meta("cell",Vector4i(0,g.cell.x,g.cell.z,g.cell.y))      # 묶음, 칸 x, 칸 z, 층: 안 보이는 칸을 끌 때 쓴다
		out.append([mi,L.mat,g.cell])
	return out
