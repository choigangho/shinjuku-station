shader_type canvas_item;
render_mode unshaded, blend_disabled;
// 거울 그림(제곱근으로 담은 빛)을 풀어서 흐린 뒤 다시 담는다
uniform sampler2D src : filter_linear, repeat_disable;
void fragment(){
	vec2 p=SCREEN_PIXEL_SIZE; vec3 r=vec3(0.0); float s=0.0;
	for(int y=-7;y<=7;y++) for(int x=-6;x<=6;x++){
		vec2 o=vec2(float(x),float(y))*1.15; float g=exp(-dot(o,o)*0.045); vec3 m=texture(src,UV+o*p).rgb; r+=g*m*m; s+=g;
	}
	COLOR=vec4(sqrt(r/s),1.0);
}
