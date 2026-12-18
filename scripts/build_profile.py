#!/usr/bin/env python3
"""Draw the animated SVGs for this GitHub profile and write README.md.

    python3 scripts/build_profile.py

Every image comes in a light and a dark version in assets/, and README.md
shows the one that matches the reader's GitHub theme. GitHub strips scripts
from README images, so all motion is CSS or SMIL inside the SVG, and every
animation stops for readers who ask their system for reduced motion.

Project names, descriptions and links live in PROJECTS and PIPELINES below.
Edit them there, then run this script: it rewrites README.md too.
"""

from __future__ import annotations

import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
GITHUB = "https://github.com/Pranavmodem"

SANS = "'Avenir Next', 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

# Rondovo's palette: Cloud paper, Royal green and Sun yellow, plus an ink for text.
THEMES = {
    "light": {
        "bg": "#f5f4ed", "dot": "#dedcd0", "ink": "#17312b", "muted": "#5a6e67",
        "mist": "#e3e1d5", "rule": "#d2d0c2", "edge": "#9fb0a9",
        "royal": "#00917a", "royal_ink": "#00735f", "tint": "#d4eae2",
        "sun": "#ffda57", "sun_edge": "#c4960a", "on_sun": "#17312b",
        "levels": ("#e7e5d9", "#d8e8e0", "#c1dfd3"),
    },
    "dark": {
        "bg": "#0e2420", "dot": "#1b3833", "ink": "#f5f4ed", "muted": "#a3b8b0",
        "mist": "#1c3832", "rule": "#29483f", "edge": "#4c6c63",
        "royal": "#17b495", "royal_ink": "#5fdcc0", "tint": "#124139",
        "sun": "#ffda57", "sun_edge": "#ffda57", "on_sun": "#17312b",
        "levels": ("#16302a", "#1a3b34", "#1f473e"),
    },
}

REDUCED_MOTION = """
@media (prefers-reduced-motion: reduce) {
  .m { animation: none !important; }
  .fx { display: none; }
}"""

# The four projects drawn as pipelines. Each stage is a list of steps that run side by side.
PIPELINES = [
    {
        "key": "ads-attribution",
        "name": "Ads attribution pipeline",
        "subtitle": "Seven attribution models, each scored against a known ground truth",
        "tech": "Python, dbt, DuckDB, Airflow",
        "href": f"{GITHUB}/ads-attribution-metrics-pipeline",
        "stages": [["Generate events"], ["Parquet lake"], ["Quality gate"], ["dbt, 44 tests"],
                   ["7 models"], ["Score vs truth"]],
        "about": "Runs 7 ad attribution models, including Markov chain and Shapley value, on a "
                 "synthetic dataset whose true answer is known, and scores each one against it. "
                 "Last touch lands furthest from the truth.",
        "links": [("Live dashboard", "https://pranavmodem.github.io/ads-attribution-metrics-pipeline/"),
                  ("Source", f"{GITHUB}/ads-attribution-metrics-pipeline")],
    },
    {
        "key": "open-data-pulse",
        "name": "open-data-pulse",
        "subtitle": "A snapshot of 21 public feeds, committed every day",
        "tech": "Python, GitHub Actions",
        "href": f"{GITHUB}/open-data-pulse",
        "stages": [["21 public feeds"], ["Fetch in parallel"], ["Retry failures"],
                   ["JSONL by date", "Run manifest"], ["Rebuild README"]],
        "about": "Every morning a GitHub Actions job fetches 21 public feeds, from AI research to "
                 "cloud-region weather, retries what fails, and commits one date-partitioned JSONL "
                 "file per feed.",
        "links": [("Today's digest", f"{GITHUB}/open-data-pulse#todays-digest"),
                  ("Source", f"{GITHUB}/open-data-pulse")],
    },
    {
        "key": "eli5code",
        "name": "ELI5Code",
        "subtitle": "Algorithms explained twice, then practiced in the browser",
        "tech": "Next.js, Supabase, Pyodide",
        "href": "https://www.eli5code.com",
        "stages": [["Plain analogy", "Technical version"], ["Step-through visualizer"],
                   ["Practice editor"], ["Quiz"]],
        "about": "A data structures and algorithms course. Every lesson has a plain-analogy version "
                 "and a technical version behind one toggle, a visualizer, and a practice editor "
                 "that runs Python or JavaScript in the browser.",
        "links": [("eli5code.com", "https://www.eli5code.com"), ("Source", f"{GITHUB}/Eli5Code")],
    },
    {
        "key": "ai-engineer-180",
        "name": "AI Engineer / 180",
        "subtitle": "180 days from first Python to a production RAG service",
        "tech": "Next.js, Pyodide, Supabase",
        "href": "https://roadmap-to-ai-engineer.vercel.app",
        "stages": [["Python"], ["CS core"], ["Math"], ["ML"], ["Deep learning"], ["AI engineering"],
                   ["Evals"], ["Production"], ["Capstone"]],
        "about": "A 180-day path in nine phases. Each day has a lesson, code that runs in the browser, "
                 "a quiz and flashcards on a spaced-repetition schedule.",
        "links": [("Live site", "https://roadmap-to-ai-engineer.vercel.app"),
                  ("Source", f"{GITHUB}/Roadmap_to_AI_Engineer")],
    },
]

