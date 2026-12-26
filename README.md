# AI 실습 라운지

AI 실습 자료와 직접 만든 프로젝트를 모아 두고, AI 소식과 질문을 자유롭게 나누는 공간입니다.

**사이트:** https://tanzanite9312-lang.github.io/

| 경로 | 내용 |
| --- | --- |
| `index.html` | 첫 화면 (프로젝트 · AI 정보 · 커뮤니티 · 방명록 · 이용 안내) |
| `board.html` | 사이트 안 게시판: 분류 탭 · 검색 · 글 보기 · 댓글(giscus) · 글쓰기 |
| `data/board.json` | 게시판 글 전체(최근 100개, 방명록 제외). `.github/workflows/discussions.yml`이 글·댓글이 올라올 때와 매시간 갱신 |
| `data/categories.json` | 게시판 분류와 giscus 연결값 (같은 workflow가 기록) |

## 커뮤니티

- **게시판:** 글은 이 저장소의 GitHub Discussions에 저장되고, 사이트의 `board.html`에서 읽고 댓글을 씁니다. 새 글은 사이트의 글쓰기 화면에서 쓴 내용이 채워진 GitHub 등록 화면을 열어 등록합니다
- **방명록:** 사이트에 giscus로 붙인 게시판 글 하나
- **오픈채팅:** 보류. 만들면 `index.html`의 `CFG.kakao`에 링크를 넣으면 입장 버튼이 나타납니다

## 설정값 바꾸기

`index.html` 맨 아래 `CFG`에 저장소, giscus 값(repo id, 방명록 category id), 오픈채팅 주소가 있습니다. 비어 있는 값(`__…__`)은 해당 버튼이 숨겨집니다.
