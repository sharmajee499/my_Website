import streamlit as st

# No global page_title: each st.Page title below becomes its own browser-tab title.
# The tiger is the browser-tab icon, as on the original Hugo site.
st.set_page_config(page_icon="assets/images/tiger.png", layout="wide")

pages = [
    st.Page(
        "app_pages/home.py",
        title="Home",
        icon=":material/home:",
        default=True,
        help="About, skills, experience, recent posts, projects, publications, and contact, on one page.",
    ),
    st.Page(
        "app_pages/blog.py",
        title="Blog",
        icon=":material/article:",
        url_path="blog",
        help="Posts on statistics and machine learning. Search by title.",
    ),
    st.Page(
        "app_pages/bucket_list.py",
        title="Bucket list",
        icon=":material/checklist:",
        help="Things I want to do someday, and the ones already done.",
    ),
]

st.navigation(pages, position="top").run()
