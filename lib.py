"""Shared helpers: load site data and render Markdown that contains local images."""
import re
from datetime import date, datetime
from pathlib import Path

import streamlit as st
import yaml

ROOT = Path(__file__).parent
POSTS_DIR = ROOT / "assets" / "content" / "posts"
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")


@st.cache_data
def load_profile() -> dict:
    return yaml.safe_load((ROOT / "assets" / "content" / "profile" / "profile.yaml").read_text(encoding="utf-8"))


@st.cache_data
def load_posts() -> list[dict]:
    posts = []
    for d in POSTS_DIR.iterdir():
        meta_file = d / "meta.yaml"
        if not meta_file.exists():
            continue
        meta = yaml.safe_load(meta_file.read_text(encoding="utf-8"))
        meta["slug"] = d.name
        posts.append(meta)
    # Newest first; undated posts go last
    return sorted(posts, key=lambda p: p.get("date") or "", reverse=True)


@st.cache_data
def read_post(slug: str) -> str:
    return (POSTS_DIR / slug / "post.md").read_text(encoding="utf-8")


def fmt_date(value, fmt: str = "%b %Y") -> str:
    if not value:
        return ""
    if isinstance(value, (date, datetime)):
        return value.strftime(fmt)
    return datetime.fromisoformat(str(value)[:10]).strftime(fmt)


def render_markdown(md: str, base: Path) -> None:
    """st.markdown can't show local image files, so split them out and use st.image."""
    pos = 0
    for m in IMAGE_RE.finditer(md):
        text = md[pos:m.start()].strip()
        if text:
            st.markdown(text)
        alt_text, src = m.group(1), m.group(2)
        # The Markdown alt text doubles as the visible caption; without one the
        # image gets no alt, so Streamlit falls back to its default name.
        if src.startswith(("http://", "https://")):
            st.image(src, caption=alt_text or None, alt=alt_text or None)
        else:
            path = base / src
            if path.exists():
                st.image(str(path), caption=alt_text or None, alt=alt_text or None)
        pos = m.end()
    rest = md[pos:].strip()
    if rest:
        st.markdown(rest)


SOCIAL_ICONS = {
    "github": ":material/code:",
    "linkedin": ":material/work:",
    "twitter": ":material/tag:",
}


def social_buttons(profile: dict) -> None:
    """Email plus social profiles as a responsive row of link buttons."""
    with st.container(horizontal=True):
        st.link_button("Email", f"mailto:{profile['email']}", icon=":material/mail:")
        for s in profile.get("social", []):
            icon = SOCIAL_ICONS.get(s["label"].lower(), ":material/link:")
            st.link_button(s["label"], s["url"], icon=icon)
