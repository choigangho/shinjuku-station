extends SceneTree
## stream.py가 부른다. 텍스처를 BC7(노멀맵은 BC5)로, 구역의 라이트맵과 주변 그림을 BC6H로 압축해 stream/에 둔다. 이미 있고 원본이 그대로면 건너뛴다.
## 파일 형식: [너비, 높이, Godot 이미지 형식, 밉맵 수(0이면 없음), 원본 크기, 원본 지문] 각 4바이트 뒤에 자료
var fails := 0
func _initialize()->void:
	var a := OS.get_cmdline_user_args(); var t := Time.get_ticks_msec()
	if "tex" in a:
		var L:Array[String]=[]; for f in DirAccess.get_files_at("res://tex"): if f.ends_with(".png"): L.append(f.get_basename())
		_run(L,_tex)
	if "lm" in a:
		var L:Array[String]=["plaza"]; L.append_array(JSON.parse_string(FileAccess.get_file_as_string("res://data/plaza.json")).parts)
		if FileAccess.file_exists("res://data/zones.json"): L.append_array(JSON.parse_string(FileAccess.get_file_as_string("res://data/zones.json")))
		var U:Array[String]=[]                              # tools/split.py가 나눈 구역은 작업 구역마다
		for n in L: var j:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%n)); U.append_array(j.get("units",[n]))
		for n in U: _light(n)                              # 압축기가 스스로 여러 스레드를 쓴다
	print("압축 ",(Time.get_ticks_msec()-t)/1000," s, 실패 ",fails); quit(1 if fails else 0)
func _run(L:Array[String],f:Callable)->void: for n in L: f.call(n)
func _have(p:String,z:int,h:int)->bool:
	var f := FileAccess.open(p,FileAccess.READ)
	if f==null or f.get_length()<24: return false
	f.seek(16); return f.get_32()==z and f.get_32()==h
func _save(p:String,im:Image,z:int,h:int)->void:
	var f := FileAccess.open(p+".tmp",FileAccess.WRITE)
	for v in [im.get_width(),im.get_height(),im.get_format(),im.get_mipmap_count(),z,h]: f.store_32(v)
	f.store_buffer(im.get_data()); f.close(); DirAccess.rename_absolute(ProjectSettings.globalize_path(p+".tmp"),ProjectSettings.globalize_path(p))
func _tex(n:String)->void:
	var src := FileAccess.get_file_as_bytes("res://tex/%s.png"%n); var h := hash(src); var p := "res://stream/tex/%s.bct"%n
	if _have(p,src.size(),h): return
	var im := Image.new(); im.load_png_from_buffer(src); var nm := n.ends_with("_n")
	if im.get_width()%4 or im.get_height()%4: im.resize((im.get_width()+3)/4*4,(im.get_height()+3)/4*4,Image.INTERPOLATE_LANCZOS)      # 압축은 4칸 단위
	im.generate_mipmaps(nm)
	if im.compress(Image.COMPRESS_S3TC if nm else Image.COMPRESS_BPTC,Image.COMPRESS_SOURCE_NORMAL if nm else Image.COMPRESS_SOURCE_GENERIC)!=OK or not im.is_compressed(): fails+=1; push_error("압축 실패 "+n); return
	_save(p,im,src.size(),h)
func _light(n:String)->void:
	var inf:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/%s.json"%n)); var f := FileAccess.open("res://data/%s.bin"%n,FileAccess.READ)
	for k in [["lightmap",".lm"],["env",".env"]]:
		var e:Dictionary=inf[k[0]]; f.seek(int(e.d[0])); var b := f.get_buffer(int(e.d[1])); var h := hash(b); var p:String="res://stream/"+n+k[1]
		if _have(p,b.size(),h): continue
		var im := Image.create_from_data(int(e.w),int(e.h),false,Image.FORMAT_RGBAH,b)
		if k[0]=="env": im.generate_mipmaps()
		if im.compress(Image.COMPRESS_BPTC)!=OK or not im.is_compressed(): fails+=1; push_error("압축 실패 "+p); continue
		_save(p,im,b.size(),h)
