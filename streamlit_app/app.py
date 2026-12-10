import streamlit as st

# No global page_title: each st.Page title below becomes its own browser-tab title.
st.set_page_config(page_icon=":material/insights:", layout="centered")

pages = [
    st.Page(
        "app_pages/home.py",
        title="About",
        icon=":material/person:",
        default=True,
        help="Who I am: biography, interests, education, and skills.",
    ),
    st.Page(
        "app_pages/experience.py",
        title="Experience",
        icon=":material/work:",
        help="Work history and accomplishments, with links to certificates.",
    ),
    st.Page(
        "app_pages/projects.py",
        title="Projects",
        icon=":material/code:",
        help="Selected data projects, each with a link to its source on GitHub.",
    ),
    st.Page(
        "app_pages/blog.py",
        title="Blog",
        icon=":material/article:",
        url_path="blog",
        help="Posts on statistics and machine learning. Search by title.",
    ),
    st.Page(
        "app_pages/publications.py",
        title="Publications",
        icon=":material/menu_book:",
        help="Published papers with abstracts and links to the full text.",
    ),
    st.Page(
        "app_pages/bucket_list.py",
        title="Bucket list",
        icon=":material/checklist:",
        help="Things I want to do someday, and the ones already done.",
    ),
    st.Page(
        "app_pages/contact.py",
        title="Contact",
        icon=":material/mail:",
        help="Email and social links for getting in touch.",
    ),
]

st.navigation(pages, position="top").run()
