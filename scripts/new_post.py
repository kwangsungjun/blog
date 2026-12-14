"""Create a new post by copying one of the sample posts.

    python scripts/new_post.py math        "My Title"
    python scripts/new_post.py experiment  "My Title"
    python scripts/new_post.py interactive "My Title"

Creates posts/YYYY-MM-DD-my-title/index.qmd with the new title and today's
date, marked `draft: true` so it is not listed until you remove that line.
"""
import datetime
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = {
    "math": "sample-math",
    "experiment": "sample-experiment",
    "interactive": "sample-interactive",
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    return re.sub(r"[\s_-]+", "-", slug).strip("-") or "post"


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] not in TEMPLATES:
        sys.exit(__doc__)
    kind, title = sys.argv[1], sys.argv[2]
    today = datetime.date.today().isoformat()
    src = ROOT / "posts" / TEMPLATES[kind]
    dst = ROOT / "posts" / f"{today}-{slugify(title)}"
    if dst.exists():
        sys.exit(f"{dst} already exists")

    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("*.quarto_ipynb", "*_files"))
    qmd = dst / "index.qmd"
    text = qmd.read_text(encoding="utf-8")
    title_yaml = title.replace('"', '\\"')
    text = re.sub(r'^title: .*$', f'title: "{title_yaml}"', text, count=1, flags=re.M)
    text = re.sub(r'^date: .*$', f"date: {today}\ndraft: true", text, count=1, flags=re.M)
    text = re.sub(r'^categories: .*$', "categories: []", text, count=1, flags=re.M)
    text = re.sub(r'^description: .*$', 'description: ""', text, count=1, flags=re.M)
    qmd.write_text(text, encoding="utf-8")
    print(f"Created {qmd.relative_to(ROOT)}")
    print("Preview with:  quarto preview " + str(qmd.relative_to(ROOT)))


if __name__ == "__main__":
    main()