# Every project, grouped by theme. "repo" is None when the source is private.
PROJECTS = [
    ("Data pipelines", [
        {"key": "ads-attribution", "name": "Ads attribution pipeline",
         "desc": "Seven attribution models, each scored against a known ground truth.",
         "tech": "Python, dbt, DuckDB, Airflow", "repo": "ads-attribution-metrics-pipeline",
         "site": "https://pranavmodem.github.io/ads-attribution-metrics-pipeline/"},
        {"key": "open-data-pulse", "name": "open-data-pulse",
         "desc": "A daily snapshot of 21 public feeds, committed as JSONL.",
         "tech": "Python, GitHub Actions", "repo": "open-data-pulse", "site": None},
        {"key": "flowforge", "name": "Flowforge",
         "desc": "Workflow previews, tenant file transfer, cost and governance checks.",
         "tech": "Python", "repo": "flowforge", "site": None},
        {"key": "pyforge", "name": "Pyforge",
         "desc": "CSV normalization, retrieval evaluation, photo formatting and OCR.",
         "tech": "Python, Swift", "repo": "pyforge", "site": None},
        {"key": "pricecraft", "name": "Pricecraft",
         "desc": "Resale price estimates from a listing's title, category and condition.",
         "tech": "Python", "repo": "pricecraft", "site": None},
        {"key": "ad-metrics", "name": "Ad metrics prototype",
         "desc": "My first take on ad attribution, with SQL models and a D3 dashboard.",
         "tech": "Python, SQL, D3.js", "repo": "ads-metrics-portfolio", "site": None},
    ]),
    ("Learning", [
        {"key": "eli5code", "name": "ELI5Code",
         "desc": "Algorithms explained twice: as an analogy and technically.",
         "tech": "Next.js, Supabase, Pyodide", "repo": "Eli5Code", "site": "https://www.eli5code.com"},
        {"key": "ai-engineer-180", "name": "AI Engineer / 180",
         "desc": "180 days from first Python to a production RAG service.",
         "tech": "Next.js, Pyodide, Supabase", "repo": "Roadmap_to_AI_Engineer",
         "site": "https://roadmap-to-ai-engineer.vercel.app"},
        {"key": "wonderkind", "name": "Wonderkind",
         "desc": "A learning game for kids 4 to 18: 1,669 lessons in 145 worlds.",
         "tech": "TypeScript", "repo": "Wonderkind", "site": None},
    ]),
    ("Games and apps", [
        {"key": "rondovo", "name": "Rondovo",
         "desc": "Party games for a group: one host screen, everyone plays on their own.",
         "tech": "TypeScript", "repo": None, "site": "https://www.rondovo.com"},
        {"key": "hexsettlers", "name": "Hexsettlers",
         "desc": "A multiplayer hex board game with a shared board and player controls.",
         "tech": "React, FastAPI, Socket.IO", "repo": None, "site": None},
        {"key": "wledhub", "name": "WLED Hub",
         "desc": "Control your WLED lights from anywhere, no port forwarding or VPN.",
         "tech": "TypeScript", "repo": None, "site": "https://wledhub.vercel.app"},
        {"key": "portfolio", "name": "pranavmodem.com",
         "desc": "My portfolio, with an AI assistant that falls back across four LLMs.",
         "tech": "Next.js, Supabase", "repo": None, "site": "https://pranavmodem.com"},
    ]),
    ("Agents and markets", [
        {"key": "buddy", "name": "Buddy",
         "desc": "A flame in the Mac's notch that does the work with Claude Code.",
         "tech": "Swift", "repo": None, "site": None},
        {"key": "make-me-an-offer", "name": "Make Me an Offer",
         "desc": "An AI agent that makes stores compete for your order.",
         "tech": "Built for AI Day 2026", "repo": None, "site": None},
        {"key": "alpha-intelligence", "name": "Alpha Intelligence",
         "desc": "A trading system that runs a 20-agent debate before each trade.",
         "tech": "Python, FastAPI, React", "repo": None, "site": None},
        {"key": "alpha-engine", "name": "Alpha Engine v2",
         "desc": "An options trading bot with 8 agents, paper trading on Alpaca.",
         "tech": "Python", "repo": None, "site": None},
        {"key": "polyus-maker", "name": "polyus-maker",
         "desc": "A market-making service that quotes both sides on Polymarket US.",
         "tech": "Python", "repo": None, "site": None},
    ]),
]

