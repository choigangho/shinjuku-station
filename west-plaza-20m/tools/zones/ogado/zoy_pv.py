# 종류를 늘린 소품(props/npz/pv_*)을 골목에 놓는 도구. zone.py에서 exec로 읽는다(zoy_wire.py 다음)
# 같은 이름은 9m 안에 되풀이하지 않게 가장 멀리 있는 것을 고른다. 놓은 자리는 사진을 보고 어림한 추정
sys.path.insert(0,ZDIR+'/../../../props');import props as PV
PVAT={};PVN={};PVG=dict(
 tub='tub_blue tub_gray tub_white tub_dent tub_square tub_zinc tub_full tub_nest tub_brick',crate='crate_yel crate_mix crate_sake crate_side crate_umb container_blue styro_stack carton_stack crate_stack4 styro_open',
 low='crate_yel crate_side crate_sake styro_open can18 can18_ash crate_seat ladle_pail keg',can='can18 can18_ash can18_pile can18_broom',keg='keg keg_co2 keg_three',ac='ac_a ac_b ac_c ac_dead',acw='ac_wall ac_screen ac_wall2',
 stool='stool_red stool_blue stool_post stool_wood',shelf='tb_sake5 tb_mixed',meter='meter_one meter_two gas_meter box_joint box_closed',wide='meter_six gas_three box_open wire_box',pipe='pipe_drain pipe_gas pipe_ac pipe_conduit pipe_gutter',
 vent='vent_hood vent_round vent_fan vent_louver vent_grease vent_flex',wall='wire_coil wire_taps board_tin enamel_ads menu_strips plaques clock_calendar extinguisher_wall board_cork board_case pipe_siamese lamp_box',
 table='tb_beer_set tb_tokkuri tb_condiment tb_ashtray tb_menu tb_ramen tb_condiment tb_tokkuri tb_ice tb_ashtray',sign='sign_chalk_a sign_chalk_crate sign_easel sign_price sign_tachi sign_lit_beer sign_lit_motsu sign_lit_navy sign_dead sign_wood_lit sign_round sign_arrow sign_takeout',
 nobori='sign_nobori_a sign_nobori_b sign_nobori_c',junk='umbrella_stand plants_poor news_bundle shichirin cone_dent mop_bucket carton_flat handcart jar_willow stool_stack chair_plastic chair_fold ladder_lean recycle_pair',
 lan='lantern_red_long lantern_red_barrel lantern_white lantern_white_ball lantern_yellow lantern_yellow_long lantern_orange lantern_fest lantern_torn lantern_faded lantern_plain_red lantern_plain_wht')
PVG={k:['pv_'+q for q in v.split()] for k,v in PVG.items()}
PVG['tub']+=['st_tub_open','st_tub_overflow','st_tub_nested','st_tub_square','st_tub_bagged']                         # 새로 만든 물통 더미
def pick(kind,p,wmax=9.,dmax=9.,hmax=9.):
    """그 자리에 들어가고, 같은 것이 가장 멀리 있는 소품"""
    best=None
    for j,n in enumerate(PVG[kind] if isinstance(kind,str) and kind in PVG else [kind] if isinstance(kind,str) else kind):
        I=PV.INFO[n];w,d,h=[I['max'][q]-I['min'][q] for q in range(3)]
        if w>wmax or d>dmax or h>hmax:continue
        s=min([np.hypot(p[0]-q[0],p[1]-q[1]) for q in PVAT.get(n,[])]+[30.])+.6*sin(p[0]*7+p[1]*13+j*5)-.4*len(PVAT.get(n,[]))
        if best is None or s>best[0]:best=(s,n)
    return best and best[1]
def pv(L,kind,rot=0.,wmax=9.,dmax=9.,hmax=9.,block=False,back=False,solid=False):
    """L의 원점에 정면이 L.Y를 보게 놓는다. back이면 원점이 벽 쪽 끝"""
    o=np.asarray(L.O,float);n=kind if isinstance(kind,str) and kind.startswith('pv_') else pick(kind,o,wmax,dmax,hmax)
    if n is None:return None
    y=np.asarray(L.Y,float);y=y/np.hypot(y[0],y[1])
    if back:o=o+y*np.r_[1,1,0]*(PV.INFO[n]['max'][1]+.015)
    PV.place(B,n,o[0],o[1],PV.facing(y[0],y[1])+rot,o[2],collide=False);PVAT.setdefault(n,[]).append(o[:2]);PVN[n]=PVN.get(n,0)+1
    if block:obs(Point(o[:2]).buffer(min(.42,max(PV.INFO[n]['max'][0],.2)),quad_segs=2))
    return n
def pvw(n):return PV.INFO[n]['max'][0]-PV.INFO[n]['min'][0]
