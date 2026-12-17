#!/usr/bin/env python3
"""Builds the static site from content/.

Run from the repository root:
    python3 tools/build.py

The site has two tracks, each in its own folder:
    applied/  Applied AI engineer (building products on top of models, no ML)
    ml/       AI/ML engineer (maths, classical ML, deep learning, then LLMs)
The root index.html lets people pick a track. Old single-track URLs at the
root redirect to the AI/ML track so existing links keep working.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from content.ml import roadmap as ml_roadmap, topics_a as ml_a, topics_b as ml_b, videos as ml_videos, companies as ml_companies  # noqa: E402
from content.applied import roadmap as ap_roadmap, topics_a as ap_a, topics_b as ap_b, topics_c as ap_c, videos as ap_videos, companies as ap_companies  # noqa: E402

SITE = "AI Engineer Course"
DESC = "A free, focused path to becoming an AI engineer: two tracks, each with a roadmap, clear notes, interview practice and company-wise prep."
REPO = "https://github.com/abhishek-p-git/ai-engineer-course"
PAGES = ["roadmap.html", "topics.html", "interview.html", "companies.html", "videos.html"]
NAV = [
    ("roadmap.html", "Roadmap"),
    ("topics.html", "Notes"),
    ("interview.html", "Interview"),
    ("companies.html", "Companies"),
    ("videos.html", "Videos"),
]


class Track:
    def __init__(self, key, folder, name, short, storage, hero, lede, pitch, who, roadmap, topics, videos, companies, interview_lede, path_copy):
        self.key, self.folder, self.name, self.short, self.storage = key, folder, name, short, storage
        self.hero, self.lede, self.pitch, self.who = hero, lede, pitch, who
        self.STAGES = roadmap.STAGES
        self.TOPICS = topics
        self.VIDEOS = videos.VIDEOS
        self.COMPANIES = companies.COMPANIES
        self.interview_lede, self.path_copy = interview_lede, path_copy
        self.by_slug = {t["slug"]: t for t in topics}
        self.stage_by_key = {s["key"]: s for s in self.STAGES}
        self.ordered = [self.by_slug[slug] for s in self.STAGES for slug in s["topics"]]
        assert len(self.ordered) == len(topics), f"{key}: every topic must belong to a stage"
        for t in topics:
            for v in t["videos"]:
                assert v in self.VIDEOS, f"{key}: unknown video {v} in {t['slug']}"
        self.modules = [f"{s['key']}:{i}" for s in self.STAGES for i in range(len(s["modules"]))]
        self.weeks = sum(s["weeks"] for s in self.STAGES)
        self.nq = sum(len(t["questions"]) for t in topics)


APPLIED = Track(
    key="applied", folder="applied", name="Applied AI engineer", short="Applied AI", storage="aec-applied-v1",
    hero=("Applied AI", "engineer."),
    lede="Build products on top of language models: APIs, prompting, LangChain, RAG, agents with LangGraph, MCP and A2A, evals, guardrails and shipping on AWS Bedrock. No model training and no heavy maths.",
    pitch="Build real products with language models. RAG, agents, MCP, evals, guardrails and Bedrock.",
    who=["You want to build AI features and products, not train models.",
         "You already write code, or are happy to learn Python and web APIs first.",
         "Job titles: applied AI engineer, GenAI engineer, AI product engineer, LLM engineer."],
    roadmap=ap_roadmap, topics=ap_a.TOPICS_A + ap_b.TOPICS_B + ap_c.TOPICS_C, videos=ap_videos, companies=ap_companies,
    interview_lede="asked in applied AI and GenAI engineering interviews",
    path_copy="Eight stages, in order, with no model training anywhere. Each one ends with a small project you can put on GitHub. Tick modules off on the roadmap and this line fills in.",
)
ML = Track(
    key="ml", folder="ml", name="AI/ML engineer", short="AI/ML", storage="aec-progress-v1",
    hero=("AI/ML", "engineer."),
    lede="The deeper path: Python and maths, classical machine learning, deep learning and transformers, then LLM apps, agents and fine-tuning.",
    pitch="Understand and train models too. Maths, classical ML, deep learning, then LLMs.",
    who=["You want to understand how models work and train or fine-tune them.",
         "You are comfortable with some maths: linear algebra, probability, calculus.",
         "Job titles: AI/ML engineer, machine learning engineer, applied scientist."],
    roadmap=ml_roadmap, topics=ml_a.TOPICS_A + ml_b.TOPICS_B, videos=ml_videos, companies=ml_companies,
    interview_lede="asked in AI and ML engineering interviews",
    path_copy="Eight stages, in order. Each one ends with a small project you can put on GitHub. Tick modules off on the roadmap and this line fills in.",
)
TRACKS = [APPLIED, ML]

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


ICON_LIST = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 5h10M3 9.5h10M3 14h6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M13 12v6l4.5-3z" fill="currentColor"/></svg>'


def video_row(v):
    if "list" in v:
        url = f"https://www.youtube.com/playlist?list={v['list']}"
        thumb = f'<span class="thumb thumb-list"><span class="list-icon">{ICON_LIST}</span><span class="list-count">{v["count"]} videos</span></span>'
    else:
        url = f"https://www.youtube.com/watch?v={v['id']}"
        thumb = f'<span class="thumb"><img src="https://i.ytimg.com/vi/{v["id"]}/mqdefault.jpg" alt="" loading="lazy" decoding="async" width="320" height="180"><span class="play">{ICON_PLAY}</span></span>'
    return f'''<li><a class="video" href="{url}" target="_blank" rel="noopener">
  {thumb}
  <span><span class="video-title">{esc(v["title"])}</span>
  <span class="video-meta"><span>{esc(v["channel"])}</span><span class="tag">{esc(v["kind"])}</span></span>
  <span class="visually-hidden">(opens YouTube in a new tab)</span></span>
</a></li>'''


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



# ---------- layout ----------

def layout(title, body, *, depth=0, track=None, current=None, description=DESC, page_data=None):
    """depth: folders below the site root (0 root, 1 track page, 2 note page)."""
    root = "../" * depth
    if track:
        tbase = "../" * (depth - 1)
        links = "".join(
            f'<li><a href="{tbase}{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
            for href, label in NAV
        )
        switch = f'<a class="track-tag" href="{root}index.html" title="Switch track"><span class="visually-hidden">Current track: </span>{track.short}</a>'
        foot_links = f'<a href="{tbase}roadmap.html">Roadmap</a> &nbsp; <a href="{root}index.html">Switch track</a>'
        data = {"key": track.storage, "modules": track.modules}
    else:
        links = "".join(
            f'<li><a href="{root}{t.folder}/index.html"{" aria-current=\"page\"" if current == t.key else ""}>{t.name}</a></li>'
            for t in TRACKS
        )
        switch = ""
        foot_links = ""
        data = page_data or {}
    interviewer = f'<li><a href="{root}interviewer.html"{" aria-current=\"page\"" if current == "interviewer.html" else ""}>AI interviewer<span class="soon">Soon</span></a></li>'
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
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap">
    <div class="brand-wrap"><a class="brand" href="{root}index.html">{BRAND_MARK}<span>AI Engineer Course</span></a>{switch}</div>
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
    <span>{foot_links}{" &nbsp; " if foot_links else ""}<a href="{REPO}">Source on GitHub</a></span>
  </div>
</footer>
<script>window.AEC = {json.dumps(data)};</script>
<script src="{root}assets/js/site.js" defer></script>
</body>
</html>
'''


# ---------- root pages ----------

def chooser():
    cards = []
    for t in TRACKS:
        who = "".join(f"<li>{esc(w)}</li>" for w in t.who)
        cards.append(f'''<article class="choice" data-track-card data-key="{t.storage}" data-modules='{esc(json.dumps(t.modules))}'>
  <h2><a href="{t.folder}/index.html">{esc(t.name)}</a></h2>
  <p class="choice-pitch">{esc(t.pitch)}</p>
  <dl class="choice-facts">
    <div><dt>Length</dt><dd>{t.weeks} weeks</dd></div>
    <div><dt>Stages</dt><dd>{len(t.STAGES)}</dd></div>
    <div><dt>Notes</dt><dd>{len(t.TOPICS)}</dd></div>
    <div><dt>Questions</dt><dd>{t.nq}</dd></div>
  </dl>
  <ul class="choice-who">{who}</ul>
  <div class="progress-sum"><div class="bar" data-progress><span></span></div><p class="label" data-progress-label>{len(t.modules)} modules</p></div>
  <a class="btn {"btn-primary" if t is APPLIED else "btn-outline"}" href="{t.folder}/index.html">Open {esc(t.short)} track</a>
</article>''')
    body = f'''<section class="hero wrap">
  <h1><span class="line"><span>Become an</span></span><span class="line"><span>AI engineer.</span></span></h1>
  <p class="lede">Two clear paths, depending on the job you want. Each has a week-by-week roadmap, notes, interview questions and company-wise prep. Free, with nothing to sign up for.</p>
</section>

<section class="wrap choices" aria-label="Choose a track">{"".join(cards)}</section>

<section class="section wrap" aria-labelledby="diff-title">
  <div class="section-head"><div><h2 id="diff-title">How the two tracks differ</h2><p>Both end with you shipping LLM products. The AI/ML track gets there through the models themselves.</p></div></div>
  <div class="compare" role="table" aria-label="Track comparison">
    <div class="compare-row compare-headrow" role="row"><span role="columnheader"></span><span role="columnheader">Applied AI</span><span role="columnheader">AI/ML</span></div>
    <div class="compare-row" role="row"><span role="rowheader">Maths</span><span role="cell">Not needed</span><span role="cell">Linear algebra, probability, calculus</span></div>
    <div class="compare-row" role="row"><span role="rowheader">Training models</span><span role="cell">None. You use models through APIs</span><span role="cell">Classical ML, deep learning, fine-tuning</span></div>
    <div class="compare-row" role="row"><span role="rowheader">Main skills</span><span role="cell">APIs, prompting, RAG, agents, evals, shipping</span><span role="cell">Modelling, transformers, plus RAG and agents</span></div>
    <div class="compare-row" role="row"><span role="rowheader">Typical roles</span><span role="cell">Applied AI, GenAI, AI product engineer</span><span role="cell">ML engineer, AI/ML engineer, applied scientist</span></div>
  </div>
  <p class="muted" style="margin-top:16px">You can switch at any time. Progress is saved separately for each track.</p>
</section>

<section class="section wrap" aria-labelledby="later-title" style="padding-top:0">
  <div class="later">
    <span class="icon"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3h9A2.5 2.5 0 0 1 18 5.5v7a2.5 2.5 0 0 1-2.5 2.5H10l-4 4v-4h0A2 2 0 0 1 4 13z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></span>
    <div><h3 id="later-title">AI interviewer is coming next</h3><p>Practise a mock interview out loud and get feedback on your answers.</p></div>
    <a class="btn btn-outline" href="interviewer.html">Learn more</a>
  </div>
</section>'''
    write("index.html", layout(SITE, body))


def interviewer():
    body = '''<div class="wrap page-head">
  <h1 class="page-enter">AI interviewer</h1>
  <p class="lede page-enter-2">A mock interview you can take out loud, with feedback on each answer. It is coming in a later release.</p>
</div>
<div class="wrap read page-enter-3" style="padding-bottom:96px">
  <h2 style="font-size:var(--step-1);margin-bottom:12px">What it will do</h2>
  <ul class="list-plain">
    <li>Pick a track, a topic or a company and get questions in that style.</li>
    <li>Answer by voice or by typing, then get specific, kind feedback.</li>
    <li>See which topics to revisit, linked straight to the notes.</li>
  </ul>
  <p style="margin-top:32px">Until then, the interview questions pages work well for practice: read a question, answer it out loud, then open the model answer. Try the <a href="applied/interview.html">applied AI questions</a> or the <a href="ml/interview.html">AI/ML questions</a>.</p>
</div>'''
    write("interviewer.html", layout("AI interviewer", body, current="interviewer.html", description="A mock AI interviewer is coming soon to AI Engineer Course."))


def not_found():
    body = '''<div class="wrap page-head" style="padding-bottom:120px">
  <h1>This page isn't here.</h1>
  <p class="lede">The link may be old or mistyped. Pick a track to start again.</p>
  <p class="hero-actions" style="margin-top:28px"><a class="btn btn-primary" href="/ai-engineer-course/applied/index.html">Applied AI engineer</a><a class="btn btn-outline" href="/ai-engineer-course/ml/index.html">AI/ML engineer</a></p>
</div>'''
    page = layout("Page not found", body)
    # 404 is served from any path, so use absolute links.
    page = page.replace('href="index.html"', 'href="/ai-engineer-course/index.html"').replace('href="interviewer.html"', 'href="/ai-engineer-course/interviewer.html"')
    page = page.replace('href="assets/', 'href="/ai-engineer-course/assets/').replace('src="assets/', 'src="/ai-engineer-course/assets/')
    for t in TRACKS:
        page = page.replace(f'href="{t.folder}/index.html"', f'href="/ai-engineer-course/{t.folder}/index.html"')
    write("404.html", page)


def redirect(path, target):
    """Old single-track URL -> its AI/ML track page, keeping ?query and #hash."""
    write(path, f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved | {SITE}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{target}">
<script>location.replace("{target}" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body><p>This page moved to the <a href="{target}">AI/ML engineer track</a>.</p></body>
</html>
''')


def favicon():
    write("assets/favicon.svg", '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#1d1d1f"/><path d="M16 7v18" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".3"/><circle cx="16" cy="8" r="3.4" fill="#4da3ff"/><circle cx="16" cy="16" r="3.4" fill="#fff"/><circle cx="16" cy="24" r="3" fill="none" stroke="#fff" stroke-width="1.8"/></svg>''')


# ---------- track pages ----------

def track_home(T):
    track = []
    for i, s in enumerate(T.STAGES):
        track.append(f'''<li data-stage="{s["key"]}" style="--i:{i}">
  <span class="node">{ICON_NODE}</span>
  <h3><a href="roadmap.html#{s["key"]}">{esc(s["name"])}</a></h3>
  <div class="meta"><span>{s["weeks"]} weeks</span><span data-stage-count>{len(s["modules"])} modules</span></div>
  <p>{esc(s["goal"])}</p>
</li>''')
    nlists = sum(1 for v in T.VIDEOS.values() if "list" in v)
    vid_sub = (f"{len(T.VIDEOS)} picks, including {nlists} full playlists" if nlists else f"{len(T.VIDEOS)} hand-picked lectures and walkthroughs") if T.VIDEOS else "Being chosen now. They will appear here soon"
    sections = [
        ("roadmap.html", "Roadmap", f"{len(T.STAGES)} stages, {len(T.modules)} modules, a project in each stage"),
        ("topics.html", "Notes", f"{len(T.TOPICS)} topics, written to be read in one sitting"),
        ("interview.html", "Interview questions", f"{T.nq} questions with model answers"),
        ("companies.html", "Company-wise prep", f"{len(T.COMPANIES)} companies and company types"),
        ("videos.html", "Videos", vid_sub),
    ]
    rows = "".join(f'<li><a class="row" href="{h}"><span class="row-main"><span class="row-title">{t}</span><span class="row-sub">{d}</span></span>{ICON_CHEV}</a></li>' for h, t, d in sections)
    other = ML if T is APPLIED else APPLIED
    body = f'''<section class="hero wrap">
  <h1><span class="line"><span>{esc(T.hero[0])}</span></span><span class="line"><span>{esc(T.hero[1])}</span></span></h1>
  <p class="lede">{esc(T.lede)} About {T.weeks} weeks at ten hours a week.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="roadmap.html">Start the roadmap</a>
    <a class="btn btn-quiet" href="interview.html">Practise interview questions</a>
  </div>
</section>

<section class="wrap home-track" aria-labelledby="path-title">
  <div class="intro">
    <h2 id="path-title">The path</h2>
    <p>{esc(T.path_copy)}</p>
    <div class="progress-sum"><div class="bar" data-progress><span></span></div><p class="label" data-progress-label>{len(T.modules)} modules. Tick them off as you go.</p></div>
  </div>
  <ol class="track">{"".join(track)}</ol>
</section>

<section class="section wrap" aria-labelledby="all-title">
  <div class="section-head"><div><h2 id="all-title">Everything in this track</h2><p>Start with the roadmap. Come back to the rest whenever you need it.</p></div></div>
  <ul class="group">{rows}</ul>
  <p class="muted" style="margin-top:20px">Looking for the other path? Open the <a href="../{other.folder}/index.html">{esc(other.name)} track</a>.</p>
</section>'''
    write(f"{T.folder}/index.html", layout(T.name, body, depth=1, track=T, description=f"{T.name} track: {T.lede}"))


def roadmap(T):
    stages = []
    for i, s in enumerate(T.STAGES):
        mods = "".join(
            f'<li><label><input class="check" type="checkbox" data-module="{s["key"]}:{j}"><span>{esc(m)}</span></label></li>'
            for j, m in enumerate(s["modules"])
        )
        notes = "".join(f'<a class="pill" href="notes/{slug}.html">Notes: {esc(T.by_slug[slug]["title"])}</a>' for slug in s["topics"])
        vids = [k for k, v in T.VIDEOS.items() if v["stage"] == s["key"]]
        vid_link = f'<a class="pill" href="videos.html#v-{s["key"]}">{len(vids)} videos</a>' if vids else ""
        stages.append(f'''<li data-stage="{s["key"]}" id="{s["key"]}">
  <span class="node">{ICON_NODE}</span>
  <div class="stage-card" style="padding-left:0">
    <h2>{esc(s["name"])}</h2>
    <div class="meta"><span>Stage {i + 1} of {len(T.STAGES)}</span><span>{s["weeks"]} weeks</span><span data-stage-count>{len(s["modules"])} modules</span></div>
    <p class="goal">{esc(s["goal"])}</p>
    <ul class="checklist">{mods}</ul>
    <p class="project"><strong>Stage project</strong>{esc(s["project"])}</p>
    <div class="stage-links">{notes}{vid_link}</div>
  </div>
</li>''')
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">The roadmap</h1>
  <p class="lede page-enter-2">The full {esc(T.name)} syllabus in order. Each stage builds on the one before, so resist skipping ahead. Tick modules as you finish them; your progress is saved on this device only.</p>
</div>
<div class="sticky-progress"><div class="wrap"><div class="bar" data-progress><span></span></div><span class="label" data-progress-label>{len(T.modules)} modules</span><button class="linkish" type="button" data-reset>Reset</button></div></div>
<div class="wrap roadmap page-enter-3">
  <ol class="track">{"".join(stages)}</ol>
</div>'''
    write(f"{T.folder}/roadmap.html", layout("Roadmap", body, depth=1, track=T, current="roadmap.html",
          description=f"The complete {T.name} syllabus in {len(T.STAGES)} stages, with modules, projects and progress tracking."))


def topics_index(T):
    groups = []
    for s in T.STAGES:
        rows = "".join(
            f'''<li data-topic="{t}"><a class="row" href="notes/{t}.html"><span class="row-main"><span class="row-title">{esc(T.by_slug[t]["title"])}</span><span class="row-sub">{esc(T.by_slug[t]["summary"])}</span></span><span class="row-end">{ICON_TICK}<span>{T.by_slug[t]["hours"]} h</span></span>{ICON_CHEV}</a></li>'''
            for t in s["topics"]
        )
        groups.append(f'<section class="qa-group"><h2>{esc(s["name"])}</h2><ul class="group">{rows}</ul></section>')
    watch = "videos, " if T.VIDEOS else ""
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Notes</h1>
  <p class="lede page-enter-2">Every topic uses the same layout: why it matters, the core ideas, common mistakes, a self-check, {watch}and interview questions.</p>
</div>
<div class="wrap read page-enter-3" style="padding-bottom:96px">{"".join(groups)}</div>'''
    write(f"{T.folder}/topics.html", layout("Notes", body, depth=1, track=T, current="topics.html",
          description=f"Study notes for every topic in the {T.name} track."))


def note_page(T, idx, t):
    stage = T.stage_by_key[t["stage"]]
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
    vids = "".join(video_row(T.VIDEOS[k]) for k in t["videos"])
    qas = "".join(qa_item(*q) for q in t["questions"][:4])
    prev_t = T.ordered[idx - 1] if idx > 0 else None
    next_t = T.ordered[idx + 1] if idx < len(T.ordered) - 1 else None
    pager = '<nav class="pager" aria-label="Next and previous topics">'
    if prev_t:
        pager += f'<a href="{prev_t["slug"]}.html"><small>Previous</small><strong>{esc(prev_t["title"])}</strong></a>'
    if next_t:
        pager += f'<a class="next" href="{next_t["slug"]}.html"><small>Next</small><strong>{esc(next_t["title"])}</strong></a>'
    pager += "</nav>"
    toc_html = "".join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h in toc)
    vid_fact = f'<span><b>{len(t["videos"])}</b> video{"s" if len(t["videos"]) != 1 else ""}</span>' if T.VIDEOS else ""
    body = f'''<div class="read-progress" aria-hidden="true"></div>
<div class="wrap">
  <header class="note-head page-enter">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="../topics.html">Notes</a><span aria-hidden="true">/</span><a href="../roadmap.html#{stage["key"]}">{esc(stage["name"])}</a></nav>
    <h1>{esc(t["title"])}</h1>
    <p class="lede">{esc(t["summary"])}</p>
    <div class="facts"><span><b>{t["hours"]} hours</b> of study</span>{vid_fact}<span><b>{len(t["questions"])}</b> interview questions</span>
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
    write(f"{T.folder}/notes/{t['slug']}.html", layout(t["title"], body, depth=2, track=T, current="topics.html", description=t["summary"]))


def interview(T):
    chips = '<button type="button" data-filter-topic="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button type="button" data-filter-topic="{t["slug"]}" aria-pressed="false">{esc(t["title"])}</button>' for t in T.ordered
    )
    groups = "".join(
        f'<section class="qa-group" data-group="{t["slug"]}"><h2><a href="notes/{t["slug"]}.html" style="color:inherit">{esc(t["title"])}</a></h2>{"".join(qa_item(*q) for q in t["questions"])}</section>'
        for t in T.ordered
    )
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Interview questions</h1>
  <p class="lede page-enter-2">{T.nq} questions {esc(T.interview_lede)}, with short model answers. Answer out loud first, then open the answer to compare.</p>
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
  <div class="section-head" style="margin-bottom:8px"><span class="muted" data-count aria-live="polite">{T.nq} questions</span><button class="linkish" type="button" data-expand>Show all answers</button></div>
  <div class="read" data-qa style="max-width:820px">{groups}<p class="empty" data-empty hidden>No questions match. Try fewer words or another topic.</p></div>
</div>'''
    write(f"{T.folder}/interview.html", layout("Interview questions", body, depth=1, track=T, current="interview.html",
          description=f"{T.nq} {T.name} interview questions with model answers, filterable by topic and difficulty."))


