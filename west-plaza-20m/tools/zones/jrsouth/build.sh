# 짓기: bash tools/zones/jrsouth/build.sh [빛 품질 .08|.5]. 옆 구역이 생긴 곳은 OPEN=p1516 처럼 적어 임시 벽을 뺀다(NOTES.md)
# 바닥 0으로 빛을 계산한 뒤 lift.py가 11.60m 올린다. bake.py가 높이 9m 위의 등을 계산에서 빼기 때문이다
set -eo pipefail; S=$(cd "$(dirname "$0")" && pwd); cd $S/../..; : "${PY:=python3}"; export WORK=${WORK:-/tmp/w}; mkdir -p $WORK
[ -f ../game/tex/zs_atlas.png ] && [ ../game/tex/zs_atlas.png -nt $S/tex.py ] || $PY $S/tex.py; $PY $S/mats.py; $PY mats2.py; $PY $S/jrsouth.py; $PY bake.py ${1:-.08} | tail -1; $PY $S/lift.py; $PY export.py
