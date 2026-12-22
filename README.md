# 신주쿠역 (Shinjuku Station)

[![Godot 4.8](https://img.shields.io/badge/Godot-4.8-478cbf?logo=godotengine&logoColor=white)](https://godotengine.org/) [![Python 3](https://img.shields.io/badge/Python-3-3776ab?logo=python&logoColor=white)](https://www.python.org/)

<img src="docs/readme/hero.jpg" alt="천장을 걷고 위에서 내려다본 신주쿠역 지하. 완성한 구역만 불이 켜져 있다" width="100%">

도쿄 신주쿠역 지하를 3D로 다시 만들어, 직접 걸어 다니는 작품입니다. 위 그림에서 불이 켜진 곳이 지금까지 완성한 구역입니다. 회색은 지하 1층, 파란색은 지하 2층, 초록색은 지하 3층의 뼈대입니다.

*A walkable 3D recreation of the underground levels of Shinjuku Station, Tokyo.*

[시작하기](#시작하기) · [둘러보기](#둘러보기) · [고치기](#고치기) · [폴더 구조](#폴더-구조) · [진행 상황](#진행-상황) · [출처](#출처) · [라이선스](#라이선스)

<img src="docs/readme/walk.webp" alt="서쪽 지하광장에서 JR 서쪽 개찰구까지 걸어가는 화면" width="100%">

## 시작하기

컴퓨터와 무료 프로그램 [Godot 4.8](https://godotengine.org/download)이 필요합니다. 휴대폰에서는 아직 걸을 수 없습니다.

1. 저장소를 받습니다. [압축 파일](https://github.com/choigangho/shinjuku-station/archive/refs/heads/main.zip)로 받거나, 아래 명령을 씁니다.

   ```
   git clone https://github.com/choigangho/shinjuku-station.git
   ```

2. Godot에서 `west-plaza-20m/game/project.godot`를 엽니다.
3. 실행 단추(▶)를 누릅니다.

| 키 | 하는 일 |
| --- | --- |
| W A S D 또는 방향키 | 걷기 |
| 마우스 | 둘러보기 (화면을 한 번 누른 뒤) |
| Shift | 빨리 걷기 |
| Esc | 마우스 풀기 |

## 둘러보기

<img src="docs/readme/map.png" alt="완성한 다섯 곳의 위치를 표시한 지도" width="100%">

[1. 서쪽 지하광장](#1-서쪽-지하광장) · [2. 매표소와 전광판](#2-매표소와-전광판) · [3. JR 서쪽 개찰구](#3-jr-서쪽-개찰구) · [4. 백화점 입구](#4-백화점-입구) · [5. 오다큐 개찰구](#5-오다큐-개찰구)

화면을 누르면 그곳을 만든 코드로 갑니다. 간판 글자처럼 따로 바꿀 것은 화면 아래에 적었습니다.

### 1. 서쪽 지하광장

<a href="west-plaza-20m/tools/build.py#L173" title="def adcol("><img src="docs/readme/plaza.jpg" alt="서쪽 지하광장" width="100%"></a>

빛나는 광고 기둥과 갈색 천장이 이어지는 넓은 광장입니다.

바꾸기: <a href="west-plaza-20m/tools/build.py#L173" title="def adcol(">초록 광고 기둥</a> · <a href="west-plaza-20m/tools/build.py#L192" title="def whitecol(">흰 기둥</a> · <a href="west-plaza-20m/tools/tex.py#L88" title="'夏の街歩き'">기둥 광고 글자</a> · <a href="west-plaza-20m/tools/dress.py#L5" title="# 북동쪽 가게">옆 가게의 물건</a> · <a href="west-plaza-20m/tools/tex2.py#L33" title="bg('store'">옆 가게의 간판</a>

### 2. 매표소와 전광판

<a href="west-plaza-20m/tools/hall.py#L114" title="# 매표소: 창구 방"><img src="docs/readme/office.jpg" alt="매표소와 전광판" width="100%"></a>

둥근 무늬 바닥을 지나면 매표소가 있고, 안쪽에 열차 전광판이 걸려 있습니다.

바꾸기: <a href="west-plaza-20m/tools/hall.py#L114" title="# 매표소: 창구 방">매표소</a> · <a href="west-plaza-20m/tools/tex2.py#L37" title="bg('ticket'">매표소 간판 글자</a> · <a href="west-plaza-20m/tools/hall.py#L78" title="def leds(">전광판 거는 자리</a> · <a href="west-plaza-20m/tools/tex3.py#L37" title="'山の湯めぐり'">벽 광고 글자</a> · <a href="west-plaza-20m/tools/tex3.py#L11" title="def cobble(">바닥 무늬</a>

### 3. JR 서쪽 개찰구

<a href="west-plaza-20m/tools/hall.py#L175" title="# 개찰기 줄"><img src="docs/readme/jr_gate.jpg" alt="JR 서쪽 개찰구" width="100%"></a>

초록 개찰기가 한 줄로 늘어서 있고, 뒤쪽 계단은 승강장으로 이어집니다.

바꾸기: <a href="west-plaza-20m/tools/hall.py#L175" title="# 개찰기 줄">개찰기 줄</a> · <a href="west-plaza-20m/tools/tex3.py#L60" title="bg('jrw'">초록 기둥 표지 글자</a>

### 4. 백화점 입구

<a href="west-plaza-20m/tools/south.py#L25" title="# 정면 돌벽과 상호"><img src="docs/readme/dept.jpg" alt="백화점 입구" width="100%"></a>

계단은 1층으로, 붉은 벽 통로는 오다큐 개찰구로 이어집니다.

바꾸기: <a href="west-plaza-20m/tools/south.py#L25" title="# 정면 돌벽과 상호">입구 벽</a> · <a href="west-plaza-20m/tools/south.py#L32" title="# 통로 안">통로</a> · <a href="west-plaza-20m/tools/tex4.py#L49" title="bg('logo'">백화점 이름</a>

### 5. 오다큐 개찰구

<a href="west-plaza-20m/tools/south.py#L97" title="def gates("><img src="docs/readme/odq_entrance.jpg" alt="오다큐 개찰구" width="100%"></a>

어두운 기둥 사이로 개찰구가 두 줄 있고, 옆에는 발매기가 있습니다.

바꾸기: <a href="west-plaza-20m/tools/south.py#L97" title="def gates(">개찰구 줄</a> · <a href="west-plaza-20m/tools/tex4.py#L42" title="bg('gate'">위쪽 간판 글자</a> · <a href="west-plaza-20m/tools/south.py#L70" title="# 서쪽 벽: 발매기">발매기 자리</a> · <a href="west-plaza-20m/tools/tex4.py#L43" title="bg('tick'">발매기 간판 글자</a> · <a href="west-plaza-20m/tools/tex4.py#L10" title="def odfloor(">바닥 무늬</a>

### 역 안의 물건 85가지

<details>
<summary><b>개찰기, 발매기, 로커, 매점 등 펼쳐 보기</b></summary>
<br>

<table>
<tr>
<td width="50%" valign="top">
<a href="props/tools/make.py#L451" title="def gate("><img src="docs/readme/gate.jpg" alt="JR 개찰기와 초록 안내판" width="100%"></a><br>
<b>JR 개찰기와 초록 안내판</b><br>
바꾸기: <a href="props/tools/make.py#L451" title="def gate(">개찰기 모양</a> · <a href="props/tools/tex2.py#L30" title="def s1(">안내판 글자</a><br>
<sub>이름: gate, sign_west_gate</sub>
</td>
<td width="50%" valign="top">
<a href="props/tools/make.py#L396" title="def ticket("><img src="docs/readme/ticket.jpg" alt="JR 발매기" width="100%"></a><br>
<b>JR 발매기</b><br>
바꾸기: <a href="props/tools/make.py#L396" title="def ticket(">기계 모양</a> · <a href="props/tools/tex2.py#L38" title="named('tk_hd_g'">위쪽 이름표 글자</a><br>
<sub>이름: ticket_green, ticket_pink, ticket_black</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="props/tools/tex2.py#L16" title="LINES="><img src="docs/readme/board.jpg" alt="열차 전광판과 노란 안내판" width="100%"></a><br>
<b>열차 전광판과 노란 안내판</b><br>
바꾸기: <a href="props/tools/tex2.py#L16" title="LINES=">노선과 행선지</a> · <a href="props/tools/tex2.py#L32" title="def s2(">안내판 글자</a><br>
<sub>이름: train_board_1~5, sign_direction</sub>
</td>
<td width="50%" valign="top">
<a href="props/tools/make.py#L475" title="def odq("><img src="docs/readme/odq_gate.jpg" alt="오다큐 개찰기" width="100%"></a><br>
<b>오다큐 개찰기</b><br>
바꾸기: <a href="props/tools/make.py#L475" title="def odq(">모양</a> · <a href="props/tools/make.py#L508" title="for n,a,b,f,t in(('gate'">파랑·분홍 조합</a><br>
<sub>이름: odq_gate</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="props/tools/make.py#L509" title="def oticket("><img src="docs/readme/odq_ticket.jpg" alt="오다큐 발매기" width="100%"></a><br>
<b>오다큐 발매기</b><br>
바꾸기: <a href="props/tools/make.py#L509" title="def oticket(">기계 모양</a> · <a href="props/tools/tex3.py#L18" title="named('oq_bk_b'">번호와 이름표</a><br>
<sub>이름: odq_ticket_blue, odq_ticket_pink 등</sub>
</td>
<td width="50%" valign="top">
<a href="props/tools/make.py#L413" title="def atm("><img src="docs/readme/atm.jpg" alt="현금인출기와 지도 기둥" width="100%"></a><br>
<b>현금인출기와 지도 기둥</b><br>
바꾸기: <a href="props/tools/make.py#L413" title="def atm(">인출기 모양</a> · <a href="props/tools/tex2.py#L66" title="def ah(">인출기 글자</a> · <a href="props/tools/tex2.py#L90" title="def pa(">지도 그림</a><br>
<sub>이름: atm_red, atm_blue, map_pillar</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="props/tools/make.py#L33" title="MIX="><img src="docs/readme/locker.jpg" alt="로커와 자판기" width="100%"></a><br>
<b>로커와 자판기</b><br>
바꾸기: <a href="props/tools/make.py#L33" title="MIX=">로커 칸 나누기</a> · <a href="props/tools/make.py#L166" title="def vending(">자판기 모양</a> · <a href="props/tools/tex.py#L93" title="def vend(">자판기 글자</a><br>
<sub>이름: locker_4~11, vending_red</sub>
</td>
<td width="50%" valign="top">
<a href="props/tools/make.py#L101" title="def shelf("><img src="docs/readme/shop.jpg" alt="매점" width="100%"></a><br>
<b>매점</b><br>
바꾸기: <a href="props/tools/make.py#L101" title="def shelf(">진열대 모양</a> · <a href="props/tools/tex.py#L29" title="WD=">과자·음료 이름</a> · <a href="props/tools/tex.py#L209" title="def pop(">특가 가격표</a><br>
<sub>이름: shelf_snack, wagon_a, register 등</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="props/tools/make.py#L229" title="def curry_front("><img src="docs/readme/curry.jpg" alt="식당 앞면과 안내대" width="100%"></a><br>
<b>식당 앞면과 안내대</b><br>
바꾸기: <a href="props/tools/make.py#L229" title="def curry_front(">식당 모양</a> · <a href="props/tools/tex.py#L154" title="def curry_sign(">간판 이름</a> · <a href="props/tools/tex.py#L152" title="food('curry_a'">메뉴와 가격</a><br>
<sub>이름: curry_front, info_stand</sub>
</td>
<td width="50%" valign="top">
<a href="props/tools/make.py#L528" title="def escalator_down("><img src="docs/readme/escalator.jpg" alt="에스컬레이터와 광고 기둥" width="100%"></a><br>
<b>에스컬레이터와 광고 기둥</b><br>
바꾸기: <a href="props/tools/make.py#L528" title="def escalator_down(">에스컬레이터 모양</a> · <a href="props/tools/tex3.py#L59" title="def p1(">광고 포스터</a><br>
<sub>이름: escalator_down, pillar_dark</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="props/tools/make.py#L210" title="def hydrant("><img src="docs/readme/safety.jpg" alt="안전 시설과 쓰레기통" width="100%"></a><br>
<b>안전 시설과 쓰레기통</b><br>
바꾸기: <a href="props/tools/make.py#L210" title="def hydrant(">소화전 모양</a> · <a href="props/tools/tex.py#L175" title="def exit_g(">비상구 그림</a> · <a href="props/tools/make.py#L196" title="def binu(">쓰레기통 모양</a><br>
<sub>이름: hydrant, exit_sign, bins_3 등</sub>
</td>
<td width="50%" valign="top">
<a href="props/tools/make.py#L350" title="def car("><img src="docs/readme/car.jpg" alt="택시" width="100%"></a><br>
<b>택시</b><br>
바꾸기: <a href="props/tools/make.py#L350" title="def car(">차 모양</a> · <a href="props/tools/mats.py#L13" title="paint_yellow=">차 색</a> · <a href="props/tools/tex.py#L242" title="def plate(">번호판</a><br>
<sub>이름: taxi_yellow, taxi_green, taxi_black</sub>
</td>
</tr>
</table>

</details>

## 고치기

위의 링크로 들어가 코드를 고친 다음, 다시 만들어야 바뀐 모습이 나옵니다.

<details>
<summary><b>역 안의 물건 다시 만들기</b> (10초쯤)</summary>
<br>

Python과 무료 일본어 글꼴 [IPA Pゴシック](https://moji.or.jp/ipafont/)이 필요합니다. 처음 한 번만:

```
pip install numpy scipy pillow mapbox_earcut embreex
```

고칠 때마다 차례로:

```
python3 props/tools/tex.py
python3 props/tools/tex2.py
python3 props/tools/tex3.py
python3 props/tools/make.py
python3 props/tools/mats.py
```

앞의 셋은 글자와 그림을, 넷째는 모양을, 마지막은 색을 만듭니다.

</details>

<details>
<summary><b>걸어 다니는 곳 다시 만들기</b></summary>
<br>

빛까지 다시 계산하므로 더 오래 걸리고, 일본 국토교통성의 신주쿠역 실내지도를 따로 받아야 합니다. 차례는 [west-plaza-20m/README.md](west-plaza-20m/README.md)에 있습니다.

</details>

## 폴더 구조

```
shinjuku-station
├─ west-plaza-20m    걸어 다니는 곳
│  ├─ game           Godot에서 여는 프로그램
│  └─ tools          벽, 바닥, 빛, 간판을 만드는 코드
├─ props             역 안의 물건
│  ├─ tools          물건을 만드는 코드
│  └─ npz, tex       완성된 모양과 그림 (직접 고치지 않음)
├─ docs/readme       이 글에 나오는 화면
└─ tools             올리기 전 검사
```

## 진행 상황

- [x] 서쪽 지하광장
- [x] JR 서쪽 개찰구
- [x] 오다큐 백화점 입구와 서쪽 지하 개찰구
- [x] 광장 남쪽과 게이오 서쪽 출구 (위의 그림과 지도에는 아직 없음)
- [ ] 나머지 지하 구역

잘못된 곳이나 제안은 [Issues](https://github.com/choigangho/shinjuku-station/issues)에 남겨 주세요. 고칠 때 지키는 규칙은 [AGENTS.md](AGENTS.md)에 있습니다.

## 출처

- 벽, 계단, 대부분의 기둥 자리와 맨 위의 전경, 지도는 일본 국토교통성 고정도측위사회프로젝트의 [신주쿠역 주변 실내지도](https://www.geospatial.jp/ckan/dataset/mlit-indoor-shinjuku-r2)를 가공해 만들었습니다. 전경의 층 사이 간격은 보기 쉽게 벌렸습니다.
- 천장판, 조명, 간판처럼 지도에 없는 것은 스트리트뷰 사진에서 계산했거나 어림했습니다. 어느 쪽인지는 [치수 표](west-plaza-20m/README.md)에 있습니다.
- 물건의 크기는 일부만 제조사가 공개한 수치이고, 나머지는 어림한 값입니다. [크기 표](props/README.md#치수-근거)에 나누어 적었습니다.
- 역과 노선 이름은 실제 이름이고, 광고, 상품, 가게 이름은 모두 지어냈습니다.

전체 목록은 [SOURCES.md](SOURCES.md)에 있습니다. 철도 회사, 국토교통성, Google과 관계없는 개인 작품입니다.

## 라이선스

아직 정하지 않았습니다. 정하기 전까지 코드와 모형을 가져다 쓰려면 먼저 물어봐 주세요.
