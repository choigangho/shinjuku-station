"""작업 폴더의 완성본을 저장소로 복사하고, 공개하면 안 되는 것이 섞였는지 검사한다.

  python3 tools/snapshot.py <shinjuku-build 폴더> <구역>    복사 후 검사 (구역: props, props-variety, west-plaza-20m)
  python3 tools/snapshot.py --check                         검사만

작업 폴더는 읽기만 한다. 검사에 걸리면 종료 코드 1.
"""
import gzip, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# 구역마다 올릴 파일. 여기에 없는 파일은 복사하지 않는다.
ZONES = {
    'props': ['README.md', 'props.py', 'props.json', 'prop_mats.json', 'npz/*.npz', 'tex/*.png', 'tex/*.json',
              'tools/*.py', 'preview/project.godot', 'preview/scene.json', 'preview/shot.gd',
              'preview/surface.gdshader', 'preview*.jpg'],
    'props-variety': ['README.md', 'props_variety.csv', 'props_add.json', 'prop_mats_add.json', 'npz/*.npz', 'tex/*.png',
                      'tex/*.json', 'tools/*.py', 'sheet-*.jpg'],
    'west-plaza-20m': ['README.md', 'tools/*.py', 'tools/*.sh', 'tools/*.gd', 'tools/surf/*.py', 'tools/surf/*.json', 'tools/surf/README.md', 'tools/light/*.py', 'tools/light/*.json', 'tools/zones/README.md', 'tools/zones/zone-budget.md', 'tools/zones/*.py', 'tools/zones/*.json', 'tools/check/*.py', 'tools/check/*.json', 'tools/zones/*/NOTES*.md', 'tools/zones/*/*.py', 'tools/zones/*/*.json', 'tools/zones/*/*.sh', 'tools/zones/*/ground.npz', 'preview/*.jpg', 'props/*.json', 'props/props.py', 'props/npz/*.npz',
                       'game/project.godot', 'game/*.tscn', 'game/*.gd', 'game/*.uid', 'game/*.gdshader', 'game/*.gdshaderinc',
                       'game/data/*.json', 'game/data/*.bin', 'game/data/*.bin.gz', 'game/data/surf/*.json', 'game/data/surf/*.bin', 'game/data/surf/*.bin.gz', 'game/tex/*.png', 'game/tests/walk.gd', 'game/tests/stream_walk.gd', 'game/tests/perf.gd', 'game/tests/surf_bench.gd', 'game/tests/joins.json', 'game/tests/walk_fix.json', 'game/tests/views.json'],
}
SKIP = re.compile(r'^(shots\.(gd|json)|mkjson.*)$')   # 사진과 비교하는 시점 파일
PACK = '.bin'   # GitHub 한도(100MB)를 넘는 것이 있어 .gz로 줄여 넣는다. 게임은 .gz를 그대로 읽는다.
MAX_MB = 80   # 50MB를 넘으면 GitHub이 경고만 한다(거부는 100MB). 가장 큰 z_ogado_N5.bin.gz가 70.5MB
BAD_NAME = re.compile(r'(^|/)SV_|compare|private|streetview|\.(pdf|zip|tiff?|shp|dbf|laz|mp4|pyc)$', re.I)
# 스트리트뷰 사진 번호, 비공개 폴더 경로, 개인 이메일
BAD_TEXT = re.compile(r'SV_[\w-]{10,}|private-compare|shinjuku-source/|[\w.+-]+@(?!users\.noreply\.github\.com|anthropic\.com)[\w-]+\.(?:com|net|kr|jp)\b')
TEXT = {'.py', '.sh', '.md', '.json', '.gd', '.gdshader', '.gdshaderinc', '.godot', '.csv', '.tscn', '.txt'}


def pixels(b):
    """그림 파일에서 출처 메타데이터(PNG의 caBX, JPEG의 APP11)를 뺀 부분. 공유 폴더가 복사할 때마다 이것만 새로 써서 같은 그림이 바뀐 것처럼 보인다."""
    if b[:2] == b'\xff\xd8':
        out, i = [], 2
        while b[i + 1] != 0xDA:   # SOS부터는 그림 자료
            n = int.from_bytes(b[i + 2:i + 4], 'big') + 2
            if b[i + 1] != 0xEB:
                out.append(b[i:i + n])
            i += n
        return b''.join(out) + b[i:]
    out, i = [], 8
    while i < len(b):
        n = int.from_bytes(b[i:i + 4], 'big') + 12
        if b[i + 4:i + 8] != b'caBX':
            out.append(b[i:i + n])
        i += n
    return b''.join(out)


def copy(src, zone):
    src, dst = Path(src) / zone, ROOT / zone
    files = sorted({f for pat in ZONES[zone] for f in src.glob(pat) if f.is_file() and not SKIP.match(f.name)})
    if not files:
        sys.exit(f'복사할 파일이 없음: {src}')
    old = {f.relative_to(dst): f.read_bytes() for f in dst.rglob('*') if f.suffix in ('.png', '.jpg') or f.name.endswith(PACK + '.gz')}
    if dst.exists():
        shutil.rmtree(dst)

    def put(f):
        to = dst / f.relative_to(src)
        to.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix == PACK:
            b, o = f.read_bytes(), old.get(f.relative_to(src).with_name(f.name + '.gz'))
            # 내용이 같으면 저장소의 파일을 그대로 둔다. 다시 줄이면 내용이 같아도 파일이 달라져 저장소가 커진다
            to.with_name(to.name + '.gz').write_bytes(o if o and gzip.decompress(o) == b else gzip.compress(b, 9, mtime=0))
        elif (o := old.get(f.relative_to(src))) and pixels(o) == pixels(f.read_bytes()):
            to.write_bytes(o)   # 그림이 같으면 저장소의 파일을 그대로 둔다
        else:
            shutil.copyfile(f, to)

    with ThreadPoolExecutor() as ex:
        list(ex.map(put, files))
    print(f'{zone}: {len(files)}개 복사')


def check():
    out = subprocess.run(['git', 'ls-files', '-z', '-co', '--exclude-standard'], cwd=ROOT, capture_output=True, check=True).stdout
    bad = []
    names = [n for n in out.decode().split('\0') if n and (ROOT / n).is_file()]
    for n in names:
        f = ROOT / n
        if BAD_NAME.search(n):
            bad.append(f'{n}: 올리지 않는 종류의 파일')
        if f.stat().st_size > MAX_MB * 1e6:
            bad.append(f'{n}: {MAX_MB}MB 초과')
        if f.suffix in TEXT and n != 'tools/snapshot.py':
            for i, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
                if m := BAD_TEXT.search(line):
                    bad.append(f'{n}:{i}: {m.group()[:40]}')
    print('\n'.join(bad) or f'검사 통과: {len(names)}개')
    return bool(bad)


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2 and a[1] in ZONES:
        copy(*a)
    elif a != ['--check']:
        sys.exit(__doc__)
    sys.exit(check())
