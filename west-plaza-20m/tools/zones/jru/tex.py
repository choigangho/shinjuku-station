"""JR 1·2번선 승강장의 그림과 재질. 나머지 그림은 9~16번선 구역(tools/zones/jrp)의 z_jrp_*.png를 함께 쓴다"""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../..')
import importlib.util as iu
_t=iu.spec_from_file_location('texbase',os.path.dirname(os.path.abspath(__file__))+'/../../tex.py');tb=iu.module_from_spec(_t);sys.modules['texbase']=tb;_t.loader.exec_module(tb)
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from zv_atlas import A3,W3,H3
O,bold,text=tb.O,tb.bold,tb.text
def atlas():
    im=Image.new('RGB',(W3,H3),(200,200,200));d=ImageDraw.Draw(im)
    def bg(k,c):
        a=A3[k];x,y,w,h=round(a[0]*W3),round(a[1]*H3),round((a[2]-a[0])*W3),round((a[3]-a[1])*H3);d.rectangle([x,y,x+w-1,y+h-1],fill=c);return x,y,w,h
    K=(25,25,28);GN=(0,150,90);TL=(0,150,140);YB=(250,205,40);RD=(200,45,35)
    x,y,w,h=bg('sta5',(248,248,246));bold(d,(x+w/2+40,y+120),'新 宿',170,K,'mm',4);text(d,(x+w/2+40,y+222),'しんじゅく',44,K,'mm');d.rectangle([x,y+250,x+w,y+304],fill=TL);d.rectangle([x+w/2-10,y+250,x+w/2+74,y+304],fill=(230,110,30));bold(d,(x+60,y+277),'しぶや',40,'white','lm',2);bold(d,(x+w-60,y+277),'いけぶくろ',40,'white','rm',2);text(d,(x+w/2+40,y+345),'Shinjuku',46,K,'mm');text(d,(x+60,y+345),'Shibuya',38,K,'lm');text(d,(x+w-60,y+345),'Ikebukuro',38,K,'rm')
    d.rounded_rectangle([x+w/2-330,y+60,x+w/2-200,y+190],18,outline=TL,width=10);bold(d,(x+w/2-265,y+100),'JA',52,K,'mm',2);bold(d,(x+w/2-265,y+152),'11',52,K,'mm',2)
    x,y,w,h=bg('hira5',(248,248,246));d.rectangle([x,y,x+w,y+70],fill=TL)
    for i,c in enumerate('しんじゅく'):bold(d,(x+w/2,y+135+i*92),c,82 if c!='ゅ' else 62,K,'mm',3)
    d.rounded_rectangle([x+30,y+580,x+w-30,y+675],12,outline=TL,width=7);bold(d,(x+w/2,y+628),'JA11',34,K,'mm',1)
    x,y,w,h=bg('o12',(24,26,30));bold(d,(x+60,y+h/2),'1',120,'white','mm',4);bold(d,(x+w-60,y+h/2),'2',120,'white','mm',4);d.rectangle([x+120,y+20,x+140,y+130],fill=(230,110,30));d.rectangle([x+w-140,y+20,x+w-120,y+130],fill=TL);bold(d,(x+165,y+48),'湘南新宿ライン・埼京線  渋谷・大崎 方面',54,'white','lm',2);text(d,(x+165,y+112),'Shonan-Shinjuku Line / Saikyo Line  for Shibuya',36,'white','lm')
    x,y,w,h=bg('exits',YB);d.rectangle([x+1400,y,x+w,y+h],fill=(245,245,242));bold(d,(x+70,y+h/2),'↓',140,K,'mm',3);bold(d,(x+170,y+62),'中央西口・西口・東口・中央東口',78,K,'lm',2);text(d,(x+170,y+138),'Central West / West / East / Central East',44,K,'lm');bold(d,(x+1700,y+h/2),'のりかえ',90,K,'mm',2)
    x,y,w,h=bg('plat',(248,248,246));d.rectangle([x,y,x+w-1,y+h-1],outline=(225,70,40),width=10);bold(d,(x+w/2,y+80),'2',110,K,'mm',3);bold(d,(x+w/2,y+168),'番線',46,K,'mm',2)
    x,y,w,h=bg('wc',(40,42,46));bold(d,(x+w/2,y+70),'お手洗い',84,'white','mm',3);text(d,(x+w/2,y+155),'Toilets',56,'white','mm')
    x,y,w,h=bg('wait',(60,64,66));bold(d,(x+w/2,y+70),'待合室',84,'white','mm',3);text(d,(x+w/2,y+155),'Waiting Room',56,'white','mm')
    x,y,w,h=bg('off5',(236,236,232));bold(d,(x+w/2,y+h/2),'立入禁止',60,(170,30,30),'mm',2)
    x,y,w,h=bg('south',YB);bold(d,(x+60,y+h/2),'↑',110,K,'mm',3);bold(d,(x+150,y+50),'新南改札・甲州街道改札',62,K,'lm',2);text(d,(x+150,y+115),'New South Gate / Koshu-kaido Gate',44,K,'lm')
    x,y,w,h=bg('central',YB);bold(d,(x+60,y+h/2),'↑',110,K,'mm',3);bold(d,(x+140,y+48),'中央東口・中央西口・東口',58,K,'lm',2);text(d,(x+140,y+106),'Central East / Central West / East Exit',40,K,'lm')
    x,y,w,h=bg('bump',YB)
    for i in range(3):d.polygon([(x+i*90,y),(x+i*90+45,y),(x,y+i*90+45),(x,y+i*90)],fill=K)
    x,y,w,h=bg('near',(240,240,236));d.polygon([(x+60,y+130),(x+330,y+130),(x+330,y+70),(x+480,y+170),(x+330,y+270),(x+330,y+210),(x+60,y+210)],fill=RD);d.rounded_rectangle([x+110,y+300,x+450,y+400],50,fill=TL);bold(d,(x+w/2,y+350),'埼京線',76,'white','mm',2)
    bold(d,(x+40,y+450),'この付近に電車は止まりません。',34,K,'lm',1);bold(d,(x+40,y+505),'ホームの中ほどまで',34,RD,'lm',1);bold(d,(x+40,y+555),'お進みください。',34,K,'lm',1)
    x,y,w,h=bg('here',(200,202,200));bold(d,(x+w/2,y+80),'埼京線',84,TL,'mm',3);d.rounded_rectangle([x+30,y+150,x+w-30,y+260],50,fill=RD);bold(d,(x+w/2,y+205),'先頭車両',72,'white','mm',2)
    for i,s in enumerate(('この付近は大変','混雑します。','ホームの中ほどへ','お進みください。')):bold(d,(x+40,y+320+i*66),s,44,K,'lm',1)
    for n in'21':x,y,w,h=bg('big'+n,(222,218,206));bold(d,(x+w/2,y+h/2),n,270,(205,80,50),'mm',5)
    x,y,w,h=bg('green',(248,248,246));bold(d,(x+30,y+38),'グリーン車乗車位置案内',34,GN,'lm',1)
    for j in range(3):
        yy=y+95+j*68;d.line([x+30,yy,x+w-30,yy],fill=K,width=3)
        for i in range(10):d.rectangle([x+45+i*42,yy-12,x+80+i*42,yy+12],fill=(120,190,220) if i in(3,4) else (225,225,222),outline=K)
    x,y,w,h=bg('dep',(62,60,58));bold(d,(x+30,y+28),'1・2番線  発車案内',34,'white','lm',1);[d.rectangle([x+20,y+52+j*42,x+w-20,y+86+j*42],fill=(88,78,66)) for j in(0,1)]
    im.save(O+'z_jru_atlas.png')
