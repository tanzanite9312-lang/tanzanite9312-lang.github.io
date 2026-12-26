"""content/projects/*.yml → 첫 화면 프로젝트 카드 + projects/<id>.html 소개 페이지.

사용: python scripts/build_projects.py   (PyYAML 필요)
- 파일 이름이 곧 주소입니다: content/projects/abc.yml → projects/abc.html
- 이름이 _ 로 시작하는 파일(예시 양식)은 건너뜁니다.
- 화면 캡처 assets/shot-<id>-pc.webp, assets/shot-<id>-m.webp 와
  미리보기 이미지 assets/og-<id>.jpg 는 있으면 자동으로 씁니다.
"""
import html
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "projects"
OUT = ROOT / "projects"
SITE = "https://tanzanite9312-lang.github.io"
START, END = "<!-- projects:start -->", "<!-- projects:end -->"

e = html.escape


def inline(text):
    """**굵게**, [글자](주소) 만 지원하는 아주 작은 변환기 (나머지는 그대로 이스케이프)."""
    s = e(str(text).strip(), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", lambda m: f'<a href="{e(m[2])}">{m[1]}</a>', s)
    return s


def paras(text):
    return "".join(f"<p>{inline(p)}</p>" for p in re.split(r"\n\s*\n", str(text or "").strip()) if p.strip())


def pair(item):
    """'제목: 내용' 한 줄(YAML에서는 dict) 또는 그냥 문장."""
    if isinstance(item, dict):
        (k, v), = item.items()
        return str(k), str(v)
    return "", str(item)


def flat(item):
    k, v = pair(item)
    return f"{k}: {v}" if k else v


def load():
    items = []
    for f in sorted(SRC.glob("*.yml")):
        if f.name.startswith("_"):
            continue
        try:
            d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as err:
            sys.exit(f"{f.name}: YAML 형식 오류\n{err}")
        for key in ("title", "summary", "open"):
            if not d.get(key):
                sys.exit(f"{f.name}: '{key}' 항목이 필요합니다")
        d["id"] = f.stem
        d["has_page"] = bool(d.get("why") or d.get("how"))
        items.append(d)
    items.sort(key=lambda d: (d.get("order", 999), d["id"]))
    return items


def card(d):
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in d.get("tags", []))
    page = f"projects/{d['id']}.html"
    title = f'<a href="{page}" style="color:inherit;text-decoration:none">{e(d["title"])}</a>' if d["has_page"] else e(d["title"])
    links = [f'<a class="main" href="{e(d["open"]["url"])}">{e(d["open"]["label"])}</a>']
    if d["has_page"]:
        links.append(f'<a href="{page}">만든 이야기</a>')
    if d.get("code"):
        links.append(f'<a href="{e(d["code"])}">코드</a>')
    links += [f'<a href="{e(l["url"])}">{e(l["label"])}</a>' for l in d.get("links", [])]
    joined = "\n    ".join(links)
    return f"""  <article class="card">
   <div>{tags}</div>
   <h3>{title}</h3>
   <p>{inline(d.get("card") or d["summary"])}</p>
   <div class="links">
    {joined}
   </div>
  </article>"""


