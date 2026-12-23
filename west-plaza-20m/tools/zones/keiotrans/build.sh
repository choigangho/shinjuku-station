# 짓기: bash tools/zones/keiotrans/build.sh [빛 품질 .08|.5]
set -eo pipefail; S=$(cd "$(dirname "$0")" && pwd); cd $S/../..; : "${PY:=python3}"; export WORK=${WORK:-/tmp/w}; mkdir -p $WORK
[ -f ../game/tex/zx_atlas.png ] && [ ../game/tex/zx_atlas.png -nt $S/tex.py ] || $PY $S/tex.py; $PY $S/mats.py; $PY mats2.py; $PY $S/trans.py; $PY bake.py ${1:-.08} | tail -1; $PY $S/lift.py; $PY export.py
