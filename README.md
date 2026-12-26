# AI 실습 라운지

AI 실습 자료와 직접 만든 프로젝트를 모아 두고, AI 소식과 질문을 자유롭게 나누는 공간입니다.

**사이트:** https://tanzanite9312-lang.github.io/

| 경로 | 내용 |
| --- | --- |
| `index.html` | 첫 화면 (프로젝트 · AI 정보 · 커뮤니티 · 방명록 · 이용 안내) |
| `content/projects/*.yml` | **프로젝트 내용 원본.** 첫 화면 카드와 소개 페이지가 여기서 만들어짐 |
| `projects/*.html` | 프로젝트별 소개 페이지 (자동 생성, 직접 고치지 않음) |
| `scripts/build_projects.py` | yml → 카드 · 소개 페이지. `.github/workflows/projects.yml`이 yml을 올리면 자동 실행 |
| `assets/` | 소개 페이지 화면 캡처(`shot-*.webp`), 링크 미리보기 이미지(`og*.jpg`, 1200×630), `project.css` |
| `board.html` | 사이트 안 게시판: 분류 탭 · 검색 · 글 보기 · 댓글(giscus) · 글쓰기 |
| `data/board.json` | 게시판 글 전체(최근 100개, 방명록 제외). `.github/workflows/discussions.yml`이 글·댓글이 올라올 때와 매시간 갱신 |
| `data/categories.json` | 게시판 분류와 giscus 연결값 (같은 workflow가 기록) |

## 커뮤니티

- **게시판:** 글은 이 저장소의 GitHub Discussions에 저장되고, 사이트의 `board.html`에서 읽고 댓글을 씁니다. 새 글은 사이트의 글쓰기 화면에서 쓴 내용이 채워진 GitHub 등록 화면을 열어 등록합니다
- **방명록:** 사이트에 giscus로 붙인 게시판 글 하나
- **오픈채팅:** 보류. 만들면 `index.html`의 `CFG.kakao`에 링크를 넣으면 입장 버튼이 나타납니다

## 설정값 바꾸기

`index.html` 맨 아래 `CFG`에 저장소, giscus 값(repo id, 방명록 category id), 오픈채팅 주소가 있습니다. 비어 있는 값(`__…__`)은 해당 버튼이 숨겨집니다.

## 링크 미리보기

카카오톡 · 문자 등으로 주소를 보내면 `og:` 메타 태그의 제목 · 설명 · 이미지가 카드로 뜹니다. 카카오톡은 미리보기를 한동안 저장해 두므로, 이미지를 바꾼 뒤 예전 카드가 보이면 카카오 개발자 사이트의 '공유 디버거'에서 캐시를 지울 수 있습니다.

## 새 프로젝트 추가하기

1. `content/projects/_예시.yml`을 복사해 영어 이름으로 저장합니다. 예: `content/projects/my-bot.yml`
2. 제목(`title`), 한 줄 설명(`summary`), 링크(`open`)만 채워도 첫 화면에 카드가 생깁니다. `why`(왜 만들었나), `how`(만든 과정)를 채우면 소개 페이지 `projects/my-bot.html`도 생깁니다.
3. GitHub에 올리면(웹이나 앱에서 파일 추가 · 수정도 OK) 1~2분 뒤 사이트에 반영됩니다.
4. (선택) 화면 캡처 `assets/shot-my-bot-pc.webp` · `assets/shot-my-bot-m.webp`, 공유 카드 이미지 `assets/og-my-bot.jpg`(1200×630)를 올리면 자동으로 붙습니다.

순서는 `order` 숫자로 정합니다(작을수록 앞). 프로젝트를 내리려면 yml 파일을 지우면 카드와 페이지가 같이 사라집니다. 내 컴퓨터에서 미리 보려면 `pip install pyyaml && python scripts/build_projects.py`.
