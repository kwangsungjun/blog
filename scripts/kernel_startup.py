"""Runs at the start of every Jupyter kernel that Quarto launches for this blog.

Loaded by the IPython startup hook that `scripts/install_kernel_hook.py`
installs. It runs before Quarto's own setup code.

Plotly's notebook renderer (the one Quarto uses) hard-codes
`include_mathjax="cdn"`, which adds a MathJax 3 <script> to every figure.
That second MathJax replaces Quarto's MathJax on the page and breaks every
equation. Here we stop Plotly from emitting it.
"""
try:
    import plotly.io as _pio

    _orig_to_html = _pio.to_html

    if not getattr(_orig_to_html, "_blog_no_mathjax", False):

        def _to_html(*args, **kwargs):
            if kwargs.get("include_mathjax") == "cdn":
                kwargs["include_mathjax"] = False
            return _orig_to_html(*args, **kwargs)

        _to_html._blog_no_mathjax = True
        _pio.to_html = _to_html
except ImportError:
    pass
