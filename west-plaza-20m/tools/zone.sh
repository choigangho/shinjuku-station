# 따로 만드는 구역 하나를 짓고 검사한다: bash tools/zone.sh <구역 폴더> [빛 품질 .08|.5] [화면 이름...]
set -eo pipefail; T=$(cd "$(dirname "$0")" && pwd); Z=$(cd "$1" && pwd); Q=${2:-.08}; shift; shift || true
: "${PY:=python3}" "${GODOT:=godot}" "${SHP:=/tmp/dl/shp/d/ShinjukuTerminal}"; export WORK=${WORK:-/tmp/zone-work}; mkdir -p $WORK/out; cd $T
[ -f $Z/tex.py ] && $PY $Z/tex.py; $PY mats2.py; ZONE=$Z $PY build.py $SHP; $PY bake.py $Q | tail -1; $PY export.py
N=$($PY -c "import json,sys;print(json.load(open(sys.argv[1]))['name'])" $Z/zone.json); export ZONE_ONLY=$N; cd $T/../game
$GODOT --headless --path . --import >/dev/null 2>&1 || true
xvfb-run -a $GODOT --path . --fixed-fps 60 --disable-render-loop --rendering-method gl_compatibility --audio-driver Dummy -s res://tests/walk.gd 2>&1 | grep -E "PASS|FAIL|삼각|걸은|떨어진|뚫린|ERROR|실패" || true
[ $# -gt 0 ] && SHOTS=$Z/shots.json xvfb-run -a -s "-screen 0 1280x960x24" $GODOT --path . --rendering-method gl_compatibility --audio-driver Dummy -s res://tests/shots.gd -- $WORK/out "$@" 2>&1 | grep -E "tris|ERR|rror" || true
