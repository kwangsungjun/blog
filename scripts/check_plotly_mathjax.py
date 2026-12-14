"""Quarto post-render check.

Plotly must not add its own MathJax (see scripts/kernel_startup.py). If a page
still contains it, the kernel hook is not installed on this machine: fail the
render so the broken page is never published.
"""
import os
import pathlib
import re
import sys

TAG = re.compile(r'<script[^>]+src="[^"]*mathjax/3[^"]*"')

out_dir = pathlib.Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
bad = [p for p in out_dir.rglob("*.html") if TAG.search(p.read_text(encoding="utf-8"))]
if bad:
    print("ERROR: Plotly injected its own MathJax, which breaks equations on:", file=sys.stderr)
    for p in bad:
        print(f"  {p}", file=sys.stderr)
    print("Run `python scripts/install_kernel_hook.py` once, then re-render those posts.", file=sys.stderr)
    sys.exit(1)
