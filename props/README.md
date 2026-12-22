# 신주쿠 서쪽 지하광장 소품

Python으로만 만든다. 이 폴더는 소품 스레드가 고치고, `west-plaza-20m/`은 공간 스레드가 고친다.

- `props.py`: `place(B, 이름, x, y, 각도, z=0)`. 각도는 반시계 방향 도, 0이면 정면이 -y. `facing(nx,ny)`는 그 방향을 보게 하는 각도.
- `npz/`: 소품별 모형. `재질/v, n, uv, f`와 충돌 상자 `col`(상자, 꼭짓점 8, 3).
- `prop_mats.json`: 재질 값. `props.json`: 종류, 크기, 삼각형 수, 설명.
- `tex/`: `prop_atlas.png`(4096), `prop_atlas2.png`(4096x2816, 개찰구 쪽), `prop_atlas3.png`(4096x2304, 오다큐 쪽)와 금속·나무 결. 게임의 `tex/`에 복사해서 쓴다.
- 원점: 바닥 소품은 바닥면 중심, 벽걸이는 뒷면 중심(z=0이 바닥), 천장 설비는 부착면 중심(광장은 z=2.90으로 놓기). 예외로 `train_board_1~5`는 z=0이 판의 아래 끝이라 걸 높이를 z로 준다.

## 다시 만들기
`pip install numpy scipy pillow mapbox_earcut embreex`, IPA Pゴシック 글꼴 필요. 차례로 `tools/tex.py`, `tools/tex2.py`, `tools/tex3.py`, `tools/make.py`, `tools/mats.py`. 미리보기는 `python3 tools/preview.py preview/scene.json`(결과는 `preview/data/`) 뒤 `godot --path preview --rendering-method gl_compatibility -s res://shot.gd -- 그림을_저장할_폴더의_절대경로`. 저장할 폴더는 미리 만들어 둔다.

## 치수 근거
| 소품 | 값 | 근거 |
|---|---|---|
| 자판기 | 1.03 x 0.738 x 1.83 | 산토리 공개 제원(30셀렉션): suntory.co.jp/softdrink/jihanki/vending-machine/standard/ |
| 로커 문 | 폭 0.36, 높이 0.29/0.58/0.87, 깊이 0.62 | 긴테쓰 역 로커 공개 범위(폭 33.5~36, 소 26~32.6, 중 40.5~56.7, 대 64~86.8, 깊이 42.5~64.5cm)에 맞춤. 신주쿠 기기의 실측은 아님. 중형은 범위보다 1cm 큼 |
| 소화기 | 높이 0.467, 통 지름 0.12 | 하쓰타 PEP-10N 공개 제원 |
| ceiling_screen | 화면 0.968 x 0.559 x 0.060 | 샤프 43형 업무용 디스플레이 PN-HW431 공개 제원(돌기부 제외): jp.sharp/business/lcd-display/lineup/pnhw431/pnhw431_spec.html. 크기 등급과 기울기 15도는 눈대중 |
| ticket_*, odq_ticket_* | 기계 폭 0.50, 위 끝 1.50, 접객부 아래 끝 0.75 | 다카미자와 VTQ·MCV 공개 제원(폭 500, 높이 1500, 설치도의 750): tacy.co.jp/products/kotsu/vender/vtq/, tacy.co.jp/file/dl/vtq_b.pdf. 옆 틈을 더한 한 칸 폭(0.667, 0.678)과 위의 머리판은 눈대중 |
| gate*, odq_gate* | 폭 0.20, 높이 1.0, 통로 0.55 | 도시바 리뷰 55권 9호(2000): 폭 200 또는 180, 감지 막대 높이 1005, 통로 550~590mm. 길이 1.75는 눈대중. odq_gate 모양은 위키미디어 공용 Odakyu Shinjuku-STA West-Underground-Gate(MaedaAkihiko, CC BY-SA 4.0)를 눈으로 보고 만듦 |
| train_board_* | 1.65 x 0.756 | 야마키전기 LED 안내기 제원(한 글자 96mm, 24x24점)에 한 줄 글자 수를 곱함. 두께와 테두리는 눈대중 |
| sign_west_gate, sign_direction | 3.0 x 0.315, 3.0 x 0.34 | 국토교통성 이동 원활화 지침의 글자 높이(30m 거리 120mm 이상)를 만족하게 잡음. 길이는 눈대중 |
| map_pillar, pillar_dark | 1.4 x 1.4 x 2.0, 1.5 x 1.5 x 3.6 | B0 포스터(1030 x 1456mm) 한 장에 테두리를 더함. 테두리 폭과 높이는 눈대중. pillar_dark 높이는 천장 위로 묻히게 넉넉히 잡음 |
| escalator_down | 두 대 폭 3.1, 발판 폭 1.0, 손잡이 간격 1.24, 30도 | 미쓰비시 S1000형 공개 제원(전체 폭 1550, 발판 1004, 손잡이 중심 간격 1240): mitsubishielectric.co.jp/elevator/catalog/pdf/c-c01-3-c9207.pdf. 길이와 손잡이 높이는 눈대중 |
| atm_*, store_directory | | 눈대중 |
| 나머지 | | 추정. 사진을 눈으로 보고 비례를 맞춤 |

