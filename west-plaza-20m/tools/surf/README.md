# 표면 묶음 (재질의 결, 데칼, 트림, 안개, 먼지)

어느 구역에서나 쓰는 공용 묶음이다. 구역의 .bin은 건드리지 않고, 재질 이름과 구역 이름만 보고 덧입힌다. 무늬와 놓은 자리는 모두 지어낸 것이다(추정). 사진을 따라 그리거나 텍스처로 쓰지 않았다.

## 구역 작업자가 하는 일
1. 구역을 굽고 나면 두 줄을 돌린다. 한 구역에 몇 초 걸린다.
   ```
   python3 tools/surf/classify.py game/data
   python3 tools/surf/place.py game/data z_내구역
   ```
   필요한 것: `pip install numpy pillow embreex`
2. 화면을 본다. 고칠 것은 `tools/surf/override.json`에만 적고 두 줄을 다시 돌린다. 파일은 하나를 함께 쓰지만 구역마다 자기 칸만 고친다.

```json
{"mats": {"zq_tile": "tile"},
 "zones": {"z_내구역": {
   "wear": 1.0,
   "fog": [0.0018, 8],
   "mats": {"white": "paint"},
   "rate": {"gum": 0.3, "drip": 2},
   "skip": [[0, 10, 50, 60, -1, 3]],
   "add": [{"decal": "leak0", "at": [12, 40, 2.9], "n": [0, 0, -1], "size": [0.9, 0.9], "a": 0.6}],
   "trims": [
     {"on": "base",   "style": "base_steel",   "mats": "^zq_wall$", "min": 0.8},
     {"on": "corner", "style": "corner_steel", "mats": "^zq_wall$", "from": 0.1, "to": 1.4},
     {"on": "line",   "style": "conduit", "pts": [[0, 50, 2.6], [8, 50, 2.6]], "n": [0, -1, 0]}]}}}
```
- `wear` 낡은 정도(0 새것, 1 보통, 1.6 낡은 골목). 얼룩, 데칼 수, 벽 밑의 때가 함께 바뀐다.
- `mats` 재질의 결 묶음을 바로잡는다. 묶음: none sign paint ribbed metal concrete stone floor tile asphalt ceil wood plastic tactile facade. `classify.py game/data v`로 지금 정해진 것을 볼 수 있다.
- `rate` 데칼 종류마다의 배율(0이면 없음). 종류는 `place.py`의 `RATE`.
- `skip` 데칼을 빼는 상자 [x0, x1, y0, y1, z0, z1]. `add` 손으로 놓는 데칼. 이름은 `atlas.json`.
- `trims` 트림 시트를 두르는 규칙. 저절로 두르지 않는다. 사진에서 있는 것을 본 자리에만 적는다. 모양 이름과 높이(mm)는 `atlas.json`의 `trims`.
- 좌표는 지도 좌표(동쪽 +x, 북쪽 +y, 위 +z), 지은 높이.

자기 구역의 .py에서 트림 시트를 바로 쓰려면 `atlas.json`의 v0~v1을 UV의 v로, 길이(m) ÷ 2를 u로 쓴다. 불러오기 쪽 재질은 `surface_kit.gd`의 `attach`에 있는 값과 같다.

## 켜고 끄기
`SurfaceKit.set_fx(Vector4(재질의 결, 안개, 데칼, 먼지))`. 0이면 끔, 1이 기본, 그 사이와 그 위도 된다. 시험할 때는 환경변수 `SURF_FX=1,0,1,0`. 모두 0이면 예전 화면과 같다(트림과 벽 밑 띠의 모양만 남음).

## 구성
| 파일 | 하는 일 |
|---|---|
| `tools/surf/tex.py` | 공용 그림 `game/tex/surf_*.png` 12장을 계산으로 그림 |
| `tools/surf/classify.py` | 재질 이름 -> 결 묶음, `game/data/surface.json` |
| `tools/surf/place.py` | 데칼, 벽 밑의 때, 트림을 놓아 `game/data/surf/<구역>.bin/.json` |
| `game/surface_kit.gd` | 불러오기. `setup`, `apply`, `read`, `attach`, `tick` |
| `game/surface.gdshader` | 결, 얼룩, 요철, 안개를 더한 본체 셰이더 |
| `game/surf_common.gdshaderinc` | 높이 맞춤, 구역 빛, 색 변환, 안개(셰이더들이 함께 씀) |
| `game/surf_decal`, `surf_grime`, `surf_dust` | 데칼, 벽 밑의 때, 먼지 셰이더 |
| `game/tests/surf_bench.gd` | 설정마다 한 장 그리는 시간을 견줌 |

## 알아 둘 것
- 노멀맵 파일을 재질마다 만들지 않는다. 공용 결 8장의 기울기와, 각 재질 그림의 밝기 차(줄눈은 어둡다)로 요철을 만든다. 구운 빛에는 방향이 없어서 위쪽 비스듬한 데서 온다고 보고 밝은 면과 어두운 면을 나눈다. 실제 빛 방향과 다를 수 있다.
- 얼룩은 평균만큼 되돌려서 구역의 밝기(look.json)는 그대로다.
- 데칼은 24m 칸마다 한 묶음이고 45m보다 멀면 그리지 않는다. 바닥의 거울에는 데칼과 트림이 비치지 않는다.
- 안개 색은 구역의 주변 그림에서 저절로 온다. 하늘과 먼 풍경은 안개를 받지 않는다.
- 트림은 지금 어느 구역에도 두르지 않았다(JR 통로에서 도구만 시험함). 실제로 있는지 사진으로 확인한 자리에만 둘러야 하기 때문이다.
- 비용(GPU 없는 클라우드에서 1920x1080, z_oedo_b4 두 시점): 끔 140~155ms, 재질만 약 180ms, 데칼·안개·먼지는 각각 차이가 재지지 않음. 실제 그래픽 카드에서는 재지 않았다.

## world.gd에 넣는 호출
```
var kit := SurfaceKit.new()
kit.setup(self)                                   # setup에서 높이표를 읽은 뒤
kit.apply(mt, s.name, nm)                         # 재질을 만들고 _set_look을 부른 직후
kit.attach(nm, 구역_노드, kit.read(nm))            # 구역의 메시를 구역_노드 밑에 모두 붙인 뒤
kit.tick(cam)                                     # update_mirrors 처음
```
`project.godot`의 `[shader_globals]`에 `surf_fx`(vec4)가 있어야 셰이더가 열린다.
