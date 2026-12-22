"""README의 "바꾸기" 링크가 가리키는 줄 번호를 지금 코드에 맞춘다.

  python3 tools/readme_links.py           줄 번호 고치기
  python3 tools/readme_links.py --check   맞는지 검사만

링크의 title에 적힌 글자가 처음 나오는 줄을 찾는다. 못 찾거나 파일이 없으면 종료 코드 1.
"""
import html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / 'README.md'
LINK = re.compile(r'href="([^"#]+)#L(\d+)" title="([^"]+)"')
bad = []


def fix(m):
    path, old, title = m.groups()
    f, key = ROOT / path, html.unescape(title)
    lines = f.read_text(encoding='utf-8').splitlines() if f.is_file() else []
    n = next((i for i, line in enumerate(lines, 1) if key in line), None)
    if n is None:
        bad.append(f'{path}: "{key}"를 찾지 못함')
        return m.group()
    if '--check' in sys.argv and n != int(old):
        bad.append(f'{path}: "{key}"는 {old}줄이 아니라 {n}줄')
    return f'href="{path}#L{n}" title="{title}"'


text = README.read_text(encoding='utf-8')
new = LINK.sub(fix, text)
bad += [f'{p}: 파일이 없음' for p in re.findall(r'src="([^":]+)"', text) if not (ROOT / p).is_file()]
if '--check' not in sys.argv and new != text:
    README.write_text(new, encoding='utf-8')
print('\n'.join(bad) or f'링크 {len(LINK.findall(text))}개 확인')
sys.exit(bool(bad))
