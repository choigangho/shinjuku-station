# 출처

## 이 저장소에 들어 있는 것

| 대상 | 자료 | 쓴 방식 |
| --- | --- | --- |
| `west-plaza-20m/` 벽, 계단, 기둥, 점자블록 자리 | 국토교통성 고정도측위사회프로젝트 新宿駅周辺屋内地図オープンデータ | 가공해서 씀. [원자료](https://www.geospatial.jp/ckan/dataset/mlit-indoor-shinjuku-r2) |
| `west-plaza-20m/` 천장 높이, 초록 기둥 지름, 광고면 크기 | 신주쿠 터미널 협의회 자료 | 적힌 숫자만 씀 |
| `west-plaza-20m/` 흰 기둥 지름과 이음매 높이 | 같은 자료 | 도면 축척으로 계산 |
| `west-plaza-20m/` 천장판과 조명 간격, 일부 기둥·가게·개찰구 자리, 게이오 쪽 바닥과 천장 높이, 지하철 쪽 천장 높이와 기둥 겉 크기, 게이오 개찰구 안쪽의 기둥 격자·계단 구멍·천장 높이와 JR 쪽 통로 크기, 게이오 승강장(남쪽 포함)의 끝선·벽·기둥·계단 모양, JR 북쪽 통로(북쪽 벽 제외)와 동쪽 개찰구, JR 중앙 통로의 기둥과 안쪽 벽, JR 서쪽 통로의 가운데 벽·천장 높이·번호 기둥, 동쪽 콘코스의 기둥·천장 높이·안내소, 구역별 밝기와 색 배율(`game/data/look.json`), 마루노우치선·오에도선·게이오신선·게이오몰·오다큐 승강장·북동쪽 지하상가의 폭과 기둥 간격, 천장 높이, JR 1~16번선 승강장·JR 남쪽 출구·고슈카이도·신남쪽 개찰구·서던테라스·서쪽과 동쪽 지상 광장·신주쿠산초메역·도청 방향 보행로·신주쿠도리·야스쿠니도리와 가부키초 입구·굴다리와 오모이데요코초·게이오 환승 통로·5·6번선 연결 통로·신주쿠니시구치역·고속버스터미널의 일부 자리와 크기 | Google 스트리트뷰(2016~2025년) | 사진의 각도로 계산. 사진은 넣지 않음 |
| `west-plaza-20m/` 오에도선, 게이오신선, 오다큐선, JR 1~16번선, 신주쿠산초메역 세 노선, 신주쿠니시구치역의 선로·승강장·계단·출구와 고슈카이도·서던테라스·신주쿠도리·야스쿠니도리·서쪽 출구 북쪽 길·도청 방향 보행로의 방·길·계단의 자리와 모양 | [OpenStreetMap](https://www.openstreetmap.org/copyright) | © OpenStreetMap contributors, ODbL. 가공해서 씀 |
| `west-plaza-20m/` 남쪽 출구와 JR 승강장의 바닥 높이, JR 승강장 지붕의 단면과 끝, 서쪽과 동쪽 광장·고슈카이도·서던테라스·신주쿠도리·야스쿠니도리·굴다리와 서쪽 출구 북쪽 길의 땅 높이, 선로 둑과 다리의 높이(`ground.npz` 등), 고속버스터미널의 바닥과 지붕 높이, 도청 방향 보행로의 선형 | 東京都デジタルツイン 점군(도쿄도) | 가공해서 씀 |
| `west-plaza-20m/` 서쪽과 동쪽 광장, 신주쿠도리, 야스쿠니도리와 가부키초 입구, 서쪽 출구 북쪽 길(신주쿠구 2025), 고슈카이도와 서던테라스 둘레(2021)의 건물(`bldg.json`, `blocks.json`), 지하광장·JR 통로·지하철 통로·북동쪽 지하상가·신주쿠니시구치역의 바닥 높이(신주쿠구 2025 지하 모형, `game/data/lift.bin`) | [Project PLATEAU](https://www.mlit.go.jp/plateau/)(국토교통성) | 골라내고 단순하게 가공해서 씀 |
| `west-plaza-20m/` 고슈카이도의 차로와 횡단보도, 서던테라스의 화단 자리 | [地理院タイル](https://maps.gsi.go.jp/development/ichiran.html) 항공사진(국토지리원) | 자리를 계산. 사진은 넣지 않음 |
| `west-plaza-20m/` 모양과 색 | 위키미디어 공용 사진(MaedaAkihiko, Kakidai, Mister0124 CC BY-SA 4.0, Nyao148, ITA-ATU, 甲武 CC BY-SA 3.0, nesnad CC BY 3.0. 동쪽 광장, 보행로, 신주쿠산초메, 신주쿠니시구치역, 열차에서 참고한 사진의 작가는 `west-plaza-20m/README.md`의 출처에 있음) | 눈으로 보고 참고. 사진은 넣지 않음 |
| `west-plaza-20m/` 열차의 길이, 폭, 높이 | 일본어 위키백과의 차량 제원표 | 수치만 참고 |
| `props/` 자판기 | 산토리 공개 제원 | 수치만 참고 |
| `props/` 로커 문 | 긴테쓰 역 로커 공개 범위 | 수치만 참고. 신주쿠 기기의 실측은 아님 |
| `props/` 소화기 | 하쓰타 PEP-10N 공개 제원 | 수치만 참고 |
| `props/` 천장 화면 | 샤프 PN-HW431 공개 제원 | 수치만 참고. 실제 기종은 확인 못 함 |
| `props/` 발매기 | 다카미자와 VTQ·MCV 공개 제원 | 수치만 참고. 실제 기종은 확인 못 함 |
| `props/` 개찰기 | 도시바 리뷰 55권 9호(2000) | 수치만 참고 |
| `props/` 오다큐 개찰기 모양 | 위키미디어 공용 "Odakyu Shinjuku-STA West-Underground-Gate", MaedaAkihiko, CC BY-SA 4.0 | 눈으로 보고 새로 만듦. 사진은 넣지 않음 |
| `props/` 전광판 | 야마키전기 LED 안내기 제원 | 글자 크기로 계산 |
| `props/` 매단 안내판 | 국토교통성 이동 원활화 지침 | 글자 높이만 참고 |
| `props/` 에스컬레이터 | 미쓰비시 S1000형 공개 제원 | 수치만 참고 |
| `west-plaza-20m/` 오모이데요코초 간판의 글자 | Google Fonts의 Dela Gothic One, Kaisei Decol, Potta One, Rampart One, Reggae One, RocknRoll One, Yuji Boku, Yuji Mai, Yusei Magic (SIL OFL) | 글자를 그림으로 그림. 글꼴 파일은 넣지 않음 |
| `west-plaza-20m/` 서쪽 출구 북쪽 길과 굴다리 둘레 간판의 글자 | IPA Pゴシック (IPA Font License), Google Fonts의 Dela Gothic One, Kaisei Decol, Potta One, Rampart One, Reggae One, RocknRoll One, Yuji Boku, Zen Kaku Gothic New, M PLUS Rounded 1c, Zen Antique, Bebas Neue, Playfair Display SC (SIL OFL) | 글자를 그림으로 그림. 글꼴 파일은 넣지 않음 |
| `west-plaza-20m/` JR 서쪽 개찰구 앞 간판의 글자 | Noto Sans CJK, Noto Serif CJK (SIL OFL) | 글자를 그림으로 그림. 글꼴 파일은 넣지 않음 |
| `props/` 그림 속 글자 | IPA Pゴシック (IPA Font License) | 글자를 그림으로 그림. 글꼴 파일은 넣지 않음 |
| `props-variety/` 그림 속 글자 | Google Fonts의 Yuji Boku, Yuji Mai, Dela Gothic One, Potta One, Yusei Magic, RocknRoll One, Zen Kaku Gothic New, Zen Antique, DotGothic16 (SIL OFL) | 글자를 그림으로 그림. 글꼴 파일은 넣지 않음 |

자세한 값과 주소는 [props/README.md](props/README.md)의 치수 근거 표에 있다. 나머지 소품의 크기는 사진을 눈으로 보고 추정했다. `props-variety/`의 크기는 흔한 규격과 눈대중이라 모두 추정이다. 그림은 모두 코드로 그렸고, 사진을 잘라 쓰지 않았다. 역과 노선의 이름은 실제 이름이며 상표, 광고, 상품, 가게 이름은 지어냈다.

出典: 国土交通省 高精度測位社会プロジェクト. 「新宿駅周辺屋内地図データ」(国土交通省)を加工して作成. 확인, 계산, 추정의 구분은 [west-plaza-20m/README.md](west-plaza-20m/README.md)에 있다.

## 원본을 넣지 않는 것

Google 스트리트뷰, 역 구내도, 신주쿠 터미널 협의회 자료, 해부도, 재개발 PDF의 사진과 그림은 이 저장소에 없다.

이 작품은 철도 회사, 국토교통성, Google과 관계가 없다.
