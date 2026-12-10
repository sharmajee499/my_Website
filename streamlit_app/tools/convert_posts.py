"""One-off converter: Hugo/blogdown posts (rendered HTML) -> Markdown for the Streamlit app.

Usage (from repo root):  python streamlit_app/tools/convert_posts.py
Reads  content/post/<dir>/  (+ static/post/ for older figure paths)
Writes streamlit_app/content/posts/<slug>/post.md, images/, and meta.yaml
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml
from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / "content" / "post"
STATIC = REPO / "static"
OUT = REPO / "streamlit_app" / "content" / "posts"

# Source dir -> (html file, rmd file). Fallback titles for files without front matter.
EXTRA = {
    "cross_validation": {"title": "Cross-Validation", "date": None},
}


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def strip_front_matter(text: str) -> str:
    return re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.S)


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def resolve_image(src: str, post_dir: Path) -> Path | None:
    src = unquote(src.replace("{{< blogdown/postref >}}", ""))
    cand = STATIC / src.lstrip("/") if src.startswith("/") else post_dir / src
    return cand if cand.exists() else None


def convert(post_dir: Path):
    htmls = [p for p in post_dir.glob("*.html")]
    html_path = post_dir / "index.html" if (post_dir / "index.html").exists() else (htmls[0] if htmls else None)
    if html_path is None:
        return None
    rmds = list(post_dir.glob("*.Rmd"))
    meta = front_matter(html_path) or (front_matter(rmds[0]) if rmds else {})
    meta = {**EXTRA.get(post_dir.name, {}), **{k: v for k, v in meta.items() if v}}
    if not meta.get("title"):
        print(f"skip {post_dir.name}: no title", file=sys.stderr)
        return None

    slug = slugify(post_dir.name)
    out = OUT / slug
    if out.exists():
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)

    soup = BeautifulSoup(strip_front_matter(html_path.read_text(encoding="utf-8")), "html.parser")
    for tag in soup.find_all(["script", "style"]):
        tag.decompose()
    for img in soup.find_all("img"):
        found = resolve_image(img.get("src", ""), post_dir)
        if found is None:
            print(f"  missing image in {slug}: {img.get('src')}", file=sys.stderr)
            img.decompose()
            continue
        name = slugify(found.stem) + found.suffix.lower()
        shutil.copy2(found, out / "images" / name)
        img["src"] = f"images/{name}"
        # Unwrap links around images so the app can render them with st.image
        if img.parent.name == "a":
            img.parent.unwrap()

    # Protect MathJax spans from pandoc escaping; restore as $...$ / $$...$$ afterwards
    maths = []
    for span in soup.select("span.math"):
        tex = span.get_text()
        display = "display" in span.get("class", [])
        tex = re.sub(r"^\\[(\[]|\\[)\]]$", "", tex.strip()).strip()
        maths.append(f"$${tex}$$" if display else f"${tex}$")
        span.replace_with(f"MATHTOKEN{len(maths) - 1}X")

    md = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm+tex_math_dollars-raw_html", "--wrap=none"],
        input=str(soup), capture_output=True, text=True, check=True,
    ).stdout
    md = re.sub(r"MATHTOKEN(\d+)X", lambda m: maths[int(m.group(1))], md)
    (out / "post.md").write_text(md.strip() + "\n", encoding="utf-8")

    featured = next(iter(sorted(post_dir.glob("featured.*"))), None)
    if featured:
        shutil.copy2(featured, out / ("featured" + featured.suffix.lower()))
    date = meta.get("date")
    info = {
        "title": meta["title"],
        "date": str(date) if date else None,
        "tags": meta.get("tags") or [],
        "summary": meta.get("summary") or "",
        "featured": ("featured" + featured.suffix.lower()) if featured else None,
        "source": str(post_dir.relative_to(REPO)),
    }
    (out / "meta.yaml").write_text(yaml.safe_dump(info, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return slug


if __name__ == "__main__":
    done = [s for d in sorted(SRC.iterdir()) if d.is_dir() and (s := convert(d))]
    print(f"converted {len(done)} posts: {', '.join(done)}")
