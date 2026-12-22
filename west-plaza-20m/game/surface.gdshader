shader_type spatial;
render_mode unshaded, cull_back;
// 구운 빛(라이트맵·정점색) + 평면 반사 + 주변 그림 반사
uniform sampler2D albedo_tex : source_color, repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D normal_tex : hint_default_black, repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D lightmap : filter_linear, repeat_disable;
uniform sampler2D env_tex : filter_linear_mipmap, repeat_enable;
uniform sampler2D mirror_tex : source_color, filter_linear, repeat_disable;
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
varying vec3 wp; varying vec3 wn; varying vec4 vc;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=NORMAL; vc=COLOR; }
float hash(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
void fragment(){
	vec4 t=texture(albedo_tex,UV);
	vec3 alb=t.rgb*tint;
	vec3 irr = UV2.x<-0.5 ? vc.rgb*vc.rgb*16.0 : textureLod(lightmap,UV2,0.0).rgb;
	if(emission>0.0) irr*=0.2;   // 빛나는 판은 주변 빛에 바래지 않게
	vec3 col=alb*irr/PI + t.rgb*tint*emission;
	vec3 V=normalize(CAMERA_POSITION_WORLD-wp);
	vec3 N=normalize(wn);
	bool mir=(CAMERA_VISIBLE_LAYERS & uint(1<<9))!=0u;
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
				r+=g*textureLod(mirror_tex,uv+vec2(b*0.35,a)*blur_px,0.0).rgb; s+=g;
			}
			r*=8.0/s;
		} else {
			vec3 R=reflect(-V,N);
			// 천장·바닥 높이로 시차 보정
			float hh=clamp(wp.y-base_y,0.02,2.85); float d = R.y>0.0 ? (2.9-hh)/max(R.y,1e-3) : hh/max(-R.y,1e-3);
			d=min(d,9.0); vec3 q=wp+R*d-env_o; if(base_y<-1.0) q=R;
			q=normalize(q);
			r=textureLod(env_tex,vec2(atan(q.x,-q.z)/TAU,0.5-asin(clamp(q.y,-1.0,1.0))/PI),env_blur).rgb;
		}
		col+=r*fr*gloss;
	}
	ALBEDO = mir ? col*0.125 : col*exposure;
}
