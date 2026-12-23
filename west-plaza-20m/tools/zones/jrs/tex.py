"""JR 5·6번선 승강장의 그림과 재질. 나머지 그림은 9~16번선 구역(tools/zones/jrp)의 z_jrp_*.png를 함께 쓴다"""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../..')
import importlib.util as iu
_t=iu.spec_from_file_location('texbase',os.path.dirname(os.path.abspath(__file__))+'/../../tex.py');tb=iu.module_from_spec(_t);sys.modules['texbase']=tb;_t.loader.exec_module(tb)
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from zq_atlas import A3,W3,H3
O,bold,text=tb.O,tb.bold,tb.text
def atlas():
    im=Image.new('RGB',(W3,H3),(200,200,200));d=ImageDraw.Draw(im)
    def bg(k,c):
        a=A3[k];x,y,w,h=round(a[0]*W3),round(a[1]*H3),round((a[2]-a[0])*W3),round((a[3]-a[1])*H3);d.rectangle([x,y,x+w-1,y+h-1],fill=c);return x,y,w,h
    K=(25,25,28);GN=(0,150,90);YB=(250,205,40)
    x,y,w,h=bg('sta5',(248,248,246));bold(d,(x+w/2+40,y+120),'新 宿',170,K,'mm',4);text(d,(x+w/2+40,y+222),'しんじゅく',44,K,'mm');d.rectangle([x,y+250,x+w,y+304],fill=GN);d.rectangle([x+w/2-10,y+250,x+w/2+74,y+304],fill=(230,110,30));bold(d,(x+60,y+277),'しぶや',40,'white','lm',2);bold(d,(x+w-60,y+277),'いけぶくろ',40,'white','rm',2);text(d,(x+w/2+40,y+345),'Shinjuku',46,K,'mm');text(d,(x+60,y+345),'Shibuya',38,K,'lm');text(d,(x+w-60,y+345),'Ikebukuro',38,K,'rm')
    d.rounded_rectangle([x+w/2-330,y+60,x+w/2-200,y+190],18,outline=GN,width=10);bold(d,(x+w/2-265,y+100),'JS',52,K,'mm',2);bold(d,(x+w/2-265,y+152),'20',52,K,'mm',2)
    x,y,w,h=bg('hira5',(248,248,246));d.rectangle([x,y,x+w,y+70],fill=(230,80,40))
    for i,c in enumerate('しんじゅく'):bold(d,(x+w/2,y+135+i*92),c,82 if c!='ゅ' else 62,K,'mm',3)
    d.rounded_rectangle([x+30,y+580,x+w-30,y+675],12,outline=GN,width=7);bold(d,(x+w/2,y+628),'JS20',34,K,'mm',1)
    x,y,w,h=bg('o56',(24,26,30));bold(d,(x+60,y+h/2),'5',120,'white','mm',4);bold(d,(x+w-60,y+h/2),'6',120,'white','mm',4);bold(d,(x+150,y+48),'特急  成田空港・日光・鬼怒川温泉 方面',54,'white','lm',2);text(d,(x+150,y+112),'Ltd. Express  for Narita Airport / Nikko / Kinugawa-Onsen',36,'white')if 0 else text(d,(x+150,y+112),'Ltd. Express  for Narita Airport / Nikko / Kinugawa-Onsen',36,'white','lm')
    x,y,w,h=bg('wc',(40,42,46));bold(d,(x+w/2,y+70),'お手洗い',84,'white','mm',3);text(d,(x+w/2,y+155),'Toilets',56,'white','mm')
    x,y,w,h=bg('wait',(60,64,66));bold(d,(x+w/2,y+70),'待合室',84,'white','mm',3);text(d,(x+w/2,y+155),'Waiting Room',56,'white','mm')
    x,y,w,h=bg('off5',(236,236,232));bold(d,(x+w/2,y+h/2),'立入禁止',60,(170,30,30),'mm',2)
    x,y,w,h=bg('south',YB);bold(d,(x+60,y+h/2),'↑',110,K,'mm',3);bold(d,(x+150,y+50),'新南改札・甲州街道改札',62,K,'lm',2);text(d,(x+150,y+115),'New South Gate / Koshu-kaido Gate',44,K,'lm')
    x,y,w,h=bg('bump',YB)
    for i in range(-1,4):d.polygon([(x+max(0,i*90),y+(-min(0,i*90) if i<0 else 0)),(x+max(0,i*90+45),y),(x,y+max(0,i*90+45)),(x,y+max(0,i*90))],fill=K) if i>=0 else None
    im.save(O+'z_jrs_atlas.png')
if __name__=='__main__':
    D=os.path.dirname(os.path.abspath(__file__));M=json.load(open(D+'/../jrp/mats.json'));q=lambda k,f:{**M[k],**f}
    use=['zp_perf','zp_tac','zp_tile','zp_mark','zp_red','zp_conc','zp_dark','zp_block','zp_ballast','zp_rail','zp_rust','zp_sleep','zp_ceil','zp_corr2','zp_white','zp_steel','zp_slate','zp_beam','zp_ymark','zp_glow','zp_shut','zp_wall','zp_at','zp_at2','zp_lit','zp_lit2','zp_green','zp_blue','zp_bench','zp_bronze','zp_sky','zp_bldg','zp_louv','zp_tarp','zp_orange','zp_pink']
    N={k:M[k] for k in use};s=lambda v:json.loads(json.dumps(v).replace('z_jrp_atlas"','z_jrs_atlas"'));N['zq_at3']=s(M['zp_at']);N['zq_lit3']=s(M['zp_lit'])
    N={k.replace('zp_','zq_'):v for k,v in N.items()};v=lambda t,a:{**M['zp_white'],'tint':t,'albedo':a};N['zq_vault']=v([.70,.70,.69],[.42,.42,.41]);N['zq_deck']=v([.40,.385,.34],[.13,.12,.095]);N['zq_beam'].update(tint=[.46,.42,.33],albedo=[.18,.147,.09]);N['zq_blue'].update(tint=[.40,.52,.72],albedo=[.13,.23,.45]);N['zq_slate'].update(tint=[.36,.375,.42],albedo=[.107,.116,.148]);json.dump(N,open(D+'/mats.json','w'),indent=0);atlas()
