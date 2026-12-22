# 작업 규칙

- 스트리트뷰, 구내도, 터미널 협의회 도면, 해부도, 재개발 PDF와 이것이 들어간 비교 이미지는 커밋하지 않는다. 스트리트뷰는 눈으로 참고만 하고, 좌표를 재거나 따라 그린 결과와 텍스처를 공개 저장소에 넣지 않는다.
- 값에는 확인인지 계산인지 추정인지 적고, 출처와 가공 사실은 SOURCES.md에 더한다.
- 상표, 광고, 상품, 가게 이름은 지어낸 것만 쓴다.
- 비밀값과 개인 정보는 커밋하지 않는다. 파일은 하나하나 지정해 더한다.
- 보고는 짧고 쉬운 한국어로 한다.
- 커밋 작성자는 `choigangho <267498736+choigangho@users.noreply.github.com>`로 하고, 메시지 끝에 `Co-Authored-By: Claude <noreply@anthropic.com>`을 넣는다. 개인 이메일은 쓰지 않는다. 새로 받은 폴더에서는 `git config author.name`과 `git config author.email`을 먼저 정한다.

## 구역이 끝날 때마다

1. 보행 검사와 확인을 마친 완성본만 `python3 tools/snapshot.py <작업 폴더> <구역>`으로 가져온다. 새 구역은 `tools/snapshot.py`의 `ZONES`에 올릴 파일을 적는다.
2. 검사를 통과하면 바뀐 그림을 눈으로 확인하고, README의 표와 SOURCES.md를 고친다.
3. 구역 하나를 커밋 하나로 묶어 풀 리퀘스트를 연다. 메시지에는 만든 것, 검사 결과, 추정한 것을 적는다.
