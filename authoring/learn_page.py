"""Build self-contained topic lessons, ordered by the existing roadmaps."""
import html
import json
from pathlib import Path

from roadmap_page import starters
from roadmaps import ROADMAPS

E = html.escape
BASE = Path(__file__).resolve().parent
LESSONS = BASE / "lessons"


def read_examples():
    examples = {}
    source = (LESSONS / "examples.py").read_text(encoding="utf-8")
    for section in source.split("\n# lesson ")[1:]:
        key, code = section.split("\n", 1)
        topic, pattern = key.split(".")
        by_pattern = examples.setdefault(topic, {})
        if pattern in by_pattern:
            raise ValueError(f"Repeated example: {key}")
        by_pattern[pattern] = code.strip()
    return examples


EXAMPLES = read_examples()


def read_cards(topic, categories):
    """Each block starts with key, input label, state label, and optional diagram type.
    Next come the question, rule, pitfall and input. Frame columns are highlighted
    zero-based positions, state cells and narration. Underscores join words in cells.
    """
    cards = {}
    source = (LESSONS / f"{topic}.txt").read_text(encoding="utf-8")
    for block in source.strip().split("\n\n"):
        header, question, rule, pitfall, data, *steps = block.splitlines()
        key, source_label, state_label, *kind = header.split()
        diagram = kind[0] if kind else "strip"
        if key in cards or diagram not in {"strip", "graph", "tree", "chain", "grid", "stack", "bits", "bars", "queens"}:
            raise ValueError(header)
        inputs = data.split()
        edges = []
        if diagram == "bars" and not all(x.isdigit() for x in inputs):
            raise ValueError(f"Invalid heights: {data}")
        if diagram == "graph":
            nodes = []
            for edge in inputs:
                pair, _, cost = edge.partition(":")
                directed = ">" in pair
                ends = pair.split(">" if directed else "-")
                a, b = ends
                for node in ends:
                    if node not in nodes:
                        nodes.append(node)
                edges.append([nodes.index(a), nodes.index(b), directed, cost])
            inputs = nodes
        frames = []
        for step in steps:
            active, cells, caption = step.split("|")
            indices = [] if active == "-" else [int(i) for i in active]
            if any(i >= len(inputs) or (diagram == "tree" and inputs[i] == "·") for i in indices) or not cells or not caption:
                raise ValueError(f"{topic} {key}: {step}")
            frames.append(dict(active=indices, cells=cells.split(), caption=caption))
        if len(frames) < 3:
            raise ValueError(f"Short lesson: {topic} {key}")
        cards[key] = dict(question=question, rule=rule, pitfall=pitfall, inputs=inputs,
                          source=source_label, state=state_label, kind=diagram, edges=edges, frames=frames)
    if cards.keys() != categories.keys():
        raise ValueError(f"{topic} lesson mismatch: {cards.keys() ^ categories.keys()}")
    for pattern, code in EXAMPLES.get(topic, {}).items():
        cards[pattern]["example"] = code
    return cards


def render(key, site, probs, solv, style, theme_head, theme_js, tabs):
    categories = site["mod"].CATS
    cards = read_cards(key, categories)
    available = set(solv)
    by_id = {p[0]: p for p in probs}
    nav = []
    intro = ""
    covered = set()
    if "learn" in site:
        art = site["learn"]
        body = (BASE / "articles" / art["source"]).read_text(encoding="utf-8")
        practice = [[i, by_id[i][1], by_id[i][3], by_id[i][5], why] for i, why in art["practice"]]
        intro = '<div id="basics">' + body.replace("__PRACTICE__", json.dumps(practice, ensure_ascii=False)) + '</div>'
        nav.append(f'<a href="#basics">{E(art["title"])}</a>')
    for title, _, steps in ROADMAPS[key]:
        nav.append(f'<h2>{E(title)}</h2>')
        for code, why, deps in steps:
            if code in covered or not covered.issuperset(deps):
                raise ValueError(f"Invalid lesson order for {key}.{code}")
            covered.add(code)
            name, idea, ids = categories[code]
            choices = [i for i in ids if i in available and i in by_id]
            picks = starters(choices, by_id, site["mod"].CLASSICS)[:3]
            practice = [[i, by_id[i][1], by_id[i][3]] for i in picks]
            cards[code].update(title=name, idea=idea, stage=title, why=why, deps=deps, practice=practice)
            nav.append(f'<a href="#lesson-{code}">{E(name)}</a>')
    if covered != cards.keys():
        raise ValueError(f"Missing lessons in {key} roadmap: {cards.keys() - covered}")
    title = E(site["name"])
    css = (LESSONS / "cards.css").read_text(encoding="utf-8")
    js = (LESSONS / "cards.js").read_text(encoding="utf-8")
    page = (LESSONS / "card.html").read_text(encoding="utf-8")
    payload = json.dumps(cards, ensure_ascii=False).replace("<", r"\u003c")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Learn · {title}</title>
{style}
<style>{css}</style>
{theme_head}
</head>
<body>
<nav class="top" aria-label="Site"><div class="wrap">
<a class="brand" href="index.html"><span class="logo" aria-hidden="true"></span>Patterns</a><span class="sep" aria-hidden="true">/</span><span class="here">{title}</span>
{tabs}
<button class="theme" id="theme" type="button">Light</button>
</div></nav>
<div class="course wrap">
<aside><button id="browse" class="run" aria-controls="syllabus" aria-expanded="false">Browse patterns</button>
<nav id="syllabus" aria-label="{title} lessons">{''.join(nav)}</nav></aside>
<div class="reading">{intro}{page}</div>
</div>
{theme_js}
<script>{{
const lessons={payload};
const practicePage="{site['file']}";
{js}
}}</script>
</body></html>
"""