## 사진에서 본 추천 위치 (JR신주쿠역 원점, m)
| 소품 | 위치 | 비고 |
|---|---|---|
| info_stand | 남서쪽 초록 기둥 북동쪽 옆, 정면이 북동쪽 | 2020년 사진 |
| locker_8, locker_end | 남쪽 계단 동쪽 로커 섬. 북쪽 끝에 locker_end | 2020년 사진 |
| locker_11 | 남쪽 계단 서쪽 벽 | 2020년 사진 |
| locker_sign | 북쪽 계단 양옆 | 2020년 사진 |
| stair_sign | 북쪽·남쪽 계단 입구 위 | 2020년 사진 |
| curry_front | 흰 기둥 남동쪽 벽 | 2020년 사진 |
| ceiling_screen, shelf_*, wagon_*, vending_red | 북동쪽 가게와 그 앞 | 2020년 사진. 가게 안 배치는 추정 |
| cctv | 서쪽 천장 | 2020년 사진 |
| screen_pillar | 콘코스 기둥 | 2016년 사진 |
| flyer_stand | 매표소 카운터 양 끝 | 2016년 사진 |
| gate_*, rail | JR 서쪽 개찰구 | 2016, 2018년 사진. 모양은 2016년(스테인리스, 연두 테두리와 문짝) |
| ticket_green, ticket_pink, ticket_black | 개찰구 쪽 발매기 벽. 0.667 간격 | 2016년 사진 |
| train_board_1~5 | 개찰구 앞. 1.65 간격으로 왼쪽부터 | 2016년 사진. 시각·행선지는 지어냄 |
| odq_gate, odq_gate_bb/pp/pb/end, odq_ticket_white/blue/blue2/pink | 오다큐 서쪽 지하 개찰구. 발매기는 왼쪽부터 3, 4, 5, 6번 | 개찰기는 2022년 공개 사진 기준. 왼쪽부터 bb, gate, pp, pb, end. 0.75 간격 |
| escalator_down, pillar_dark, store_directory | 오다큐 백화점 입구 | 2016년 사진. 에스컬레이터 치수는 추정, 유리판은 투명 재질이 없어 모서리만 만듦 |
| atm_red, atm_blue, map_pillar, sign_west_gate, sign_direction | 개찰구 앞 콘코스 | 2016년 사진 |
| diffuser, tube_light | 콘코스 천장 | 2016년 사진 |
| cone, taxi_*, van_white | 서쪽 차도 쪽 | 2016~2020년 사진 |
| 그 밖(cooler, register, gondola, bins, aed_box, hydrant 등) | 역 시설로 있을 법한 것 | 이 구간 사진에서는 확인 못 함 |

상표, 상품, 광고, 가게 이름은 모두 지어낸 것이다. 스트리트뷰는 눈으로 참고만 했고 이 폴더에 들어 있지 않다.