def companies(T):
    jump = "".join(f'<a class="pill" href="#{c["key"]}">{esc(c["name"].split(" (")[0])}</a>' for c in T.COMPANIES)
    blocks = []
    for c in T.COMPANIES:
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
  <p class="lede page-enter-2">What different employers tend to focus on for {esc(T.name)} roles, with practice questions in the same spirit.</p>
</div>
<div class="wrap page-enter-3" style="padding-bottom:96px">
  <div class="notice"><p>These are representative practice questions based on themes candidates commonly describe in public interview write-ups. They are not official or leaked questions, and every team runs interviews differently. Check the job post and ask your recruiter what each round covers.</p></div>
  <div class="jump"><div class="stage-links" style="margin:0">{jump}</div></div>
  {"".join(blocks)}
</div>'''
    write(f"{T.folder}/companies.html", layout("Company-wise prep", body, depth=1, track=T, current="companies.html",
          description=f"{T.name} interview preparation by company: focus areas and representative practice questions."))


def video_lede(T):
    nlists = sum(1 for v in T.VIDEOS.values() if "list" in v)
    if nlists:
        return f"{len(T.VIDEOS)} free videos and playlists, grouped by stage, {nlists} of them full playlists you can work through in order. Every link was checked by hand. They open on YouTube."
    return f"{len(T.VIDEOS)} free lectures and build-alongs, grouped by stage. Every link was checked by hand. Videos open on YouTube."


def videos(T):
    if not T.VIDEOS:
        body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Videos</h1>
  <p class="lede page-enter-2">Videos for the {esc(T.name)} track are being chosen. They will appear here, grouped by stage.</p>
</div>
<div class="wrap read page-enter-3" style="padding-bottom:120px">
  <div class="placeholder">
    <span class="icon">{ICON_PLAY}</span>
    <div><h2>Nothing to watch yet</h2><p>Until the list is ready, the notes and interview questions cover every stage of this track.</p></div>
    <div class="hero-actions"><a class="btn btn-primary" href="topics.html">Read the notes</a><a class="btn btn-quiet" href="roadmap.html">Open the roadmap</a></div>
  </div>
</div>'''
        write(f"{T.folder}/videos.html", layout("Videos", body, depth=1, track=T, current="videos.html",
              description=f"Videos for the {T.name} track are coming soon."))
        return
    chips = '<button type="button" data-filter-stage="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-filter-stage="{s["key"]}" aria-pressed="false">{esc(s["name"])}</button>' for s in T.STAGES
    )
    groups = []
    for s in T.STAGES:
        keys = [k for k, v in T.VIDEOS.items() if v["stage"] == s["key"]]
        if not keys:
            continue
        groups.append(f'<section class="qa-group" data-vgroup="{s["key"]}" id="v-{s["key"]}"><h2>{esc(s["name"])}</h2><ul class="videos">{"".join(video_row(T.VIDEOS[k]) for k in keys)}</ul></section>')
    body = f'''<div class="wrap page-head">
  <h1 class="page-enter">Videos</h1>
  <p class="lede page-enter-2">{video_lede(T)}</p>
</div>
<div class="wrap page-enter-3" style="padding-bottom:96px">
  <div class="chips" role="group" aria-label="Stage">{chips}</div>
  <div class="read" data-videos style="max-width:820px">{"".join(groups)}</div>
</div>'''
    write(f"{T.folder}/videos.html", layout("Videos", body, depth=1, track=T, current="videos.html",
          description=f"Hand-picked free YouTube lectures for every stage of the {T.name} roadmap."))


if __name__ == "__main__":
    chooser(); interviewer(); not_found(); favicon()
    pages = 4
    for T in TRACKS:
        track_home(T); roadmap(T); topics_index(T); interview(T); companies(T); videos(T)
        for i, t in enumerate(T.ordered):
            note_page(T, i, t)
        pages += 6 + len(T.ordered)
        print(f"{T.name}: {len(T.modules)} modules, {len(T.TOPICS)} notes, {T.nq} questions, {len(T.COMPANIES)} companies, {len(T.VIDEOS)} videos.")
    # Keep the old single-track URLs working.
    for p in PAGES:
        redirect(p, f"ml/{p}")
    for t in ML.ordered:
        redirect(f"notes/{t['slug']}.html", f"../ml/notes/{t['slug']}.html")
    print(f"Built {pages} pages and {len(PAGES) + len(ML.ordered)} redirects.")
