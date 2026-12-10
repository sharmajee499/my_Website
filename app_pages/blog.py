import streamlit as st

from lib import POSTS_DIR, fmt_date, load_posts, read_post, render_markdown

posts = load_posts()
by_slug = {p["slug"]: p for p in posts}
# ?post=<slug> opens a single post, so each post has a shareable link.
slug = st.query_params.get("post")


def open_post(post_slug: str) -> None:
    st.query_params["post"] = post_slug


def close_post() -> None:
    del st.query_params["post"]


if slug in by_slug:
    post = by_slug[slug]
    st.button("All posts", key="back_to_posts", icon=":material/arrow_back:", type="tertiary", on_click=close_post)
    st.title(post["title"])
    if post.get("date"):
        st.caption(fmt_date(post["date"], "%B %d, %Y"))
    if post.get("featured"):
        st.image(str(POSTS_DIR / slug / post["featured"]), width="stretch", alt="")
    render_markdown(read_post(slug), POSTS_DIR / slug)
else:
    st.title("Blog")
    query = st.text_input(
        "Search posts",
        key="q",
        bind="query-params",
        live=True,
        type="search",
        icon=":material/search:",
        placeholder="e.g. regression",
    )
    query = (query or "").strip().lower()
    shown = [p for p in posts if query in p["title"].lower()] if query else posts
    for post in shown:
        with st.container(border=True):
            img_col, text_col = st.columns([1, 3], vertical_alignment="center")
            if post.get("featured"):
                img_col.image(str(POSTS_DIR / post["slug"] / post["featured"]), width="stretch", alt="")
            text_col.subheader(post["title"])
            if post.get("date"):
                text_col.caption(fmt_date(post["date"], "%B %d, %Y"))
            text_col.button(
                "Read",
                key=f"read_{post['slug']}",
                icon=":material/arrow_forward:",
                icon_position="right",
                on_click=open_post,
                args=(post["slug"],),
            )
    if not shown:
        st.caption("No posts match that search.")
