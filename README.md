# AI 실습 라운지

AI 실습 자료와 직접 만든 프로젝트를 모아 두고, AI 소식과 질문을 자유롭게 나누는 공간입니다.

**사이트:** https://tanzanite9312-lang.github.io/

| 경로 | 내용 |
| --- | --- |
| `index.html` | 사이트 한 장 (프로젝트 · AI 정보 · 커뮤니티 · 이용 안내) |
| `data/discussions.json` | 게시판 'AI 정보' 최신 글 목록. `.github/workflows/discussions.yml`이 매시간, 그리고 글이 올라올 때 갱신 |

## 커뮤니티

- **게시판:** 이 저장소의 GitHub Discussions (질문 · AI 정보 · 자유게시판 · 만든 것 자랑 · 방명록)
- **방명록:** 사이트에 giscus로 붙인 게시판 글 하나
- **오픈채팅:** 보류. 만들면 `index.html`의 `CFG.kakao`에 링크를 넣으면 입장 버튼이 나타납니다

## 설정값 바꾸기

`index.html` 맨 아래 `CFG`에 저장소, giscus 값(repo id, 방명록 category id), 오픈채팅 주소가 있습니다. 비어 있는 값(`__…__`)은 해당 버튼이 숨겨집니다.
