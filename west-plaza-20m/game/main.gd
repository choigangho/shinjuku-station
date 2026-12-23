extends Node3D
var world := PlazaWorld.new()
var player := PlazaPlayer.new()
func _ready()->void:
	add_child(world); world.setup(Vector2i(960,540))
	var w := WorldEnvironment.new(); w.environment=PlazaWorld.make_env(); add_child(w)
	add_child(player); player.position=world.lifted(Vector3(1.6,0,5.0))+Vector3(0,0.05,0); player.cam.current=true; process_priority=100
func _process(_d:float)->void: world.update_mirrors(player.cam)
