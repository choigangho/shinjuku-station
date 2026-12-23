class_name PlazaPlayer
extends CharacterBody3D
## 1인칭 걷기. WASD/방향키, 마우스, Shift 빠르게. auto_dir이 있으면 자동 보행.
const EYE := 1.60
const R := 0.25
var cam := Camera3D.new()
var auto := false
var auto_dir := Vector3.ZERO
var bob := 0.0
func _init()->void:
	var c := CollisionShape3D.new(); var s := CapsuleShape3D.new(); s.radius=R; s.height=1.7; c.shape=s; c.position.y=0.86; add_child(c)
	cam.position.y=EYE; cam.fov=62; cam.near=0.05; cam.far=1400; cam.cull_mask=0x7FFF; add_child(cam); floor_max_angle=deg_to_rad(46); floor_snap_length=0.35
func _unhandled_input(e:InputEvent)->void:
	if auto: return
	if e is InputEventMouseButton and e.pressed: Input.mouse_mode=Input.MOUSE_MODE_CAPTURED
	if e.is_action_pressed("ui_cancel"): Input.mouse_mode=Input.MOUSE_MODE_VISIBLE
	if e is InputEventMouseMotion and Input.mouse_mode==Input.MOUSE_MODE_CAPTURED:
		rotation.y-=e.relative.x*0.0022; cam.rotation.x=clampf(cam.rotation.x-e.relative.y*0.0022,-1.4,1.4)
func _physics_process(dt:float)->void:
	var d := auto_dir
	if not auto:
		var k := func(a,b): return float(Input.is_physical_key_pressed(a) or Input.is_physical_key_pressed(b))
		d=(transform.basis*Vector3(k.call(KEY_D,KEY_RIGHT)-k.call(KEY_A,KEY_LEFT),0,k.call(KEY_S,KEY_DOWN)-k.call(KEY_W,KEY_UP))).normalized()
	var sp := 3.2 if Input.is_physical_key_pressed(KEY_SHIFT) else 1.45
	velocity.x=move_toward(velocity.x,d.x*sp,dt*7); velocity.z=move_toward(velocity.z,d.z*sp,dt*7); velocity.y=0.0 if is_on_floor() else velocity.y-9.8*dt
	move_and_slide()
	bob+=Vector2(velocity.x,velocity.z).length()*dt; cam.position.y=EYE+sin(bob*8.4)*0.012; cam.position.x=sin(bob*4.2)*0.008
