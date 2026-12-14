"""One-time setup per machine: install an IPython startup hook.

The hook does nothing unless a kernel is started by Quarto for a project that
contains scripts/kernel_startup.py, so other notebooks are unaffected.

    python scripts/install_kernel_hook.py
"""
import pathlib

from IPython.paths import get_ipython_dir

HOOK = '''\
# Installed by the blog repo (scripts/install_kernel_hook.py).
# Runs <Quarto project>/scripts/kernel_startup.py when Quarto starts a kernel.
import os as _os, runpy as _runpy
_d = _os.environ.get("QUARTO_PROJECT_DIR")
if _d and _os.path.isfile(_os.path.join(_d, "scripts", "kernel_startup.py")):
    _runpy.run_path(_os.path.join(_d, "scripts", "kernel_startup.py"))
del _os, _runpy, _d
'''

startup = pathlib.Path(get_ipython_dir()) / "profile_default" / "startup"
startup.mkdir(parents=True, exist_ok=True)
target = startup / "50-quarto-project-startup.py"
target.write_text(HOOK)
print(f"Installed {target}")
