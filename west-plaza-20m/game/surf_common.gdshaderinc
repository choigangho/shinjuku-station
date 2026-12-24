// surface.gdshader, surf_decal.gdshader, surf_trim.gdshader가 함께 쓰는 부분
// 구역별 빛 맞춤(look.json): 상자마다 빛의 배율(색 포함)과 명암 폭
const int LOOK_MAX = 72;
uniform int look_n = 0;
uniform vec4 look_xz[LOOK_MAX];     // 상자의 x0, x1, z0, z1
uniform vec4 look_y[LOOK_MAX];      // 높이 y0, y1, 경계가 섞이는 폭(m), 명암 폭
uniform vec3 look_gain[LOOK_MAX];   // 빛 배율의 로그
uniform float look_pivot = 2.5;     // 명암을 줄일 때 그대로 두는 밝기
// 높이 맞춤표(data/lift.bin): 지은 높이로 만든 점을 실제 높이로 옮긴다. world.gd의 lift와 같은 셈
const int LIFT_MAX = 32;
uniform sampler2DArray lift_tex : filter_linear, repeat_disable;
uniform int lift_n = 0;
uniform float lift_k[LIFT_MAX];     // 지은 높이의 마디
uniform vec4 lift_box;              // 지도 좌표의 x0, y0와 칸 수
float lift(vec3 p){
	if(lift_n<2 || p.y<=lift_k[0] || p.y>=lift_k[lift_n-1]) return 0.0;
	int k=0; for(int i=1;i<lift_n-1;i++) if(p.y>=lift_k[i]) k=i;
	vec2 uv=(clamp(vec2(p.x-120.0,200.0-p.z)-lift_box.xy,vec2(0.0),lift_box.zw-1.0)+0.5)/lift_box.zw;
	return mix(textureLod(lift_tex,vec3(uv,float(k)),0.0).r,textureLod(lift_tex,vec3(uv,float(k+1)),0.0).r,(p.y-lift_k[k])/(lift_k[k+1]-lift_k[k]));
}
// Compatibility 렌더러는 색 텍스처를 선형으로 바꾸지 않고 넘기고, 출력도 sRGB 값으로 받는다(4.8에서 확인). 빛 계산은 선형으로 해야 해서 직접 바꾼다
vec3 to_lin(vec3 c){ return mix(c/12.92,pow((c+0.055)/1.055,vec3(2.4)),step(0.04045,c)); }
vec3 to_srgb(vec3 c){ return mix(c*12.92,1.055*pow(max(c,vec3(1e-6)),vec3(1.0/2.4))-0.055,step(0.0031308,c)); }
float hash(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
// xyz 빛 배율의 로그, w 명암 폭
vec4 look(vec3 p){
	vec4 a=vec4(0.0); float sw=1e-5;
	for(int i=0;i<look_n;i++){
		vec2 c=max(vec2(look_xz[i].x,look_xz[i].z)-p.xz,p.xz-vec2(look_xz[i].y,look_xz[i].w));
		float d=max(max(c.x,c.y),max(look_y[i].x-p.y,p.y-look_y[i].y)*6.0);     // 상자 밖으로 나간 거리(높이는 6배로 엄하게)
		float w=1.0-smoothstep(-0.5,0.5,d/look_y[i].z); w=w*w+1e-4*exp(-max(d,0.0)*0.2);   // 어느 상자에도 없으면 가까운 상자를 따른다
		a+=w*vec4(look_gain[i],look_y[i].w); sw+=w;
	}
	return look_n>0 ? a/sw : vec4(0.0,0.0,0.0,1.0);
}
// 표면 묶음의 세기(project.godot의 shader_globals, SurfaceKit.set_fx): x 재질의 결과 얼룩, y 안개, z 데칼, w 먼지. 0이면 끔
global uniform vec4 surf_fx;
uniform vec2 fog = vec2(0.0,6.0);     // 1m마다의 짙기, 시작 거리(m)
// 안개 색은 그 방향의 주변 그림을 흐리게 본 것: 구역마다 조명 색을 저절로 따른다
vec3 fogged(vec3 c,vec3 p,vec3 cam,sampler2D env,vec3 g){
	vec3 d=p-cam; float l=length(d); float f=1.0-exp(-max(l-fog.y,0.0)*fog.x*surf_fx.y);
	if(f<0.002) return c;
	d/=l; return mix(c,textureLod(env,vec2(atan(d.x,-d.z)/TAU,0.5-asin(clamp(d.y*0.5,-1.0,1.0))/PI),6.0).rgb*g,f);
}
