"""Shared helpers: load site data and render Markdown that contains local images."""
import base64
import re
from datetime import date, datetime
from pathlib import Path

import streamlit as st
import yaml

ROOT = Path(__file__).parent
POSTS_DIR = ROOT / "assets" / "content" / "posts"
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")


PROFILE_FILE = ROOT / "assets" / "content" / "profile" / "profile.yaml"

# The cached loaders below take the files' modification times as an argument (not
# underscore-prefixed, so they are part of the cache key). An
# edit to profile.yaml or a post then shows up on the next rerun instead of staying cached.


def load_profile() -> dict:
    return _load_profile(PROFILE_FILE.stat().st_mtime)


@st.cache_data
def _load_profile(mtime: float) -> dict:
    return yaml.safe_load(PROFILE_FILE.read_text(encoding="utf-8"))


@st.cache_data
def _image_data_uri(path: str) -> str:
    return "data:image/jpeg;base64," + base64.b64encode((ROOT / path).read_bytes()).decode()


def background_image(key: str, image: str = "assets/images/background.jpg") -> None:
    """Put a background photo behind the container created with st.container(key=key).

    Theme config has no background-image option, so this is a small CSS rule scoped
    to that container's .st-key-<key> class. A translucent wash in the page's own
    background color keeps text readable in both light and dark mode.
    """
    wash = "rgba(21, 19, 15, 0.85)" if st.context.theme.type == "dark" else "rgba(251, 249, 244, 0.87)"
    st.html(
        f"""<style>
.st-key-{key} {{
  background-image: linear-gradient({wash}, {wash}), url("{_image_data_uri(image)}");
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  border-radius: 1rem;
  padding: 1.75rem;
}}
@media (max-width: 640px), (hover: none) {{
  .st-key-{key} {{ background-attachment: scroll; padding: 1.25rem; }}
}}
</style>"""
    )


def load_posts() -> list[dict]:
    stamp = max((f.stat().st_mtime for f in POSTS_DIR.glob("*/meta.yaml")), default=0.0)
    return _load_posts(stamp, len(list(POSTS_DIR.iterdir())))


@st.cache_data
def _load_posts(stamp: float, count: int) -> list[dict]:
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


def read_post(slug: str) -> str:
    return _read_post(slug, (POSTS_DIR / slug / "post.md").stat().st_mtime)


@st.cache_data
def _read_post(slug: str, mtime: float) -> str:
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
