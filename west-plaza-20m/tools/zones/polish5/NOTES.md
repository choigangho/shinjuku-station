# 어색한 곳 고치기 5차 (2026-12-23)

19차(west-plaza-20m-area19) + zone-nishiguchi-height 위에서 고쳤다. 바뀐 파일만 있다. 비교 그림은 preview/before-after.jpg(모형 화면만).

## 고친 것
| 곳 | 무엇이 어색했나 | 어떻게 |
|---|---|---|
| 16번선 열차와 선로 | 높이표가 선로 위에서 변해 열차가 옆으로 최대 약 20도 기욺 | JR 승강장과 열차는 둘째 높이표를 씀 |
| 12·14번선 열차 지붕 | 계단 옆에서 휨 | 계단 보정이 선로에 닿지 않게 함 |
| JR 북쪽 끝 선로(y 240~302) | 1.25m 내려갔다가 둑에서 다시 솟음 | 둘째 표에서 그대로 이음. 갈색 흙판을 빼고 둑 바닥을 y 298까지 이음 |
| 큰 벽과 천장의 실금 | 맞닿은 두 세모를 서로 다르게 나눔 | splits() 뒤에 match(): 같은 변을 쓰는 세모끼리 맞춤 |
| 동쪽 광장 북쪽 길, 선로 위 | 승강장 구역의 임시 배경 건물 네 채가 길과 선로를 막고 서 있음 | 뺌(open_jrp.py) |
| 북쪽 거리 동쪽 건물 둘(1055, 2139) | 1층이 없고 창이 땅에 잘림 | 얇은 가게 앞면을 덧붙임 |
| D3 출구 지붕 밑 | 벽이 뒤집혀 바깥이 보임 | 바로 세움 |
| D1~D4 계단 옆벽 | 줄눈이 조각마다 어긋남 | 무늬를 자리와 높이로 맞춤 |

## 넣는 순서
1. zone-nishiguchi-height와 zone-jr-links를 먼저 넣는다.
2. `patch -p1`: game.patch(lift_max.patch의 24->32가 들어 있으니 그것 대신), lift.patch(area20-wip/lift.py 기준. 고친 전체는 tools/lift.py), ogado.patch, nishi_ex.patch, jrp.patch.
3. data/의 z_ogado, z_nishi_d1~d4를 넣는다. z_ogado는 open_exits.py와 open_street.py까지 돌린 판이다. overlay.json은 바뀌지 않아 open_ogado.py를 다시 돌릴 필요가 없다.
4. tools/open_jrp.py를 tools/zones/ogado/에 두고 `python3 tools/zones/ogado/open_jrp.py game/data <다른 폴더>`를 돌려 나온 z_jrp15, z_kabukist로 바꾼다. 새 .bin 위에 그대로 쓸 수 있다. z_kabukist를 다시 지으면 open_ogado.py 다음에 다시 돌린다.
5. 마지막에 `python3 tools/lift.py game/data`(약 4분). data/의 lift.bin, lift.json은 zone-jr-links 없이 만든 것이라 참고용이다.

## 알아 둘 것
- lift.bin이 15MB에서 45MB로 커졌다(표 둘, 마디 26). 저장소에는 줄여서(.gz) 올린다. world.gd가 .gz도 읽는다.
- 나누며 늘어나는 세모: 19차 약 144만, 니시구치 새 표에서 약 235만(그 폴더의 기록에서 셈), 지금 약 291만. 무거우면 lift.py의 match 기준 .008을 키운다.
- 새 JR 구역이나 열차를 더하면 lift.py의 JR 목록에 이름을 넣는다.

## 검사
충돌면만, 새 walk.gd로 121건 실패 0: 이은 자리 97곳(니시구치 길 하나는 새 값), z_odakyu_1f, z_marunouchi_up, z_eastground, z_ogado, z_nishi_d1~d4, z_kabukist, z_jrp1, z_jrp3, z_jrp5, z_jrp7s, z_jrp15.
zone-jr-links와 함께는 검사하지 않았다. 본체, 나머지 구역도 걷지 않았다.

## 값의 구분
- 추정: 두 건물의 1층 앞면(위 끝은 지어 둔 창의 층 간격에 맞춤), 가게 칸 나눔. 가게 이름은 이미 쓰던 지어낸 이름.
- 치수를 새로 재거나 바꾼 것은 없다.

## 남은 것
- 승강장 계단 둘레의 천장이 물결처럼 휨(x 5~17, y 35~50 등). 계단 단 수가 바뀌면(zone-jr-links) 달라지므로 합친 뒤 볼 것.
- 마루노우치선 위층 통로(x 40, y 223)의 천장이 휨.
- JR 선로와 둑 위 선로는 줄 수가 달라 y 298에서 어긋난다. 멀리서만 보인다.
- D1 홀의 천장 줄눈에 점선 같은 실금이 아주 조금 남음.
