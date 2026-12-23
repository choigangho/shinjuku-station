"""PLATEAU 건물(CityGML)에서 이 구역 둘레의 건물을 읽어 lodE.json을 쓴다(현재 폴더). 원본은 저장소에 없음"""
import sys,re,json,numpy as np
from lxml import etree
from pyproj import Transformer
T=Transformer.from_crs(4326,6677,always_xy=True);E0,N0=T.transform(139.7006,35.6896)
D=sys.argv[1]+'/'  # PLATEAU CityGML의 udx 폴더를 실행할 때 넘김
def run(path,tag,key,out):
    L=[]
    for _,e in etree.iterparse(path,tag='{*}'+tag):
        i=e.find('.//{*}buildingID');i=i.text if i is not None else e.get('{http://www.opengis.net/gml}id')
        P=[]
        for s in e.iter('{*}WallSurface','{*}RoofSurface','{*}OuterCeilingSurface','{*}OuterFloorSurface','{*}GroundSurface'):
            t=s.tag.split('}')[1]
            for p in s.iter('{*}Polygon'):
                R=[]
                for r in p.iter('{*}posList'):
                    v=np.array(r.text.split(),float).reshape(-1,3);x,y=T.transform(v[:,1],v[:,0]);R.append(np.c_[x-E0,y-N0,v[:,2]-32.4].round(2).tolist())
                P.append((t,R))
        if P:
            a=np.concatenate([np.array(q[1][0]) for q in P]);lo,hi=a.min(0),a.max(0)
            if hi[0]>-60 and lo[0]<480 and hi[1]>-120 and lo[1]<560:L.append(dict(id=i,box=[*lo,*hi],P=P))
        e.clear()
    return L
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(D+'bldg/533945%s_bldg_6697_op.gml'%m,'Building',0,0) for m in('25','26','35','36')]
    with Pool(4) as p:R=sum(p.starmap(run,J),[])
    json.dump(R,open('lodE.json','w'));print(len(R))
    for r in R:
        if r['id'] in('13104-bldg-1843','13104-bldg-2725','13104-bldg-1280','13104-bldg-5') :print(r['id'],[round(v,1) for v in r['box']],len(r['P']))