# 5x7 letters for the name in the header.
GLYPHS = {
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    " ": ("00000",) * 7,
}


def text_w(s: str, size: float, bold: bool = False) -> float:
    """Estimate the rendered width of a string in a humanist sans."""
    narrow, wide = set("ijlt.,:;'!|() frI1/"), set("mwMW@")
    units = 0.0
    for ch in s:
        if ch in narrow:
            units += 0.3
        elif ch in wide:
            units += 0.86
        elif ch.isupper() or ch.isdigit():
            units += 0.64
        else:
            units += 0.54
    return units * size * (1.07 if bold else 1.0)


def wrap(s: str, size: float, max_w: float, bold: bool = False) -> list[str]:
    lines, line = [], ""
    for word in s.split():
        trial = f"{line} {word}".strip()
        if line and text_w(trial, size, bold) > max_w:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line] if line else lines


def svg_open(w: int, h: int, title: str, desc: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="title desc" font-family="{SANS}">'
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>')


def paper(w: int, h: int, t: dict, radius: int, border: bool = False, margin: float = 0) -> str:
    stroke = f' stroke="{t["rule"]}" stroke-width="1.5"' if border else ""
    inset = margin + (0.75 if border else 0)
    return (f'<defs><pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse">'
            f'<circle cx="3" cy="3" r="1.25" fill="{t["dot"]}"/></pattern></defs>'
            f'<rect x="{inset}" y="{inset}" width="{w - 2 * inset}" height="{h - 2 * inset}" rx="{radius}" '
            f'fill="{t["bg"]}"{stroke}/>'
            f'<rect x="{inset}" y="{inset}" width="{w - 2 * inset}" height="{h - 2 * inset}" rx="{radius}" '
            f'fill="url(#dots)"/>')


def hero(t: dict) -> str:
    """The name drawn as a grid of task squares that a pipeline run lights up."""
    W, H = 1200, 372
    pitch, size, cols, rows = 15, 12, 74, 13
    x0, y0 = (W - (cols * pitch - (pitch - size))) // 2, 34
    grid_w, grid_h = cols * pitch, rows * pitch

    lit = set()
    for i, ch in enumerate("PRANAV MODEM"):
        for r, bits in enumerate(GLYPHS[ch]):
            for c, bit in enumerate(bits):
                if bit == "1":
                    lit.add((1 + i * 6 + c, 3 + r))

    rng = random.Random(7)
    by_level: dict[int, list] = {0: [], 1: [], 2: []}
    for r in range(rows):
        for c in range(cols):
            if (c, r) not in lit:
                v = rng.random()
                by_level[0 if v < 0.7 else 1 if v < 0.91 else 2].append((c, r))

    def cell(c: int, r: int, extra: str = "") -> str:
        return (f'<rect x="{x0 + c * pitch}" y="{y0 + r * pitch}" width="{size}" height="{size}" '
                f'rx="2.5"{extra}/>')

    css = f"""
.bg {{ animation: fadein 1.2s ease-out .1s both; }}
.lit {{ animation: boot .9s ease-out both; }}
.band {{ animation: sweep 10s cubic-bezier(.35,0,.35,1) .1s infinite both; }}
.task {{ opacity: 0; animation: task 9s ease-in-out infinite both; }}
@keyframes fadein {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@keyframes boot {{ 0% {{ fill: {t['mist']}; }} 35% {{ fill: {t['sun']}; }} 100% {{ fill: {t['royal']}; }} }}
@keyframes sweep {{ 0% {{ transform: translateX(0); }} 24%, 100% {{ transform: translateX({grid_w + 260}px); }} }}
@keyframes task {{
  0%, 72% {{ opacity: 0; fill: {t['sun']}; }}
  76% {{ opacity: 1; fill: {t['sun']}; }}
  84% {{ opacity: 1; fill: {t['royal']}; }}
  95%, 100% {{ opacity: 0; fill: {t['royal']}; }}
}}{REDUCED_MOTION}"""

    out = [svg_open(W, H, "Pranav Modem",
                    "The name Pranav Modem drawn in squares that light up as a pipeline run sweeps across "
                    "them. Big data engineer in Dallas."),
           f"<style>{css}</style>", paper(W, H, t, radius=22),
           f'<defs><pattern id="cells" x="{x0}" y="{y0}" width="{pitch}" height="{pitch}" '
           f'patternUnits="userSpaceOnUse"><rect width="{size}" height="{size}" rx="2.5" fill="#fff"/>'
           f'</pattern><mask id="grid" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
           f'<rect x="{x0}" y="{y0}" width="{grid_w}" height="{grid_h}" fill="url(#cells)"/></mask>'
           f'<linearGradient id="band"><stop offset="0" stop-color="{t["sun"]}" stop-opacity="0"/>'
           f'<stop offset=".5" stop-color="{t["sun"]}" stop-opacity=".95"/>'
           f'<stop offset="1" stop-color="{t["sun"]}" stop-opacity="0"/></linearGradient></defs>']

    out.append('<g class="m bg">')
    for level, cells in by_level.items():
        out.append(f'<g fill="{t["levels"][level]}">' + "".join(cell(c, r) for c, r in cells) + "</g>")
    out.append("</g>")

    out.append(f'<g fill="{t["royal"]}">')
    for c, r in sorted(lit):
        out.append(cell(c, r, f' class="m lit" style="animation-delay:{0.01 + c * 0.0263:.3f}s"'))
    out.append("</g>")

    out.append(f'<g mask="url(#grid)"><rect class="m fx band" x="{x0 - 220}" y="{y0}" width="200" '
               f'height="{grid_h}" fill="url(#band)"/></g>')

    background = by_level[0] + by_level[1] + by_level[2]
    out.append("<g>")
    for c, r in rng.sample(background, 20):
        out.append(cell(c, r, f' class="m fx task" style="animation-duration:{rng.uniform(7, 12):.1f}s;'
                              f'animation-delay:{rng.uniform(2.5, 13):.1f}s"'))
    out.append("</g>")

    ty = y0 + grid_h + 62
    out.append(f'<text x="{x0}" y="{ty}" font-size="34" font-weight="700" fill="{t["ink"]}" '
               f'letter-spacing="-0.4">Big data engineer in Dallas.</text>')
    out.append(f'<text x="{x0}" y="{ty + 40}" font-size="20" fill="{t["muted"]}">Audience-data pipelines '
               f'at work. Learning tools, games and AI agents after hours.</text>')
    out.append("</svg>")
    return "".join(out)


def pipeline(t: dict, p: dict) -> str:
    """One project drawn as a pipeline whose steps run in order, then reset."""
    W, H, pad, nh = 1200, 262, 36, 44
    stages = p["stages"]
    n = len(stages)
    fs, npad = 17, 16
    while True:
        widths = [max(text_w(label, fs, bold=True) for label in st) + 2 * npad for st in stages]
        gap = (W - 2 * pad - sum(widths)) / (n - 1)
        if gap >= 34 or fs <= 13:
            break
        fs, npad = fs - 1, max(10, npad - 2)

    nodes, x, cy = [], pad, 180
    for k, st in enumerate(stages):
        for j, label in enumerate(st):
            y = cy + (j - (len(st) - 1) / 2) * (nh + 14)
            nodes.append({"k": k, "label": label, "x": x, "y": y, "w": widths[k]})
        x += widths[k] + gap

    T = 13.0
    step = min(1.0, 7.2 / n)
    run = step * 0.55
    starts = [0.7 + k * step for k in range(n)]

    def pct(sec: float) -> str:
        return f"{100 * sec / T:.2f}%"

    frames = []
    for k, s in enumerate(starts):
        frames.append(f"""
@keyframes n{k} {{
  0%, {pct(s)} {{ fill: {t['bg']}; stroke: {t['mist']}; }}
  {pct(s + .05)}, {pct(s + run)} {{ fill: {t['sun']}; stroke: {t['sun_edge']}; }}
  {pct(s + run + .05)}, 90% {{ fill: {t['tint']}; stroke: {t['royal']}; }}
  96%, 100% {{ fill: {t['bg']}; stroke: {t['mist']}; }}
}}
@keyframes t{k} {{
  0%, {pct(s)} {{ fill: {t['muted']}; }}
  {pct(s + .05)}, {pct(s + run)} {{ fill: {t['on_sun']}; }}
  {pct(s + run + .05)}, 90% {{ fill: {t['ink']}; }}
  96%, 100% {{ fill: {t['muted']}; }}
}}""")

    out = [svg_open(W, H, p["name"], f'{p["name"]}: {p["subtitle"]}. Steps: '
                    + "; ".join(" and ".join(st) for st in stages) + "."),
           "<style>" + "".join(frames) + REDUCED_MOTION + "</style>",
           paper(W, H, t, radius=16, border=True),
           f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" '
           f'markerHeight="7" orient="auto"><path d="M1 1 L8 5 L1 9" fill="none" stroke="{t["edge"]}" '
           f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>',
           f'<text x="{pad}" y="62" font-size="34" font-weight="700" fill="{t["ink"]}" '
           f'letter-spacing="-0.4">{escape(p["name"])}</text>',
           f'<text x="{W - pad}" y="62" font-size="16" font-weight="600" fill="{t["royal_ink"]}" '
           f'text-anchor="end">{escape(p["tech"])}</text>',
           f'<text x="{pad}" y="94" font-size="19" fill="{t["muted"]}">{escape(p["subtitle"])}</text>']

    packets = []
    for a in nodes:
        for b in nodes:
            if b["k"] != a["k"] + 1:
                continue
            x1, y1, x2, y2 = a["x"] + a["w"], a["y"], b["x"] - 3, b["y"]
            mid = (x1 + x2) / 2
            d = f"M{x1:.1f} {y1:.1f} C{mid:.1f} {y1:.1f} {mid:.1f} {y2:.1f} {x2:.1f} {y2:.1f}"
            out.append(f'<path d="{d}" fill="none" stroke="{t["edge"]}" stroke-width="1.8" '
                       f'marker-end="url(#arrow)"/>')
            ka = (starts[a["k"]] + run) / T
            kb = starts[b["k"]] / T
            packets.append(
                f'<circle class="fx" r="5" fill="{t["sun"]}" stroke="{t["sun_edge"]}" stroke-width="1" '
                f'opacity="0"><animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" '
                f'keyPoints="0;0;1;1" keyTimes="0;{ka:.4f};{kb:.4f};1" path="{d}"/>'
                f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" '
                f'values="0;1;0" keyTimes="0;{ka:.4f};{kb:.4f}"/></circle>')

    for node in nodes:
        k, x, y, w = node["k"], node["x"], node["y"], node["w"]
        out.append(f'<rect class="m" style="animation:n{k} {T}s linear infinite both" x="{x:.1f}" '
                   f'y="{y - nh / 2:.1f}" width="{w:.1f}" height="{nh}" rx="10" fill="{t["tint"]}" '
                   f'stroke="{t["royal"]}" stroke-width="2"/>')
        out.append(f'<text class="m" style="animation:t{k} {T}s linear infinite both" x="{x + w / 2:.1f}" '
                   f'y="{y + fs * 0.36:.1f}" font-size="{fs}" font-weight="600" text-anchor="middle" '
                   f'fill="{t["ink"]}">{escape(node["label"])}</text>')
    out.extend(packets)
    out.append("</svg>")
    return "".join(out)


def tile(t: dict, p: dict) -> str:
    """A card for one project, with squares that say where its source and site are."""
    # The card sits 6px inside the image, so cards placed side by side in the README get even gutters.
    W, H, pad = 400, 232, 32
    inner = W - 2 * pad
    out = [svg_open(W, H, p["name"], f'{p["name"]}: {p["desc"]} Built with {p["tech"]}.'),
           paper(W, H, t, radius=10, border=True, margin=6)]

    y = 58
    for line in wrap(p["name"], 27, inner, bold=True)[:2]:
        out.append(f'<text x="{pad}" y="{y}" font-size="27" font-weight="700" fill="{t["ink"]}" '
                   f'letter-spacing="-0.3">{escape(line)}</text>')
        y += 32
    y += 4
    for line in wrap(p["desc"], 17, inner)[:3]:
        out.append(f'<text x="{pad}" y="{y}" font-size="17" fill="{t["muted"]}">{escape(line)}</text>')
        y += 24

    out.append(f'<text x="{pad}" y="{H - 58}" font-size="15" font-weight="600" fill="{t["royal_ink"]}">'
               f'{escape(p["tech"])}</text>')

    marks = [("Public source", "filled") if p["repo"] else ("Private source", "outline")]
    if p["site"]:
        marks.append(("Live site", "sun"))
    x = pad
    for label, style in marks:
        if style == "filled":
            sq = f'fill="{t["royal"]}"'
        elif style == "sun":
            sq = f'fill="{t["sun"]}" stroke="{t["sun_edge"]}" stroke-width="1"'
        else:
            sq = f'fill="none" stroke="{t["muted"]}" stroke-width="1.6"'
        out.append(f'<rect x="{x + 0.8}" y="{H - 44.2}" width="11" height="11" rx="2.5" {sq}/>')
        out.append(f'<text x="{x + 19}" y="{H - 34}" font-size="14" fill="{t["muted"]}">{label}</text>')
        x += 19 + text_w(label, 14) + 22
    out.append("</svg>")
    return "".join(out)


def picture(name: str, alt: str, width: str) -> str:
    alt = escape(alt, {'"': "&quot;"})
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img src="assets/{name}-light.svg" width="{width}" alt="{alt}"></picture>')


def readme() -> str:
    parts = [
        "<!-- Generated by scripts/build_profile.py. Edit that file, then run it. -->",
        picture("hero", "Pranav Modem. Big data engineer in Dallas. The name is drawn in squares that "
                "light up as a pipeline run sweeps across them.", "100%"),
        "",
        "I'm a big data engineer at inMarket, where I own an audience-data delivery platform: Databricks "
        "and Delta Lake pipelines, their orchestration, and keeping them reliable. Before that I was a data "
        "engineer at Capital One, and I have an M.S. in Data Science from the University of North Texas.",
        "",
        "On my own time I build learning tools, games and AI agents, and ship them end to end. Find me at "
        "[pranavmodem.com](https://pranavmodem.com) or on [LinkedIn](https://linkedin.com/in/pranavmodem).",
        "",
        "## How four of them work",
        "",
        "Each project is drawn as the steps it runs, in order.",
        "",
    ]
    for p in PIPELINES:
        parts += [f'<a href="{p["href"]}">{picture("pipeline-" + p["key"], p["name"] + ": " + p["subtitle"], "100%")}</a>',
                  "",
                  f'**{p["name"]}.** {p["about"]} '
                  + " or ".join(f"[{label}]({url})" for label, url in p["links"]) + ".",
                  ""]
    parts += [
        "## Everything I've built",
        "",
        "A filled square means the source is public and an outlined one means it's private. "
        "A yellow square means there's a live site.",
        "",
    ]
    for lane, projects in PROJECTS:
        parts += [f"### {lane}", "", "<p>"]
        for p in projects:
            img = picture("tile-" + p["key"], f'{p["name"]}: {p["desc"]}', "32%")
            href = f'{GITHUB}/{p["repo"]}' if p["repo"] else p["site"]
            parts.append(f'<a href="{href}">{img}</a>' if href else img)
        parts += ["</p>", ""]
    parts += [
        "## Commit history",
        "",
        "<picture>"
        '<source media="(prefers-color-scheme: dark)" '
        'srcset="https://raw.githubusercontent.com/Pranavmodem/Pranavmodem/output/snake-dark.svg">'
        '<img src="https://raw.githubusercontent.com/Pranavmodem/Pranavmodem/output/snake-light.svg" '
        'width="100%" alt="A snake eating my GitHub contribution graph."></picture>',
        "",
        "## Tools I use most",
        "",
        "- **Data:** PySpark, SQL, Databricks, Delta Lake, Airflow, Kafka, BigQuery, dbt",
        "- **Cloud and infra:** AWS, GCP, Docker, Kubernetes, Terraform",
        "- **Apps:** TypeScript, Next.js, React, Supabase, Python",
        "",
    ]
    return "\n".join(parts)


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for theme, t in THEMES.items():
        (ASSETS / f"hero-{theme}.svg").write_text(hero(t))
        for p in PIPELINES:
            (ASSETS / f'pipeline-{p["key"]}-{theme}.svg').write_text(pipeline(t, p))
        for _, projects in PROJECTS:
            for p in projects:
                (ASSETS / f'tile-{p["key"]}-{theme}.svg').write_text(tile(t, p))
    (ROOT / "README.md").write_text(readme())
    print(f"Wrote {len(list(ASSETS.glob('*.svg')))} images and README.md")


if __name__ == "__main__":
    main()
