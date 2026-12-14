"""Render a topic's learning article (e.g. prefix-learn.html) from articles/<name>.html. Called by build.py."""
from pathlib import Path
import html, json

E = html.escape
CSS = "a.solve{display:inline-flex;align-items:center;text-decoration:none}\n.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}\n"


def render(key, site, probs, style, theme_head, theme_js, tabs):
    art = site["learn"]
    body = (Path(__file__).resolve().parent / "articles" / art["source"]).read_text(encoding="utf-8")
    by_id = {p[0]: p for p in probs}
    practice = [[i, by_id[i][1], by_id[i][3], by_id[i][5], why] for i, why in art["practice"]]
    body = body.replace("__PRACTICE__", json.dumps(practice, ensure_ascii=False))
    css = style.replace("</style>", CSS + "</style>")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(art["title"])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
{css}
{theme_head}
</head>
<body>
<nav class="top" aria-label="Site"><div class="wrap">
<a class="brand" href="index.html"><span class="logo" aria-hidden="true"></span>Patterns</a><span class="sep" aria-hidden="true">/</span><span class="here">{E(site["name"])}</span>
{tabs}
<button class="theme" id="theme" type="button">Light</button>
</div></nav>
{body}
{theme_js}
</body>
</html>
"""
