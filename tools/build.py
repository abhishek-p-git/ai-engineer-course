#!/usr/bin/env python3
"""Builds the static site from content/*.py.

Run from the repository root:
    python3 tools/build.py

It writes plain HTML files next to this repo's assets, ready for GitHub Pages.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from content.roadmap import STAGES  # noqa: E402
from content.topics_a import TOPICS_A  # noqa: E402
from content.topics_b import TOPICS_B  # noqa: E402
from content.videos import VIDEOS  # noqa: E402
from content.companies import COMPANIES  # noqa: E402

TOPICS = TOPICS_A + TOPICS_B
TOPIC_BY_SLUG = {t["slug"]: t for t in TOPICS}
STAGE_BY_KEY = {s["key"]: s for s in STAGES}
SITE = "AI Engineer Course"
DESC = "A free, focused path to becoming an AI engineer: a week-by-week roadmap, clear notes, interview practice and hand-picked videos."

# Order topics by roadmap order
ORDERED = [TOPIC_BY_SLUG[slug] for s in STAGES for slug in s["topics"]]
assert len(ORDERED) == len(TOPICS), "every topic must belong to a stage"
for t in TOPICS:
    for v in t["videos"]:
        assert v in VIDEOS, f"unknown video {v} in {t['slug']}"

MODULE_IDS = [f"{s['key']}:{i}" for s in STAGES for i in range(len(s["modules"]))]

NAV = [
    ("roadmap.html", "Roadmap"),
    ("topics.html", "Notes"),
    ("interview.html", "Interview"),
    ("companies.html", "Companies"),
    ("videos.html", "Videos"),
]

# ---------- helpers ----------

def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    """Escape, then apply `code` and **bold**."""
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    return s


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


ICON_CHEV = '<svg class="chev" viewBox="0 0 8 13" aria-hidden="true"><path d="M1.5 1.5 6.5 6.5l-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_TICK = '<svg class="tick" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="currentColor"/><path d="m6 10.2 2.6 2.6L14 7.4" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NODE = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="m2.5 6.2 2.2 2.2 4.8-4.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_PLAY = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1.2v9.6L10.5 6z" fill="currentColor"/></svg>'
ICON_SEARCH = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m11 11 3.6 3.6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
BRAND_MARK = '<svg class="brand-mark" viewBox="0 0 22 22" aria-hidden="true"><path d="M11 3.5v15" stroke="currentColor" stroke-width="2" stroke-linecap="round" opacity=".28"/><circle cx="11" cy="4" r="3" fill="var(--signal)"/><circle cx="11" cy="11" r="3" fill="currentColor"/><circle cx="11" cy="18" r="3" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def video_row(key, base):
    v = VIDEOS[key]
    url = f"https://www.youtube.com/watch?v={v['id']}"
    thumb = f"https://i.ytimg.com/vi/{v['id']}/mqdefault.jpg"
    return f'''<li><a class="video" href="{url}" target="_blank" rel="noopener">
  <span class="thumb"><img src="{thumb}" alt="" loading="lazy" decoding="async" width="320" height="180"><span class="play">{ICON_PLAY}</span></span>
  <span><span class="video-title">{esc(v["title"])}</span>
  <span class="video-meta"><span>{esc(v["channel"])}</span><span class="tag">{esc(v["kind"])}</span></span>
  <span class="visually-hidden">(opens YouTube in a new tab)</span></span>
</a></li>'''


def layout(title, body, current=None, base="", description=DESC, extra_head="", body_class=""):
    links = "".join(
        f'<li><a href="{base}{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
        for href, label in NAV
    )
    interviewer = f'<li><a href="{base}interviewer.html"{" aria-current=\"page\"" if current == "interviewer.html" else ""}>AI interviewer<span class="soon">Soon</span></a></li>'
    full_title = SITE if title == SITE else f"{title} | {SITE}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/css/site.css">
{extra_head}</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="{base}index.html">{BRAND_MARK}<span>AI Engineer Course</span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav-links" aria-label="Menu"><span></span><span></span></button>
    <ul class="nav-links" id="nav-links">{links}{interviewer}</ul>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <span>Free and open. Your progress stays in this browser.</span>
    <span><a href="{base}roadmap.html">Roadmap</a> &nbsp; <a href="https://github.com/abhishek-p-git/ai-engineer-course">Source on GitHub</a></span>
  </div>
</footer>
<script>window.AEC = {{ modules: {json.dumps(MODULE_IDS)} }};</script>
<script src="{base}assets/js/site.js" defer></script>
</body>
</html>
'''


def render_blocks(blocks):
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append(f"<p>{inline(b)}</p>")
        elif b[0] in ("ul", "ol"):
            items = "".join(f"<li>{inline(x)}</li>" for x in b[1])
            out.append(f"<{b[0]}>{items}</{b[0]}>")
        elif b[0] == "code":
            lang, text = b[1], b[2]
            out.append(f'<div class="codeblock"><button class="copy" type="button">Copy</button><pre><code class="lang-{lang}">{esc(text)}</code></pre></div>')
        elif b[0] == "tip":
            out.append(f'<div class="tip"><p>{inline(b[1])}</p></div>')
    return "\n".join(out)


def qa_item(q, a, level):
    return f'''<details class="qa" data-level="{level.lower()}">
  <summary><span class="plus" aria-hidden="true"></span><span class="q">{inline(q)}</span><span class="lvl">{level}</span></summary>
  <div class="a"><p>{inline(a)}</p></div>
</details>'''


def write(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


# ---------- pages ----------

def home():
    track = []
    for i, s in enumerate(STAGES):
        first_topic = s["topics"][0]
        track.append(f'''<li data-stage="{s["key"]}" style="--i:{i}">
  <span class="node">{ICON_NODE}</span>
  <h3><a href="roadmap.html#{s["key"]}">{esc(s["name"])}</a></h3>
  <div class="meta"><span>{s["weeks"]} weeks</span><span data-stage-count>{len(s["modules"])} modules</span></div>
  <p>{esc(s["goal"])}</p>
</li>''')
    total_weeks = sum(s["weeks"] for s in STAGES)
    nq = sum(len(t["questions"]) for t in TOPICS)
    sections = [
        ("roadmap.html", "Roadmap", f"{len(STAGES)} stages, {len(MODULE_IDS)} modules, a project in each stage"),
        ("topics.html", "Notes", f"{len(TOPICS)} topics, written to be read in one sitting"),
        ("interview.html", "Interview questions", f"{nq} questions with model answers"),
        ("companies.html", "Company-wise prep", f"{len(COMPANIES)} companies and company types"),
        ("videos.html", "Videos", f"{len(VIDEOS)} hand-picked lectures and walkthroughs"),
    ]
    rows = "".join(f'<li><a class="row" href="{h}"><span class="row-main"><span class="row-title">{t}</span><span class="row-sub">{d}</span></span>{ICON_CHEV}</a></li>' for h, t, d in sections)
    body = f'''<section class="hero wrap">
  <h1><span class="line"><span>Become an</span></span><span class="line"><span>AI engineer.</span></span></h1>
  <p class="lede">One clear path from Python basics to shipping LLM products. About {total_weeks} weeks at ten hours a week. Free, with nothing to sign up for.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="roadmap.html">Start the roadmap</a>
    <a class="btn btn-quiet" href="interview.html">Practise interview questions</a>
  </div>
</section>

<section class="wrap home-track" aria-labelledby="path-title">
  <div class="intro">
    <h2 id="path-title">The path</h2>
    <p>Eight stages, in order. Each one ends with a small project you can put on GitHub. Tick modules off on the roadmap and this line fills in.</p>
    <div class="progress-sum"><div class="bar" data-progress><span></span></div><p class="label" data-progress-label>{len(MODULE_IDS)} modules. Tick them off as you go.</p></div>
  </div>
  <ol class="track">{"".join(track)}</ol>
</section>

<section class="section wrap" aria-labelledby="all-title">
  <div class="section-head"><div><h2 id="all-title">Everything here</h2><p>Start with the roadmap. Come back to the rest whenever you need it.</p></div></div>
  <ul class="group">{rows}</ul>
</section>

<section class="section wrap" aria-labelledby="later-title" style="padding-top:0">
  <div class="later">
    <span class="icon"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3h9A2.5 2.5 0 0 1 18 5.5v7a2.5 2.5 0 0 1-2.5 2.5H10l-4 4v-4h0A2 2 0 0 1 4 13z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></span>
    <div><h3 id="later-title">AI interviewer is coming next</h3><p>Practise a mock interview out loud and get feedback on your answers.</p></div>
    <a class="btn btn-outline" href="interviewer.html">Learn more</a>
  </div>
</section>'''
    write("index.html", layout(SITE, body, current=None))


def roadmap():
    stages = []
    for i, s in enumerate(STAGES):
        mods = "".join(
            f'<li><label><input class="check" type="checkbox" data-module="{s["key"]}:{j}"><span>{esc(m)}</span></label></li>'
            for j, m in enumerate(s["modules"])
        )
        notes = "".join(f'<a class="pill" href="notes/{slug}.html">Notes: {esc(TOPIC_BY_SLUG[slug]["title"])}</a>' for slug in s["topics"])
        vids = [k for k, v in VIDEOS.items() if v["stage"] == s["key"]]
        vid_link = f'<a class="pill" href="videos.html#v-{s["key"]}">{len(vids)} videos</a>' if vids else ""
        stages.append(f'''<li data-stage="{s["key"]}" id="{s["key"]}">
  <span class="node">{ICON_NODE}</span>
  <div class="stage-card" style="padding-left:0">
    <h2>{esc(s["name"])}</h2>
    <div class="meta"><span>Stage {i + 1} of {len(STAGES)}</span><span>{s["weeks"]} weeks</span><span data-stage-count>{len(s["modules"])} modules</span></div>
    <p class="goal">{esc(s["goal"])}</p>
    <ul class="checklist">{mods}</ul>
    <p class="project"><strong>Stage project</strong>{esc(s["project"])}</p>
    <div class="stage-links">{notes}{vid_link}</div>
  </div>
</li>''')
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">The roadmap</h1>
  <p class="lede page-enter-2">The full syllabus in order. Each stage builds on the one before, so resist skipping ahead. Tick modules as you finish them; your progress is saved on this device only.</p>
</div>
<div class="sticky-progress"><div class="wrap"><div class="bar" data-progress><span></span></div><span class="label" data-progress-label>{len(MODULE_IDS)} modules</span><button class="linkish" type="button" data-reset>Reset</button></div></div>
<div class="wrap roadmap page-enter-3">
  <ol class="track">{"".join(stages)}</ol>
</div>'''
    write("roadmap.html", layout("Roadmap", body, current="roadmap.html", description="The complete AI engineer syllabus in eight stages, with modules, projects and progress tracking."))


def topics_index():
    groups = []
    for s in STAGES:
        rows = "".join(
            f'''<li data-topic="{t}"><a class="row" href="notes/{t}.html"><span class="row-main"><span class="row-title">{esc(TOPIC_BY_SLUG[t]["title"])}</span><span class="row-sub">{esc(TOPIC_BY_SLUG[t]["summary"])}</span></span><span class="row-end">{ICON_TICK}<span>{TOPIC_BY_SLUG[t]["hours"]} h</span></span>{ICON_CHEV}</a></li>'''
            for t in s["topics"]
        )
        groups.append(f'<section class="qa-group"><h2>{esc(s["name"])}</h2><ul class="group">{rows}</ul></section>')
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Notes</h1>
  <p class="lede page-enter-2">Every topic uses the same layout: why it matters, the core ideas, common mistakes, a self-check, videos and interview questions.</p>
</div>
<div class="wrap read page-enter-3" style="padding-bottom:96px">{"".join(groups)}</div>'''
    write("topics.html", layout("Notes", body, current="topics.html", description="Study notes for every AI engineering topic, from Python to system design."))


def note_page(idx, t):
    stage = STAGE_BY_KEY[t["stage"]]
    sec_html, toc = [], []
    for h, blocks in t["sections"]:
        sid = slugify(h)
        toc.append((sid, h))
        sec_html.append(f'<section><h2 id="{sid}">{esc(h)}</h2>{render_blocks(blocks)}</section>')
    toc += [("mistakes", "Common mistakes"), ("check", "Check yourself")]
    if t["videos"]:
        toc.append(("watch", "Watch"))
    toc.append(("practise", "Interview practice"))
    pitfalls = "".join(f"<li>{inline(p)}</li>" for p in t["pitfalls"])
    checks = "".join(f"<li>{inline(c)}</li>" for c in t["checks"])
    vids = "".join(video_row(k, "../") for k in t["videos"])
    qas = "".join(qa_item(*q) for q in t["questions"][:4])
    prev_t = ORDERED[idx - 1] if idx > 0 else None
    next_t = ORDERED[idx + 1] if idx < len(ORDERED) - 1 else None
    pager = '<nav class="pager" aria-label="Next and previous topics">'
    if prev_t:
        pager += f'<a href="{prev_t["slug"]}.html"><small>Previous</small><strong>{esc(prev_t["title"])}</strong></a>'
    if next_t:
        pager += f'<a class="next" href="{next_t["slug"]}.html"><small>Next</small><strong>{esc(next_t["title"])}</strong></a>'
    pager += "</nav>"
    toc_html = "".join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h in toc)
    body = f'''<div class="read-progress" aria-hidden="true"></div>
<div class="wrap">
  <header class="note-head page-enter">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="../topics.html">Notes</a><span aria-hidden="true">/</span><a href="../roadmap.html#{stage["key"]}">{esc(stage["name"])}</a></nav>
    <h1>{esc(t["title"])}</h1>
    <p class="lede">{esc(t["summary"])}</p>
    <div class="facts"><span><b>{t["hours"]} hours</b> of study</span><span><b>{len(t["videos"])}</b> video{"s" if len(t["videos"]) != 1 else ""}</span><span><b>{len(t["questions"])}</b> interview questions</span>
    <button class="btn btn-outline mark-btn" type="button" data-mark="{t["slug"]}" aria-pressed="false" style="min-height:36px;padding:4px 14px;font-size:var(--step--1)">Mark as studied</button></div>
  </header>
  <div class="note-layout">
    <article class="prose read page-enter-2" data-article>
      <div class="why"><h2>Why it matters</h2><p>{inline(t["why"])}</p></div>
      {"".join(sec_html)}
      <section><h2 id="mistakes">Common mistakes</h2><ul>{pitfalls}</ul></section>
      <section><h2 id="check">Check yourself</h2><p class="muted">You know this topic when you can:</p><ul>{checks}</ul></section>
      {f'<section><h2 id="watch">Watch</h2><ul class="videos">{vids}</ul></section>' if vids else ""}
      <section><h2 id="practise">Interview practice</h2><p class="muted">Try answering out loud before you open each one.</p><div>{qas}</div>
      <p style="margin-top:18px"><a href="../interview.html?topic={t["slug"]}">All {len(t["questions"])} questions on this topic</a></p></section>
      {pager}
    </article>
    <aside class="toc" aria-label="On this page"><p>On this page</p><ol>{toc_html}</ol></aside>
  </div>
</div>'''
    write(f"notes/{t['slug']}.html", layout(t["title"], body, current="topics.html", base="../", description=t["summary"]))


def interview():
    chips = '<button type="button" data-filter-topic="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button type="button" data-filter-topic="{t["slug"]}" aria-pressed="false">{esc(t["title"])}</button>' for t in ORDERED
    )
    groups = "".join(
        f'<section class="qa-group" data-group="{t["slug"]}"><h2><a href="notes/{t["slug"]}.html" style="color:inherit">{esc(t["title"])}</a></h2>{"".join(qa_item(*q) for q in t["questions"])}</section>'
        for t in ORDERED
    )
    nq = sum(len(t["questions"]) for t in TOPICS)
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Interview questions</h1>
  <p class="lede page-enter-2">{nq} questions asked in AI and ML engineering interviews, with short model answers. Answer out loud first, then open the answer to compare.</p>
</div>
<div class="wrap page-enter-3" style="padding-bottom:96px">
  <div class="toolbar">
    <label class="search"><span class="visually-hidden">Search questions</span>{ICON_SEARCH}<input id="q-search" type="search" placeholder="Search questions" autocomplete="off"></label>
    <div class="segmented" role="group" aria-label="Difficulty">
      <button type="button" data-filter-level="all" aria-pressed="true">All</button>
      <button type="button" data-filter-level="easy" aria-pressed="false">Easy</button>
      <button type="button" data-filter-level="medium" aria-pressed="false">Medium</button>
      <button type="button" data-filter-level="hard" aria-pressed="false">Hard</button>
    </div>
  </div>
  <div class="chips" role="group" aria-label="Topic">{chips}</div>
  <div class="section-head" style="margin-bottom:8px"><span class="muted" data-count aria-live="polite">{nq} questions</span><button class="linkish" type="button" data-expand>Show all answers</button></div>
  <div class="read" data-qa style="max-width:820px">{groups}<p class="empty" data-empty hidden>No questions match. Try fewer words or another topic.</p></div>
</div>'''
    write("interview.html", layout("Interview questions", body, current="interview.html", description=f"{nq} AI engineering interview questions with model answers, filterable by topic and difficulty."))


def companies():
    jump = "".join(f'<a class="pill" href="#{c["key"]}">{esc(c["name"].split(" (")[0])}</a>' for c in COMPANIES)
    blocks = []
    for c in COMPANIES:
        focus = "".join(f"<li>{esc(f)}</li>" for f in c["focus"])
        qs = "".join(f"<li>{esc(q)}</li>" for q in c["questions"])
        blocks.append(f'''<section class="company" id="{c["key"]}">
  <div><h2>{esc(c["name"])}</h2><p class="kind">{esc(c["kind"])}</p></div>
  <div>
    <p class="format">{esc(c["format"])}</p>
    <ul class="focus" aria-label="Focus areas">{focus}</ul>
    <h3 style="font-size:var(--step-0);margin-bottom:6px">Practice questions</h3>
    <ol class="qlist">{qs}</ol>
  </div>
</section>''')
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Company-wise prep</h1>
  <p class="lede page-enter-2">What different employers tend to focus on, with practice questions in the same spirit.</p>
</div>
<div class="wrap page-enter-3" style="padding-bottom:96px">
  <div class="notice"><p>These are representative practice questions based on themes candidates commonly describe in public interview write-ups. They are not official or leaked questions, and every team runs interviews differently. Check the job post and ask your recruiter what each round covers.</p></div>
  <div class="jump"><div class="stage-links" style="margin:0">{jump}</div></div>
  {"".join(blocks)}
</div>'''
    write("companies.html", layout("Company-wise prep", body, current="companies.html", description="AI engineer interview preparation by company: focus areas and representative practice questions."))


def videos():
    chips = '<button type="button" data-filter-stage="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-filter-stage="{s["key"]}" aria-pressed="false">{esc(s["name"])}</button>' for s in STAGES
    )
    groups = []
    for s in STAGES:
        keys = [k for k, v in VIDEOS.items() if v["stage"] == s["key"]]
        if not keys:
            continue
        groups.append(f'<section class="qa-group" data-vgroup="{s["key"]}" id="v-{s["key"]}"><h2>{esc(s["name"])}</h2><ul class="videos">{"".join(video_row(k, "") for k in keys)}</ul></section>')
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Videos</h1>
  <p class="lede page-enter-2">{len(VIDEOS)} free lectures and build-alongs, grouped by stage. Every link was checked by hand. Videos open on YouTube.</p>
</div>
<div class="wrap page-enter-3" style="padding-bottom:96px">
  <div class="chips" role="group" aria-label="Stage">{chips}</div>
  <div class="read" data-videos style="max-width:820px">{"".join(groups)}</div>
</div>'''
    write("videos.html", layout("Videos", body, current="videos.html", description="Hand-picked free YouTube lectures for every stage of the AI engineer roadmap."))


def interviewer():
    body = '''<div class="wrap page-head">
  <h1 class="page-enter">AI interviewer</h1>
  <p class="lede page-enter-2">A mock interview you can take out loud, with feedback on each answer. It is coming in a later release.</p>
</div>
<div class="wrap read page-enter-3" style="padding-bottom:96px">
  <h2 style="font-size:var(--step-1);margin-bottom:12px">What it will do</h2>
  <ul class="list-plain">
    <li>Pick a topic or a company and get questions in that style.</li>
    <li>Answer by voice or by typing, then get specific, kind feedback.</li>
    <li>See which topics to revisit, linked straight to the notes.</li>
  </ul>
  <p style="margin-top:32px">Until then, the <a href="interview.html">interview questions</a> page works well for practice: read a question, answer it out loud, then open the model answer.</p>
</div>'''
    write("interviewer.html", layout("AI interviewer", body, current="interviewer.html", description="A mock AI interviewer is coming soon to AI Engineer Course."))


def not_found():
    body = '''<div class="wrap page-head" style="padding-bottom:120px">
  <h1>This page isn't here.</h1>
  <p class="lede">The link may be old or mistyped. The roadmap is a good place to start again.</p>
  <p style="margin-top:28px"><a class="btn btn-primary" href="/ai-engineer-course/roadmap.html">Open the roadmap</a></p>
</div>'''
    write("404.html", layout("Page not found", body, base="/ai-engineer-course/"))


def favicon():
    write("assets/favicon.svg", '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#1d1d1f"/><path d="M16 7v18" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".3"/><circle cx="16" cy="8" r="3.4" fill="#4da3ff"/><circle cx="16" cy="16" r="3.4" fill="#fff"/><circle cx="16" cy="24" r="3" fill="none" stroke="#fff" stroke-width="1.8"/></svg>''')


if __name__ == "__main__":
    home(); roadmap(); topics_index(); interview(); companies(); videos(); interviewer(); not_found(); favicon()
    for i, t in enumerate(ORDERED):
        note_page(i, t)
    print(f"Built {8 + len(ORDERED)} pages, {len(MODULE_IDS)} modules, {sum(len(t['questions']) for t in TOPICS)} questions, {len(VIDEOS)} videos.")
