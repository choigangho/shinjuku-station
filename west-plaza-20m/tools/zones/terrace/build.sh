# 짓기: bash tools/zones/terrace/build.sh [빛 품질 .08|.5]
# 기본은 고슈카이도 구역 새 판(TERR=1)과 이어지는 모형이고 하늘은 뺀다. 이 구역만 볼 때는 SKY=1
set -eo pipefail; S=$(cd "$(dirname "$0")" && pwd); cd $S/../..; : "${PY:=python3}"; export WORK=${WORK:-/tmp/wt} MERGE=1 SKY=${SKY-0}; mkdir -p $WORK
[ -f ../game/tex/zu_atlas.png ] || $PY $S/../south/tex.py; [ -f ../game/tex/zt_atlas.png ] && [ ../game/tex/zt_atlas.png -nt $S/tex.py ] || $PY $S/tex.py; $PY $S/mats.py; $PY $S/../south/mats.py; $PY mats2.py; $PY $S/terrace.py; $PY bake.py ${1:-.08} | tail -1; $PY $S/lift.py; $PY export.py
