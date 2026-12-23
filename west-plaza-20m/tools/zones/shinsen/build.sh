# 세 층(z_shinsen, z_shinsen_b4, z_shinsen_b1)을 한 번에 짓는다: bash tools/zones/shinsen/build.sh [빛 품질 .08|.5]. NO_TMP=1이면 임시 벽·바닥을 뺀다
set -eo pipefail; S=$(cd "$(dirname "$0")" && pwd); cd $S/../..; : "${PY:=python3}"; export WORK=${WORK:-/tmp/w}; mkdir -p $WORK
[ -f ../game/tex/zn_atlas.png ] && [ ../game/tex/zn_atlas.png -nt $S/tex.py ] || $PY $S/tex.py; $PY $S/mats.py; $PY mats2.py; $PY $S/shinsen.py; $PY $S/pack.py scene; $PY $S/bake3.py ${1:-.08} | tail -2; $PY $S/pack.py export
