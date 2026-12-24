shader_type spatial;
render_mode unshaded, cull_disabled, blend_add, depth_draw_never, skip_vertex_transform;
// 떠다니는 먼지. 자리는 난수와 시간으로만 정하고, 카메라가 움직여도 세상에 붙어 있게 상자 안에서 되풀이한다
global uniform vec4 surf_fx;
uniform float light = 0.22;
const float BOX = 8.0;
varying float a;
void vertex(){
	vec4 r=INSTANCE_CUSTOM; vec3 c=CAMERA_POSITION_WORLD; float t=TIME*0.035;
	vec3 p=r.xyz*BOX+vec3(sin(t*3.0+r.w*40.0)*0.25+t*(r.w-0.5),-t*(0.3+r.x)+sin(t*5.0+r.y*30.0)*0.08,cos(t*2.6+r.z*37.0)*0.25);
	p=c+mod(p-c,BOX)-BOX*0.5; vec3 q=(VIEW_MATRIX*vec4(p,1.0)).xyz; float d=length(q);
	float s=mix(0.0012,0.0034,r.w*r.w); VERTEX=q+vec3(VERTEX.x,VERTEX.z,0.0)*2.0*max(s,d*0.0009);      // 멀면 한 점보다 작아지지 않게 하고 그만큼 흐리게
	a=smoothstep(0.35,1.0,d)*(1.0-smoothstep(BOX*0.32,BOX*0.5,d))*min(1.0,s/(d*0.0009))*(0.4+0.6*fract(r.w*7.3));
}
void fragment(){ float r=length(UV-0.5)*2.0; ALBEDO=vec3(1.0,0.96,0.9)*light*3.0*a*surf_fx.w*smoothstep(1.0,0.1,r); }
