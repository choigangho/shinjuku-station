# 종류를 늘린 소품 (props-variety)

구룡성채의 방식을 따랐다. 색만 바꾼 것은 종류로 치지 않고, 짜임과 쓰인 모습이 저마다 다르다. 낡은 정도(녹, 벗겨진 칠, 흘러내린 물때, 바닥 쪽의 때)는 그림에 들어 있다. 사진은 무엇이 있는지 보는 데만 썼고, 크기는 흔한 규격과 눈대중, 글과 상호는 지어낸 것이다. 사람은 없다.

목록: `props_variety.csv`(이름, 무리, 붙는 곳, 크기, 삼각형, 근거, 설명), 모습: `sheet-*.jpg`

## 쓰는 법
1. `npz/`를 작업판의 `props/npz/`에, `props_add.json`의 항목을 `props/props.json`에, `prop_mats_add.json`의 항목을 `props/prop_mats.json`과 구역의 mats에 더한다. `tex/`의 그림을 `game/tex/`(와 `props/tex/`)에 넣는다.
2. `props.place(B, 'pv_tub_blue', x, y, 각도, z)`. 각도 0이면 정면이 -y(남쪽), +y를 보게 하려면 180. 크기를 바꾸거나 기울이면 묶이지(인스턴싱) 않으니 각도만 바꾼다.
3. 원점: 바닥 = 바닥면 가운데, 벽 = 뒷면(y=0), 높이의 기준은 CSV의 설명과 props_add.json의 min/max를 볼 것(배관은 아래 끝이 z=0), 천장(등롱, 전선) = 매다는 위 끝, 카운터 위 = 놓는 면.

이름: `pv_*` 156종은 골목, `pl_*` 63종은 서쪽 지하광장(sheet-plaza-1~5.jpg). 광장 것은 깨끗한 재질이다. 더한 것(2026-12-24): `st_*` 90종은 지상 거리(sheet-street-*. 차 `st_car_*`, 신호등과 도로등 머리 `st_head_*`는 y=0이 기둥 면), `jw_*` 32종은 JR 서쪽 개찰구 앞(sheet-jr-*), `pj_*` 17종은 골목 물통 더미 곁 잡동사니(sheet-junk-*). 새 그림은 없고 있는 두 장을 함께 쓴다. 벽 광고와 벽 안내도(pl_poster_*, pl_wide_*, pl_map_wall)는 z=0이 가운데다.

## 재질
- 골목: `prop_pv`(보통), `prop_pvg`(윤기 나는 것), `prop_pve`(켜진 것). 셋 다 그림 한 장 `prop_atlas4.png`(4096x4096)을 쓴다. 재질 수가 모자라면 `prop_pvg`를 `prop_pv`로 합쳐도 모양은 그대로다.
- 서쪽 지하광장: 위 셋에 `prop_pw`(인쇄물)와 `prop_pwe`(켜진 간판), 그림 `prop_atlas5.png`(4096x3072).
- `prop_atlas4_n.png`, `prop_atlas5_n.png`는 요철 그림(노멀, +y가 위)이다. 그림의 밝기 차에서 어림한 것이라 쓰지 않아도 된다.
- `prop_pve`는 빛을 내는 재질이다. 둘레를 밝히려면 구역의 굽기에서 등을 따로 둔다.

- 차는 그림 재질 말고도 바탕 소품의 `prop_mats.json`에 이미 있는 `prop_paint_white`, `prop_paint_black`, `prop_gate`(은색), `prop_carglass`, `prop_headlamp`를 쓴다. 유리는 비치지 않는 재질이고, 안의 좌석은 유리면을 나눠 어둡게 칠한 것이다. 투명 창으로 바꾸려면 안쪽 모형이 따로 필요하다.

## 놓을 때
- 같은 `무리`에서 붙는 곳이 같은 것끼리는 이름만 바꿔 놓을 수 있다(크기는 CSV로 확인).
- 9m 안에 같은 이름을 되풀이하지 않는다. 물통처럼 줄지어 서는 것은 각도를 바꾸고 다른 모양을 섞는다.
- 벽 소품을 사람 키보다 낮게 달 때는 35cm 넘게 튀어나오는 것(실외기)을 피한다.

## 다시 만들기
`FONTS=글꼴 폴더 python3 tools/tex4.py`(약 2분 반) -> `python3 tools/make.py` -> `python3 tools/mats.py` -> `python3 tools/catalog.py`. 글꼴은 Google Fonts의 OFL 글꼴(Yuji Boku, Yuji Mai, Dela Gothic One, Potta One, Yusei Magic, RocknRoll One, Zen Kaku Gothic New, Zen Antique, DotGothic16)이고 글꼴 파일은 넣지 않았다.

## 검사
뒤집힌 면, 값이 깨진 점, 빈 법선, 그림 밖 좌표, 벽 속으로 들어간 것: 모두 0. 바닥 밑으로 1.3~2.6cm 들어간 것이 다섯 있다(pv_tub_zinc, pv_carton_stack, pv_bike_rust, pj_rice_sacks, pj_charcoal). 바닥에 가려진다. Godot 4.8에서 간단한 빛을 구워 모두 눈으로 보았다. `pv_*`, `pl_*`는 전체 모형(23차)에 놓여 있고 `st_*`, `jw_*`, `pj_*`는 아직이다.
