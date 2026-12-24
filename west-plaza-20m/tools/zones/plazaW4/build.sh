#!/bin/bash
# W4(서쪽 지하광장 남쪽) 다시 짓기: 짓기 -> 굽기 -> 내보내기 -> 경계 -> 높이 나눔 -> 표면. 약 3분. W5를 다시 지었다면 그다음에 돌린다(머리 plaza.json에 벽과 기둥을 더하므로).
# 쓰는 법: build.sh <실내지도 shapefile 폴더(ST)> <23차의 plaza_W4를 건물선에서 자른 것이 있는 폴더> [quick]. 그림까지 다시 그리려면 먼저 python3 tex_w4.py
set -e; cd "$(dirname "$0")"; export WORK=${WORK:-/tmp/w4}; D=../../../game/data; Q=1; [ "$3" = quick ] && { Q=.5; export QUICK=1; }
python3 ../plazaW3/mkmats.py; python3 mkmats4.py; python3 ../../mats2.py; python3 w4n.py "$1" "$2"
CTX=plaza_W3,plaza_W5,plaza_W7,z_westground_G2,z_westground_G3 CBOX=-185,-95,140,215 ENVO=-134,180,1.6 python3 ../plazaW3/bake_w3.py $D $Q
python3 export_w4n.py $D "$2"; python3 ../../light/seam_fade.py $D plaza_W4 plaza_W3,plaza_W5,plaza_W7 6
cd ../../..; python3 tools/lift.py game/data split plaza; python3 tools/surf/place.py game/data plaza_W4
