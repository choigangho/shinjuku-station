#!/bin/bash
# plaza_W3만 다시 짓고 굽고 내보낸다. 쓰는 법: build.sh <실내지도 Shapefile 폴더> <21차의 plaza.json, plaza_W3.json, plaza_W3.bin이 든 폴더> [quick]
# quick은 1분짜리 시험 굽기, 없으면 5cm 굽기(CPU 4개로 약 5분). 필요한 것: numpy scipy shapely embreex pillow pyshp pyproj mapbox_earcut
set -e; H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); export WORK=${WORK:-/tmp/w3}; mkdir -p $WORK; cd $H
[ -f $R/game/tex/pz_at.png ] || python3 tex_w3.py
[ -f $R/props/npz/pz_taxi_k.npz ] || python3 mkcar.py
python3 mkmats.py; python3 $R/tools/mats2.py > /dev/null
python3 w3.py "$1" "$2" $R/game/data | tail -4
if [ "$3" = quick ]; then QUICK=1 python3 bake_w3.py $R/game/data .5; else python3 bake_w3.py $R/game/data 1; fi
python3 export_w3.py $R/game/data "$2"; rm -f $R/game/data/plaza_W3.bin.gz
python3 fix_g2light.py $R/game/data
cd $R; python3 tools/surf/classify.py game/data > /dev/null; python3 tools/surf/place.py game/data plaza_W3 | tail -1
echo "이어서: python3 tools/lift.py game/data split, tools/stream.py game"