def page(d, all_items):
    pid = d["id"]
    url = f"{SITE}/projects/{pid}.html"
    og = f"{SITE}/assets/og-{pid}.jpg" if (ROOT / f"assets/og-{pid}.jpg").exists() else f"{SITE}/assets/og.jpg"
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in d.get("tags", []))
    code = f'<a class="btn" href="{e(d["code"])}">코드 보기</a>' if d.get("code") else ""
    facts = "".join(f"<div><dt>{e(str(k))}</dt><dd>{e(str(v))}</dd></div>" for k, v in (d.get("facts") or {}).items())
    facts = f'<dl class="facts">{facts}</dl>' if facts else ""
    pc, m = (ROOT / f"assets/shot-{pid}-pc.webp").exists(), (ROOT / f"assets/shot-{pid}-m.webp").exists()
    shots = ""
    if pc or m:
        imgs = ""
        if pc:
            imgs += f'\n <img src="../assets/shot-{pid}-pc.webp" width="1600" height="1000" alt="{e(d["title"])} 데스크톱 화면">'
        if m:
            imgs += f'\n <img src="../assets/shot-{pid}-m.webp" width="780" height="1560" alt="{e(d["title"])} 휴대폰 화면">'
        cap = "데스크톱과 휴대폰에서 본 첫 화면" if pc and m else "첫 화면"
        shots = f'<figure class="shots{"" if pc and m else " one"}">{imgs}\n <figcaption>{cap}</figcaption>\n</figure>'

    sec = []
    if d.get("why"):
        note = f'<p class="note">{inline(d["note"])}</p>' if d.get("note") else ""
        sec.append(f"<section><h2>왜 만들었나</h2>{paras(d['why'])}{note}</section>")
    if d.get("how"):
        intro = d.get("how_intro") or "코드를 직접 짜기보다 **Claude Code와 대화하며** 만들었습니다. 무엇을 보고 싶은지 말하고, 결과를 확인하고, 이상한 점을 짚어 고치는 과정을 반복했습니다."
        steps = "".join(f"<li><b>{inline(k)}</b>{inline(v)}</li>" if k else f"<li>{inline(v)}</li>" for k, v in map(pair, d["how"]))
        sec.append(f'<section><h2>AI와 어떻게 만들었나</h2><p>{inline(intro)}</p><ol class="flow">{steps}</ol></section>')
    if d.get("features"):
        pts = "".join(f"<li>{inline(flat(x))}</li>" for x in d["features"])
        remark = f'<p class="remark">{inline(d["remark"])}</p>' if d.get("remark") else ""
        sec.append(f'<section><h2>{e(d.get("features_title") or "할 수 있는 것")}</h2><ul class="points">{pts}</ul>{remark}</section>')
    if d.get("problems"):
        les = "".join(f"<div><b>{inline(k)}</b>{inline(v)}</div>" if k else f"<div>{inline(v)}</div>" for k, v in map(pair, d["problems"]))
        sec.append(f'<section><h2>만들면서 부딪힌 문제</h2><div class="lesson">{les}</div></section>')
    if d.get("links"):
        rel = "".join(f'<a href="{e(l["url"])}"><b>{e(l["label"])}</b><small>{e(l.get("desc", ""))}</small></a>' for l in d["links"])
        sec.append(f'<section><h2>함께 보면 좋은 것</h2><div class="others">{rel}</div></section>')

    others = "".join(
        f'<a href="{q["id"]}.html"><b>{e(q["title"])}</b><small>{e(" · ".join(q.get("tags", [])))}</small></a>'
        for q in all_items if q is not d and q["has_page"])
    others = f'<section><h2>다른 프로젝트</h2><div class="others">{others}</div></section>' if others else ""
    body = "\n".join(sec)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<!-- 이 파일은 scripts/build_projects.py 가 content/projects/{pid}.yml 로 만듭니다. 직접 고치지 말고 yml을 고쳐 주세요. -->
<title>{e(d['title'])} · AI 실습 라운지</title>
<meta name="description" content="{e(d['summary'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="AI 실습 라운지">
<meta property="og:title" content="{e(d['title'])}">
<meta property="og:description" content="{e(d['summary'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/project.css">
<script>try{{const t=localStorage.getItem('hub-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<header class="top"><div class="wrap">
 <a class="brand" href="../">AI 실습 라운지</a>
 <nav class="menu" aria-label="메뉴"><a href="../#projects" aria-current="page">프로젝트</a><a href="../board.html">게시판</a><a href="../#community">방명록</a><a href="../#guide">이용 안내</a></nav>
 <button type="button" class="theme" id="theme">다크 모드</button>
</div></header>
<main class="wrap">
<a class="back" href="../#projects">← 프로젝트 목록</a>
<div>{tags}</div>
<h1>{e(d['title'])}</h1>
<p class="lead">{inline(d['summary'])}</p>
<div class="cta"><a class="btn primary" href="{e(d['open']['url'])}">{e(d['open']['label'])} ↗</a>{code}</div>
{facts}
{shots}
{body}
<div class="ask"><p>이 프로젝트에 대해 궁금한 점이나 보고 싶은 기능이 있으면 게시판에 남겨 주세요.</p><a class="btn primary" href="../board.html#write=qa">질문 남기기</a></div>
{others}
</main>
<footer><div class="wrap"><p>AI 실습 라운지 · 개인 AI 활용 프로젝트 모음</p></div></footer>
<script>{{const r=document.documentElement,b=document.getElementById('theme');
const cur=()=>r.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
const paint=()=>{{b.textContent=cur()==='dark'?'라이트 모드':'다크 모드'}};
b.addEventListener('click',()=>{{const t=cur()==='dark'?'light':'dark';r.dataset.theme=t;try{{localStorage.setItem('hub-theme',t)}}catch(e){{}}paint()}});paint()}}</script>
</body>
</html>
"""


def main():
    items = load()
    OUT.mkdir(exist_ok=True)
    keep = set()
    for d in items:
        if d["has_page"]:
            (OUT / f"{d['id']}.html").write_text(page(d, items), encoding="utf-8")
            keep.add(f"{d['id']}.html")
    # yml이 지워진 프로젝트의 페이지 정리
    for f in OUT.glob("*.html"):
        if f.name not in keep and "scripts/build_projects.py" in f.read_text(encoding="utf-8"):
            f.unlink()
    idx = ROOT / "index.html"
    s = idx.read_text(encoding="utf-8")
    if START not in s or END not in s:
        sys.exit("index.html에 projects:start / projects:end 표시가 없습니다")
    cards = "\n".join(card(d) for d in items)
    s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: f"{START}\n{cards}\n  {END}", s, flags=re.S)
    idx.write_text(s, encoding="utf-8")
    print(f"프로젝트 {len(items)}개: " + ", ".join(d["id"] for d in items))


if __name__ == "__main__":
    main()
