#!/bin/bash
# plaza_W4의 기둥·광고 벽과 plaza_W3 전체를 다시 짓고 굽고 내보낸다.
# 쓰는 법: build.sh <실내지도 Shapefile 폴더> <21차의 plaza.json, plaza_W3.json/.bin, plaza_W4.json/.bin이 든 폴더> [quick]
# quick은 2분짜리 시험 굽기, 없으면 5cm 굽기(CPU 4개로 약 8분). 필요한 것: numpy scipy shapely embreex pillow pyshp pyproj mapbox_earcut
set -eo pipefail; H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); W3=${W3:-/tmp/w3}; W4=${W4:-/tmp/w4}; mkdir -p $W3 $W4; cd $H; G=$R/game/data
[ -f $R/game/tex/pz_at.png ] || python3 tex_w3.py
[ -f $R/props/npz/pz_taxi_k.npz ] || python3 mkcar.py
python3 mkmats.py; python3 $R/tools/mats2.py > /dev/null
[ "$3" = quick ] && export QUICK=1 && Q=.5 || Q=1
WORK=$W4 python3 w4.py "$1" "$2" | tail -3
WORK=$W4 CTX=plaza_W3,plaza_W7,plaza_W5,plaza_W6,z_westground_G1,z_westground_G2 CBOX=-215,-60,100,235 ENVO=-134.5,184,1.6 python3 bake_w3.py $G $Q
WORK=$W4 python3 export_w4.py $G "$2"
WORK=$W3 python3 w3.py "$1" "$2" $G | tail -4
WORK=$W3 python3 bake_w3.py $G $Q
WORK=$W3 python3 export_w3.py $G "$2"; rm -f $G/plaza_W3.bin.gz $G/plaza_W4.bin.gz
python3 fix_g2light.py $G
python3 $R/tools/light/seam_fade.py $G plaza_W4 plaza_W5,plaza_W6,plaza_W7 8
cd $R; python3 tools/surf/classify.py game/data > /dev/null; for u in plaza_W3 plaza_W4; do python3 tools/surf/place.py game/data $u | tail -1; done
echo "이어서: python3 tools/lift.py game/data split, tools/stream.py game"
