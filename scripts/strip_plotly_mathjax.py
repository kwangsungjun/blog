"""Quarto post-render hook.

Plotly's notebook renderer always injects its own MathJax 3 <script> tag into
each figure. That second MathJax overrides Quarto's MathJax and breaks every
equation on the page, so we remove it from the rendered HTML.
"""
import os
import pathlib
import re

TAG = re.compile(r'<script[^>]+src="[^"]*mathjax/3[^"]*tex-svg[^"]*"[^>]*></script>')

files = os.environ.get("QUARTO_PROJECT_OUTPUT_FILES", "").split("\n")
out_dir = pathlib.Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
paths = [pathlib.Path(f) for f in files if f.endswith(".html")] or out_dir.rglob("*.html")

for p in paths:
    if not p.exists():
        continue
    html = p.read_text(encoding="utf-8")
    new = TAG.sub("", html)
    if new != html:
        p.write_text(new, encoding="utf-8")
