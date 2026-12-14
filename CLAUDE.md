# Blog (Quarto)

- Quarto website. Posts: `posts/<slug>/index.qmd`. Site config: `_quarto.yml`. Per-post defaults: `posts/_metadata.yml`.
- The three sample posts are the templates: `posts/sample-math`, `posts/sample-experiment`, `posts/sample-interactive`. Each starts with an HTML-comment cheat sheet. Create new posts with `python scripts/new_post.py {math|experiment|interactive} "Title"` and follow the matching template's structure and conventions.
- Shared LaTeX macros live in `_macros.qmd`; posts include it with `{{< include /_macros.qmd >}}`.
- Cross-refs: `{#eq-x}`/`@eq-x`, `::: {#thm-x}` (also def/lem/cor/exm), code cells `#| label: fig-x` / `tbl-x`. Leave blank lines around `:::` fences. OJS variable names are page-global and must be unique.
- Citations: add BibTeX to `references.bib`, cite with `[@key]`.
- Code cells are frozen (`freeze: true` under posts/). After changing a post's code, run `quarto render <file>` and commit the updated `_freeze/`. CI never executes code.
- Plotly figures: Plotly's notebook renderer injects its own MathJax 3, which breaks Quarto's math. `scripts/kernel_startup.py` disables it at kernel start (requires the one-time hook from `python scripts/install_kernel_hook.py`). `scripts/check_plotly_mathjax.py` fails the render if it slips through. Do not remove these.
- Never commit `_site/` or `.quarto/`. Deployment: `.github/workflows/publish.yml` publishes to the `gh-pages` branch on push to `master`.
