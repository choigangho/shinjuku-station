shader_type spatial;
render_mode unshaded, cull_back;
// 구운 빛(라이트맵·정점색) + 평면 반사 + 주변 그림 반사
uniform sampler2D albedo_tex : repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D normal_tex : hint_default_black, repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D lightmap : filter_linear, repeat_disable;
uniform sampler2D env_tex : filter_linear_mipmap, repeat_enable;
uniform sampler2D mirror_tex : filter_linear, repeat_disable;
uniform vec3 tint = vec3(1.0);
uniform float emission = 0.0;
uniform float exposure = 1.0;
uniform float gloss = 0.0;      // 0 무광, 1 거울
uniform float f0 = 0.04;
uniform float env_blur = 2.0;
uniform int planar = 0;         // 1 바닥, 2 천장
uniform float blur_px = 0.02;
uniform float bump = 0.0;
uniform float base_y = 0.0;     // 구역의 바닥 높이
uniform vec3 env_o = vec3(-0.2,1.5,-0.8);   // 주변 그림을 찍은 자리
uniform vec2 panel_origin = vec2(0.0);
// 구역별 빛 맞춤(look.json): 상자마다 빛의 배율(색 포함)과 명암 폭
const int LOOK_MAX = 72;
uniform int look_n = 0;
uniform vec4 look_xz[LOOK_MAX];     // 상자의 x0, x1, z0, z1
uniform vec4 look_y[LOOK_MAX];      // 높이 y0, y1, 경계가 섞이는 폭(m), 명암 폭
uniform vec3 look_gain[LOOK_MAX];   // 빛 배율의 로그
uniform float look_pivot = 2.5;     // 명암을 줄일 때 그대로 두는 밝기
uniform float emission_scale = 1.0;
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
varying vec3 wp; varying vec3 wo; varying vec3 wn; varying vec4 vc;      // wp 옮긴 자리, wo 지은 자리(빛 상자와 주변 그림은 지은 자리로 본다)
void vertex(){ wo=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; float l=lift(wo); VERTEX.y+=l; wp=wo+vec3(0.0,l,0.0); wn=NORMAL; vc=COLOR; }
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
void fragment(){
	vec4 t=texture(albedo_tex,UV);
	vec3 alb=to_lin(t.rgb*tint);
	vec3 irr = UV2.x<-0.5 ? vc.rgb*vc.rgb*16.0 : textureLod(lightmap,UV2,0.0).rgb;
	vec4 lk=look(wo); vec3 lg=exp(lk.xyz);
	irr*=lg*pow(max(dot(irr,vec3(0.2126,0.7152,0.0722)),0.02)/look_pivot,lk.w-1.0);
	if(emission>0.0) irr*=0.2;   // 빛나는 판은 주변 빛에 바래지 않게
	vec3 col=alb*irr/PI + alb*emission*emission_scale;
	vec3 V=normalize(CAMERA_POSITION_WORLD-wp);
	vec3 N=normalize(wn);
	bool mir=(CAMERA_VISIBLE_LAYERS & uint(1<<19))!=0u;
	if(gloss>0.0 && !mir){
		float nv=clamp(dot(N,V),0.0,1.0);
		float fr=f0+(1.0-f0)*(planar>0 ? pow(1.0-nv,3.4)*0.72 : pow(1.0-nv,5.0)*0.75);   // 바닥·천장은 거칠어서 비스듬한 반사가 넓게 퍼짐
		vec3 r;
		if(planar>0){
			vec2 uv=vec2(1.0-SCREEN_UV.x,SCREEN_UV.y);
			vec2 w=vec2(0.0);
			if(planar==2){ // 판마다 조금씩 다른 기울기
				vec2 id=floor((wp.xz-panel_origin)/0.75+0.5);
				w=(vec2(hash(id),hash(id+7.3))-0.5)*vec2(0.012,0.02);
			} else if(bump>0.0){ w=(texture(normal_tex,UV).xy-0.5)*bump*vec2(-1.0,1.0); }
			uv+=w;
			float ig=fract(52.9829189*fract(dot(FRAGCOORD.xy,vec2(0.06711056,0.00583715)))); float j=ig-0.5; float s=0.0; r=vec3(0.0);
			for(int i=0;i<30;i++){
				float a=(float(i)+j)/29.0*2.0-1.0; float g=exp(-a*a*2.5);
				float b=fract(float(i)*0.618+ig)*2.0-1.0;
				vec3 mc=textureLod(mirror_tex,uv+vec2(b*0.35,a)*blur_px,0.0).rgb; r+=g*mc*mc; s+=g;
			}
			r*=8.0/s;
		} else {
			vec3 R=reflect(-V,N);
			// 천장·바닥 높이로 시차 보정
			float hh=clamp(wo.y-base_y,0.02,2.85); float d = R.y>0.0 ? (2.9-hh)/max(R.y,1e-3) : hh/max(-R.y,1e-3);
			d=min(d,9.0); vec3 q=wo+R*d-env_o; if(base_y<-1.0) q=R;
			q=normalize(q);
			r=textureLod(env_tex,vec2(atan(q.x,-q.z)/TAU,0.5-asin(clamp(q.y,-1.0,1.0))/PI),env_blur).rgb*lg;
		}
		col+=r*fr*gloss;
	}
	ALBEDO = mir ? sqrt(col*0.125) : to_srgb(col*exposure);
}
