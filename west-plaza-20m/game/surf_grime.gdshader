shader_type spatial;
render_mode unshaded, cull_disabled, blend_mix, depth_draw_never, world_vertex_coords;
// 벽과 바닥이 만나는 곳의 때: 띠 모양 면. UV.x 띠를 따라간 거리(m), UV.y 만나는 선 0 -> 바깥 1, COLOR.a 짙기
#include "res://surf_common.gdshaderinc"
uniform sampler2D macro_tex : repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D env_tex : filter_linear_mipmap, repeat_enable;
uniform float exposure = 1.0;
varying vec3 wp; varying vec3 col; varying vec3 lg;
void vertex(){
	vec4 k=look(VERTEX); lg=exp(k.xyz); vec3 i=COLOR.rgb*COLOR.rgb*16.0; col=vec3(0.055,0.048,0.040)*i*lg*pow(max(dot(i,vec3(0.2126,0.7152,0.0722)),0.02)/look_pivot,k.w-1.0)/PI;
	VERTEX.y+=lift(VERTEX); vec3 v=CAMERA_POSITION_WORLD-VERTEX; float l=length(v); VERTEX+=v/l*min(0.002+0.0012*l,l*0.5); wp=VERTEX;
}
void fragment(){
	float n=texture(macro_tex,vec2(UV.x*0.21,UV.y*0.05+0.3)).a*0.7+texture(macro_tex,vec2(UV.x*0.9,UV.y*0.22)).r*0.9;
	float a=pow(max(1.0-UV.y,0.0),2.2)*(0.35+n)*COLOR.a;
	vec3 c=col; if(fog.x>0.0 && surf_fx.y>0.0) c=fogged(c,wp,CAMERA_POSITION_WORLD,env_tex,lg);
	ALBEDO=to_srgb(c*exposure); ALPHA=clamp(a*surf_fx.z,0.0,0.8)*(1.0-smoothstep(32.0,44.0,length(wp-CAMERA_POSITION_WORLD)));
}
