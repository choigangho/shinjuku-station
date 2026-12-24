shader_type spatial;
render_mode unshaded, cull_disabled, blend_mix, depth_draw_never, world_vertex_coords;
// 데칼. 한 장이 MultiMesh의 한 개: COLOR 그 자리의 구운 빛, INSTANCE_CUSTOM x 칸 번호(0~63), y 짙기
#include "res://surf_common.gdshaderinc"
uniform sampler2D decal_tex : repeat_disable, filter_linear_mipmap_anisotropic;
uniform sampler2D env_tex : filter_linear_mipmap, repeat_enable;
uniform float exposure = 1.0;
varying vec3 wp; varying flat vec3 irr; varying flat vec3 lg; varying flat float str;
void vertex(){
	vec3 o=MODEL_MATRIX[3].xyz; VERTEX.y+=lift(VERTEX);
	vec3 v=CAMERA_POSITION_WORLD-VERTEX; float l=length(v); VERTEX+=v/l*min(0.002+0.0012*l,l*0.5); wp=VERTEX;      // 바탕 면과 겹쳐 깜박이지 않게 카메라 쪽으로 조금 당긴다
	float c=floor(INSTANCE_CUSTOM.x+0.5); UV=(vec2(mod(c,8.0),floor(c/8.0))+mix(vec2(0.01),vec2(0.99),UV))/8.0;
	vec4 k=look(o); lg=exp(k.xyz); vec3 i=COLOR.rgb*COLOR.rgb*16.0; irr=i*lg*pow(max(dot(i,vec3(0.2126,0.7152,0.0722)),0.02)/look_pivot,k.w-1.0); str=INSTANCE_CUSTOM.y;
}
void fragment(){
	vec4 t=texture(decal_tex,UV); vec3 c=to_lin(t.rgb)*irr/PI;
	if(fog.x>0.0 && surf_fx.y>0.0) c=fogged(c,wp,CAMERA_POSITION_WORLD,env_tex,lg);
	ALBEDO=to_srgb(c*exposure); ALPHA=t.a*str*surf_fx.z*(1.0-smoothstep(32.0,44.0,length(wp-CAMERA_POSITION_WORLD)));
}
