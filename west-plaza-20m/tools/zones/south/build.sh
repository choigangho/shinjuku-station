# 짓기: bash tools/zones/south/build.sh [빛 품질 .08|.5]
# 기본은 JR 남쪽 출구 새 판(OPEN=road)과 이어지는 모형이고 하늘은 뺀다(서쪽 지상 광장의 하늘 하나만 쓴다). 이 구역만 볼 때는 MERGE= SKY=1
# 바닥 0으로 빛을 계산한 뒤 lift.py가 12.15m 올린다. bake.py가 높이 9m 위의 등을 계산에서 빼기 때문이다
set -eo pipefail; S=$(cd "$(dirname "$0")" && pwd); cd $S/../..; : "${PY:=python3}"; export WORK=${WORK:-/tmp/w} MERGE=${MERGE-1} SKY=${SKY-0}; mkdir -p $WORK
[ -f ../game/tex/zu_atlas.png ] && [ ../game/tex/zu_atlas.png -nt $S/tex.py ] || $PY $S/tex.py; $PY $S/mats.py; $PY mats2.py; $PY $S/south.py; $PY bake.py ${1:-.08} | tail -1; $PY $S/lift.py; $PY export.py
