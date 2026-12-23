"""7~16번선 승강장 남쪽의 재질. 새 그림은 없고 7~16번선 구역(jrp)과 5·6번선 구역(jrs)의 그림을 함께 쓴다"""
import json,os
D=os.path.dirname(os.path.abspath(__file__));M=json.load(open(D+'/../jrt/mats.json'));P=json.load(open(D+'/../jrp/mats.json'));Q=json.load(open(D+'/../jrs/mats.json'))
N={k.replace('zr_','zw_'):v for k,v in M.items() if k not in('zr_oldr','zr_peach','zr_plate','zr_hat','zr_hat2')}
c=lambda t,a,m='zp_white':{**P[m],'tint':t,'albedo':a}
N['zw_at3']=Q['zq_at3'];N['zw_lit3']=Q['zq_lit3'];N['zw_step']=P['zp_step'];N['zw_corr2']=P['zp_corr2']
N['zw_road']=c([.44,.38,.27],[.16,.12,.065]);N['zw_iron']=c([.40,.35,.25],[.135,.10,.055])      # 도로 밑의 누런 갈색 철판과 보(사진의 색감, 눈대중)
N['zw_cream']=c([.76,.72,.60],[.53,.47,.32]);N['zw_box']=c([.60,.56,.44],[.32,.275,.165]);N['zw_panel']=c([.72,.69,.61],[.47,.43,.33])
N['zw_greyw']=c([.72,.73,.75],[.50,.51,.53]);N['zw_teal']=c([.20,.52,.45],[.03,.23,.17]);N['zw_louv2']=c([.56,.57,.60],[.27,.28,.32],'zp_ceil')
json.dump(N,open(D+'/mats.json','w'),indent=0)
