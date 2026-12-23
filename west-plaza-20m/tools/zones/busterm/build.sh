# 짓기: FLOOR=3|4 bash tools/zones/busterm/build.sh [빛 품질 .08|.5]
# 3층(z_busterm3)과 4층(z_busterm4)을 따로 짓는다. 하늘은 뺀다. 이 구역만 볼 때는 SKY=1. 고슈카이도·서던테라스 구역의 도구와 재질을 함께 쓴다
set -eo pipefail; S=$(cd "$(dirname "$0")" && pwd); cd $S/../..; : "${PY:=python3}"; export FLOOR=${FLOOR:-4}; export WORK=${WORK:-/tmp/wb$FLOOR} MERGE=1 SKY=${SKY-0}; mkdir -p $WORK
[ -f ../game/tex/zb_atlas.png ] && [ ../game/tex/zb_atlas.png -nt $S/tex.py ] || $PY $S/tex.py; $PY $S/mats.py; $PY $S/../terrace/mats.py; $PY $S/../south/mats.py; $PY mats2.py; $PY $S/term.py; $PY bake.py ${1:-.08} | tail -1; $PY $S/lift.py; $PY export.py