if __name__=='__main__':
    D=os.path.dirname(os.path.abspath(__file__));M=json.load(open(D+'/../jrp/mats.json'))
    use=['zp_perf','zp_tac','zp_tile','zp_mark','zp_red','zp_conc','zp_dark','zp_block','zp_ballast','zp_rail','zp_rust','zp_sleep','zp_ceil','zp_corr','zp_corr2','zp_white','zp_steel','zp_slate','zp_beam','zp_ymark','zp_glow','zp_shut','zp_wall','zp_at','zp_at2','zp_lit','zp_lit2','zp_green','zp_blue','zp_bench','zp_bronze','zp_sky','zp_bldg','zp_louv','zp_tarp','zp_orange','zp_pink','zp_step','zp_plate']
    N={k:M[k] for k in use};s=lambda v:json.loads(json.dumps(v).replace('z_jrp_atlas"','z_jru_atlas"'));N['zv_at3']=s(M['zp_at']);N['zv_lit3']=s(M['zp_lit'])
    N={k.replace('zp_','zv_'):v for k,v in N.items()};c=lambda t,a,m='zp_white':{**M[m],'tint':t,'albedo':a}
    N['zv_deck']=c([.40,.385,.34],[.13,.12,.095]);N['zv_road']=c([.42,.42,.44],[.14,.14,.15],'zp_corr2');N['zv_iron']=c([.27,.26,.255],[.06,.056,.053]);N['zv_cream']=c([.74,.71,.64],[.50,.46,.37]);N['zv_tan']=c([.80,.72,.62],[.42,.34,.25],'zp_corr2');N['zv_oldr']=c([.78,.77,.62],[.55,.53,.35],'zp_corr2')
    N['zv_asph']=c([.36,.355,.385],[.10,.098,.115],'zp_conc');N['zv_cream2']=c([.88,.85,.74],[.72,.67,.50]);N['zv_gpan']=c([.55,.56,.59],[.26,.27,.30]);N['zv_fen']=c([.74,.79,.70],[.50,.56,.44],'zp_corr2');N['zv_ybeam']=c([.80,.74,.50],[.60,.52,.22]);N['zv_hat']=c([.56,.22,.17],[.27,.04,.025]);N['zv_hat2']=c([.45,.44,.43],[.17,.16,.155]);N['zv_grey']=c([.50,.53,.54],[.21,.24,.25]);N['zv_plate'].update(tint=[.50,.51,.57],albedo=[.13,.135,.165]);N['zv_wall']=c([.90,.90,.88],[.55,.55,.53],'zp_tile');N['zv_dgrey']=c([.33,.34,.36],[.09,.095,.105]);N['zv_peach']=c([.80,.52,.38],[.55,.22,.12])
    N['zv_beam'].update(tint=[.46,.42,.33],albedo=[.18,.147,.09]);N['zv_blue'].update(tint=[.40,.52,.72],albedo=[.13,.23,.45]);N['zv_slate'].update(tint=[.36,.375,.42],albedo=[.107,.116,.148]);json.dump(N,open(D+'/mats.json','w'),indent=0);atlas()
