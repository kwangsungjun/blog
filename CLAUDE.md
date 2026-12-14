# Blog (Quarto)

- Quarto website; posts live in `posts/YYYY-MM-DD-slug/index.qmd`. Site config: `_quarto.yml`; per-post defaults: `posts/_metadata.yml`.
- Code cells are frozen (`freeze: true` under posts/). After changing a post's code, run `quarto render <file>` locally and commit the updated `_freeze/` — CI does not execute code.
- Cross-refs: `{#eq-x}`/`@eq-x`, `::: {#thm-x}` / `@thm-x`, figure cells `#| label: fig-x`. Leave blank lines around `:::` fences.
- Citations: add BibTeX to `references.bib`, cite with `[@key]`.
- Do not commit `_site/` or `.quarto/`. Deployment: `.github/workflows/publish.yml` publishes to the `gh-pages` branch on push to `master`.
- Plotly figures: Plotly's notebook renderer injects its own MathJax 3, which breaks Quarto's math. `scripts/kernel_startup.py` disables it at kernel start (requires the one-time hook from `python scripts/install_kernel_hook.py`); `scripts/check_plotly_mathjax.py` fails the render if it slips through. Do not remove these.
