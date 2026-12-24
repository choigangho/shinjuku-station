#!/bin/bash
# W5(JR 서쪽 개찰구 앞) 다시 짓기: 짓기 -> 굽기 -> 내보내기 -> 경계 -> 높이 나눔 -> 표면. 약 7분.
# 쓰는 법: build.sh <실내지도 shapefile 폴더(ST)> <옛 23차의 plaza.json, plaza_W3~W5(.json, .bin)가 있는 폴더> [quick]
# plaza_W3, W4는 trim_w34.py로 이미 자른 판이어야 한다(처음 한 번만: python3 trim_w34.py ../../../game/data <옛 폴더>)
set -e; cd "$(dirname "$0")"; export WORK=${WORK:-/tmp/w5b}; D=../../../game/data; Q=1; [ "$3" = quick ] && { Q=.5; export QUICK=1; }
python3 mkmats5.py; python3 ../../mats2.py; python3 w5.py "$1" "$2"
CTX=plaza_W3,plaza_W4,plaza_W1,plaza_W6,plaza_W7,plaza_W8,jr_north_J1,z_westground_G2 CBOX=-175,-20,120,260 ENVO=-101,192,1.6 python3 ../plazaW3/bake_w3.py $D $Q
python3 export_w5.py $D "$2"; python3 ../../light/seam_fade.py $D plaza_W5 plaza_W3,plaza_W4,plaza_W1,plaza_W6,plaza_W7,jr_north_J1 6
cd ../../..; python3 tools/lift.py game/data split plaza; python3 tools/surf/place.py game/data plaza_W5; python3 tools/zones/plazaW5/fix_slit.py game/data
