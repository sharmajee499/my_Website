import streamlit as st

import sections
from lib import load_profile

p = load_profile()

# One scrolling page, like the original Hugo site. These links jump to each section.
JUMP_LINKS = [
    ("About", "about"),
    ("Skills", "skills"),
    ("Experience", "experience"),
    ("Posts", "posts"),
    ("Projects", "projects"),
    ("Publications", "publications"),
    ("Contact", "contact"),
]
with st.container(horizontal=True, horizontal_alignment="center", gap="medium"):
    for label, anchor in JUMP_LINKS:
        st.markdown(f"[{label}](#{anchor})", width="content")

sections.about(p)
for section in (
    lambda: sections.skills(p),
    lambda: sections.experience(p),
    lambda: sections.accomplishments(p),
    sections.recent_posts,
    lambda: sections.projects(p),
    lambda: sections.publications(p),
    lambda: sections.contact(p),
):
    st.space("large")
    section()
