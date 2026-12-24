shader_type spatial;
render_mode unshaded, cull_back;
// 구운 빛(라이트맵·정점색) + 평면 반사 + 주변 그림 반사
uniform sampler2D albedo_tex : repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D normal_tex : hint_default_black, repeat_enable, filter_linear_mipmap_anisotropic;
uniform sampler2D lightmap : filter_linear, repeat_disable;
uniform sampler2D env_tex : filter_linear_mipmap, repeat_enable;
uniform sampler2D mirror_tex : filter_linear, repeat_disable;
uniform sampler2D mirror_soft : filter_linear, repeat_disable;     // 작게 줄여 미리 흐린 거울 그림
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
uniform float emission_scale = 1.0;
uniform float mir_gain = 1.0;   // 빛나는 판이 거울에 비칠 때의 배수
#include "res://surf_common.gdshaderinc"
// 표면 묶음(surface_kit.gd가 surface.json을 보고 채운다). surf가 0이면 아무것도 하지 않는다
uniform int surf = 0;
uniform sampler2D detail_tex : repeat_enable, filter_linear_mipmap_anisotropic;    // RG 기울기, B 색 변화, A 광택 변화
uniform sampler2D macro_tex : repeat_enable, filter_linear_mipmap_anisotropic;     // R 뭉게 얼룩, G 흘러내린 자국, B 긁힘, A 옅은 먼지
uniform vec4 s_det = vec4(0.0);     // 1m마다 되풀이 수, 기울기, 색, 광택
uniform vec4 s_mac = vec4(0.0);     // 얼룩, 흘러내림, 긁힘, 그림의 밝기로 만든 요철
uniform float nmap = 0.0;           // 0보다 크면 normal_tex를 UV로 쓰는 요철로 본다(트림 시트)
uniform float wet = 0.0;            // 바닥의 젖은 자리. 얼룩 그림으로 자리마다 다르게 정한다
uniform bool gloss_n = false;       // normal_tex의 B를 광택으로
// 빛의 방향 상자(tools/relight.py): 칸마다 빛이 주로 오는 쪽. 길이 0이면 사방에서 고르게, 1이면 한쪽에서만. dir_n.x가 0이면 쓰지 않는다
uniform sampler3D dir_tex : filter_linear, repeat_disable;
uniform vec4 dir_o = vec4(0.0,0.0,0.0,1.0);      // 상자의 시작(지은 자리), 한 칸(m)
uniform vec3 dir_n = vec3(0.0);
uniform bool gloss_a = false;       // albedo_tex의 A를 광택으로
// 반복 소품(MultiMesh): 정점색 대신 inst_light에서 구운 빛을 읽는다
// prop_inst.gd가 이 파일 맨 앞에 #define INST를 넣어 따로 엮으므로, 인스턴스가 아닌 면에는 부담이 없다
#ifdef INST
const int INST_W = 2048;
uniform sampler2D inst_light : filter_nearest, repeat_disable;
#endif
varying vec3 wp; varying vec3 wo; varying vec3 wn; varying vec4 vc;      // wp 옮긴 자리, wo 지은 자리(빛 상자와 주변 그림은 지은 자리로 본다)
void vertex(){
	wo=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; float l=lift(wo); VERTEX.y+=l; wp=wo+vec3(0.0,l,0.0); wn=mat3(MODEL_MATRIX)*NORMAL; vc=COLOR;
#ifdef INST
	int k=int(INSTANCE_CUSTOM.y+0.5)*INST_W+int(INSTANCE_CUSTOM.x+0.5)+VERTEX_ID; vc=vec4(texelFetch(inst_light,ivec2(k%INST_W,k/INST_W),0).rgb,1.0);
	POSITION=PROJECTION_MATRIX*(VIEW_MATRIX*vec4(wp,1.0));      // 깊이를 먼저 그리는 단계와 같은 값이 나오게 직접 쓴다(엔진에 맡기면 가까운 바닥에 흰 점이 생긴다)
#endif
}
float facing(vec3 n,vec4 l){ float c=dot(n,l.xyz); return (1.0-l.w)*0.5*(1.0+c)+l.w*max(c,0.0); }
void fragment(){
	vec4 t=texture(albedo_tex,UV);
	vec3 alb=to_lin(t.rgb*tint);
	vec3 V=normalize(CAMERA_POSITION_WORLD-wp);
	vec3 Ng=normalize(wn); vec3 N=Ng; float gl=gloss; float lit=1.0;
	bool mir=(CAMERA_VISIBLE_LAYERS & uint(1<<19))!=0u;
	if(gloss_a) gl*=t.a;
	if(gloss_n) gl*=texture(normal_tex,UV).b;
	if(surf>0 && !mir && surf_fx.x>0.0){
		vec3 an=abs(Ng); vec3 T,B; vec2 q;
		if(an.y>0.7){ q=wo.xz; T=vec3(1.0,0.0,0.0); B=vec3(0.0,0.0,1.0); }
		else if(an.x>an.z*1.01){ q=vec2(wo.z,-wo.y); T=vec3(0.0,0.0,1.0); B=vec3(0.0,-1.0,0.0); }
		else { q=vec2(wo.x,-wo.y); T=vec3(1.0,0.0,0.0); B=vec3(0.0,-1.0,0.0); }
		float k=surf_fx.x;
		vec4 d=texture(detail_tex,q*s_det.x)*2.0-1.0;
		vec4 m=texture(macro_tex,q*0.137); vec4 m2=texture(macro_tex,q*0.61+vec2(0.37,0.11));      // 7.3m와 1.6m마다 되풀이
		float bl=s_mac.x*(m.r*0.75+m2.r*0.45+m.a*0.5); float st=an.y<0.5 ? s_mac.y*(m.g*0.8+m2.g*0.4) : 0.0; float sc=s_mac.z*(m2.b+m.b*0.5);
		float dirt=k*(bl+st+sc);
		alb*=(1.0+d.b*s_det.z*k)*(1.0-dirt+k*(s_mac.x*0.393+(an.y<0.5 ? s_mac.y*0.097 : 0.0)));      // 평균만큼 되돌려 구역의 밝기는 그대로
		alb=mix(alb,dot(alb,vec3(0.33))*vec3(1.04,1.0,0.93),min(dirt*0.6,0.5));
		N-=(T*d.x+B*d.y)*s_det.y*k*0.8;
		if(s_mac.w>0.0 || nmap>0.0){
			// 그림 좌표의 방향을 화면 기울기에서 구한다
			vec3 px=dFdx(wo),py=dFdy(wo); vec2 ux=dFdx(UV),uy=dFdy(UV); vec3 cx=cross(py,Ng),cy=cross(Ng,px);
			vec3 tu=cx*ux.x+cy*uy.x,tv=cx*ux.y+cy*uy.y; float im=1.0/sqrt(max(max(dot(tu,tu),dot(tv,tv)),1e-12));
			vec2 g;
			if(nmap>0.0) g=(texture(normal_tex,UV).xy*2.0-1.0)*nmap;
			else { vec2 e=1.5/vec2(textureSize(albedo_tex,0)); const vec3 w=vec3(0.3,0.6,0.1); float h=dot(t.rgb,w); g=(vec2(dot(texture(albedo_tex,UV+vec2(e.x,0.0)).rgb,w),dot(texture(albedo_tex,UV+vec2(0.0,e.y)).rgb,w))-h)*s_mac.w*2.2; }
			if(wet>0.0 && an.y>0.7){      // 물이 고인 자리: 요철이 묻히고, 어둡고 매끈해진다
				float w=smoothstep(1.0-wet,1.0-wet+0.16,texture(macro_tex,wo.xz*0.083+vec2(0.21,0.67)).r*0.55+texture(macro_tex,wo.xz*0.31).r*0.45+(1.0-length(g))*0.04);
				g*=1.0-0.7*w; alb*=1.0-0.45*w; gl=mix(gl,1.0,w*0.85);
			}
			gl*=clamp(1.5-length(g)*1.8,0.0,1.0);      // 가파른 홈은 하늘을 비추지 않는다
			N-=(tu*g.x+tv*g.y)*im*k;
		}
		N=normalize(N);
		lit=clamp(1.0+dot(N-Ng,vec3(0.45,0.72,0.35))*0.85,0.35,1.7);      // 구운 빛에는 방향이 없어서, 위쪽 비스듬한 데서 온다고 보고 요철의 밝고 어두운 면을 만든다
		gl=clamp(gl*(1.0+d.a*s_det.w*k*0.8)*(1.0-min(dirt*(planar>0 ? 0.55 : 2.2),0.8)),0.0,1.0);
	}
	vec4 ld=vec4(0.0,1.0,0.0,-1.0);
	if(dir_n.x>0.0 && !mir){
		vec3 dq=((wo+Ng*0.3-dir_o.xyz)/dir_o.w+0.5)/dir_n;
		if(all(greaterThan(dq,vec3(0.0))) && all(lessThan(dq,vec3(1.0)))){
			vec3 dv=textureLod(dir_tex,dq,0.0).rgb*2.0-1.0; float dl=length(dv); ld=vec4(dv/max(dl,1e-3),clamp(dl*1.25,0.0,1.0));
			lit=clamp((facing(N,ld)+0.12)/(facing(Ng,ld)+0.12),0.3,2.4);      // 구운 빛은 평평한 면의 밝기다. 기운 만큼 실제 빛 쪽으로 밝거나 어둡게
		}
	}
	vec3 irr = UV2.x<-0.5 ? vc.rgb*vc.rgb*16.0 : textureLod(lightmap,UV2,0.0).rgb;
	vec4 lk=look(wo); vec3 lg=exp(lk.xyz);
	irr*=lit*lg*pow(max(dot(irr,vec3(0.2126,0.7152,0.0722)),0.02)/look_pivot,lk.w-1.0);
	if(emission>0.0) irr*=0.2;   // 빛나는 판은 주변 빛에 바래지 않게
	vec3 col=alb*irr/PI + alb*emission*emission_scale*(mir ? mir_gain : 1.0);
	if(ld.w>0.0 && gl>0.0){      // 빛이 오는 쪽의 번들거림
		vec3 h=normalize(ld.xyz+V); float sp=mix(12.0,220.0,clamp(gl,0.0,1.0)*clamp(1.0-(env_blur-1.0)/5.0,0.1,1.0));
		col+=irr*ld.w*(sp+8.0)/(8.0*PI)*pow(max(dot(N,h),0.0),sp)*(f0+(1.0-f0)*pow(1.0-clamp(dot(h,V),0.0,1.0),5.0))*gl;
	}
	if(gloss>0.0 && !mir){
		float nv=clamp(max(dot(N,V),0.55*dot(Ng,V)),0.0,1.0);
		float fr=f0+(1.0-f0)*(planar>0 ? pow(1.0-nv,3.4)*0.72 : pow(1.0-nv,5.0)*0.75);   // 바닥·천장은 거칠어서 비스듬한 반사가 넓게 퍼짐
		if(nmap>0.0) fr=mix(f0,fr,gl*gl);      // 거친 면은 비스듬히 봐도 번들거리지 않는다
		vec3 r;
		if(planar>0){
			vec2 uv=vec2(1.0-SCREEN_UV.x,SCREEN_UV.y);
			vec2 w=vec2(0.0);
			if(planar==2){ // 판마다 조금씩 다른 기울기
				vec2 id=floor((wp.xz-panel_origin)/0.75+0.5);
				w=(vec2(hash(id),hash(id+7.3))-0.5)*vec2(0.012,0.02);
			} else if(bump>0.0){ w=(texture(normal_tex,UV).xy-0.5)*bump*vec2(-1.0,1.0); }
			w+=(N-Ng).xz*0.05*vec2(-1.0,1.0);
			uv+=w;
			float ig=fract(52.9829189*fract(dot(FRAGCOORD.xy,vec2(0.06711056,0.00583715)))); float j=0.0; ig=0.5; float s=0.0; r=vec3(0.0);      // 미리 흐린 그림이라 흩뿌리지 않아도 된다
			for(int i=0;i<30;i++){
				float a=(float(i)+j)/29.0*2.0-1.0; float g=exp(-a*a*2.5); if(planar==1){ a*=abs(a)*0.6+0.4; g=1.0/(1.0+a*a*7.0); }      // 돌바닥: 가운데가 밝고 꼬리가 긴 번짐
				float b=fract(float(i)*0.618+ig*0.3)*2.0-1.0;
				vec3 mc=textureLod(mirror_soft,uv+vec2(b*(planar==1 ? 0.12 : 0.35),a)*blur_px,0.0).rgb; r+=g*mc*mc; s+=g;
			}
			r*=8.0/s; if(planar==1) gl*=clamp(0.35+dot(t.rgb,vec3(0.3,0.6,0.1))*1.15,0.3,1.15);      // 줄눈과 검은 알갱이는 덜 비친다
			if(planar==2 && bump>0.0){      // 칠한 금속판: 흐린 비침 위에 또렷한 비침을 bump만큼 섞는다(천장에 바짝 붙은 간판이 겹쳐 보이는 것)
				vec3 sh=vec3(0.0); for(int i=0;i<4;i++){ vec3 mc=textureLod(mirror_tex,uv+vec2(float(i&1)-0.5,(float(i)+j)/3.0-0.5)*0.006,0.0).rgb; sh+=mc*mc; }
				r=mix(r,sh*2.0,bump);
			}
		} else {
			vec3 R=reflect(-V,normalize(mix(Ng,N,clamp((env_blur-1.0)/3.0,0.06,1.0))));      // 매끈한 면일수록 비친 모양이 덜 일렁이게
			if(nmap>0.0) R-=Ng*min(dot(R,Ng)-0.03,0.0);      // 요철 때문에 면 안쪽을 비추지 않게(처마 밑에 하늘이 희끗하게 비치던 것)
			// 천장·바닥 높이로 시차 보정
			float hh=clamp(wo.y-base_y,0.02,2.85); float d = R.y>0.0 ? (2.9-hh)/max(R.y,1e-3) : hh/max(-R.y,1e-3);
			d=min(d,9.0); vec3 q=wo+R*d-env_o; if(base_y<-1.0) q=R;
			q=normalize(q);
			r=textureLod(env_tex,vec2(atan(q.x,-q.z)/TAU,0.5-asin(clamp(q.y,-1.0,1.0))/PI),env_blur).rgb*lg;
		}
		col+=r*fr*gl;
	}
	if(fog.x>0.0 && surf_fx.y>0.0) col=fogged(col,wp,CAMERA_POSITION_WORLD,env_tex,lg);
	ALBEDO = mir ? sqrt(col*0.125) : to_srgb(col*exposure);
}
