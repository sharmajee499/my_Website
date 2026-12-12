"""Home page sections, in the same order as the original Hugo site's single scrolling page."""
import streamlit as st

from lib import ROOT, background_image, fmt_date, load_posts, social_buttons

RECENT_POSTS = 3
BLOG_PAGE = "app_pages/blog.py"


def about(p: dict) -> None:
    # Like the original site, the About section sits on the mountain background photo.
    background_image("about")
    with st.container(key="about"):
        with st.container(horizontal=True, vertical_alignment="center", gap="large"):
            st.image("assets/images/avatar.jpg", width=260, alt=f"Portrait of {p['name']}")
            with st.container():
                st.title(p["name"], anchor="about")
                st.subheader(p["role"], anchor=False)
                social_buttons(p)

        st.header("Biography", icon=":material/history_edu:", anchor=False)
        st.markdown(p["bio"])

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Interests", icon=":material/interests:", anchor=False)
            st.markdown("\n".join(f"- {i}" for i in p["interests"]))
        with col2:
            st.subheader("Education", icon=":material/school:", anchor=False)
            for e in p["education"]:
                st.markdown(f"**{e['degree']}**  \n{e['institution']}")


def skills(p: dict) -> None:
    st.header("Skills", anchor="skills")
    with st.grid(4, min_column_width=150):
        for s in p["skills"]:
            with st.container(horizontal_alignment="center", gap="xsmall"):
                st.markdown(f"# :green[:material/{s['icon']}:]", text_alignment="center", anchors=False)
                st.markdown(f"**{s['name']}**", text_alignment="center")


def experience(p: dict) -> None:
    st.header("Experience", anchor="experience")
    for job in p["experience"]:
        with st.container(border=True):
            st.subheader(job["title"], anchor=False)
            period = f"{fmt_date(job['start'])} – {fmt_date(job['end']) or 'Present'}"
            company = f"[{job['company']}]({job['company_url']})" if job.get("company_url") else job["company"]
            st.markdown(f"{company}  \n:gray[{period} · {job['location']}]")
            st.markdown(job["description"])


def accomplishments(p: dict) -> None:
    st.header("Accomplishments", anchor="accomplishments")
    for a in p["accomplishments"]:
        with st.container(border=True):
            st.markdown(f"**{a['title']}**")
            org = f"[{a['organization']}]({a['organization_url']})" if a.get("organization_url") else a["organization"]
            period = fmt_date(a.get("start")) + (f" – {fmt_date(a['end'])}" if a.get("end") else "")
            st.markdown(f"{org} · :gray[{period}]" if period else org)
            if a.get("description"):
                st.caption(a["description"])
            if a.get("certificate_url"):
                st.link_button("See certificate", a["certificate_url"], icon=":material/verified:")


def recent_posts() -> None:
    st.header("Recent posts", anchor="posts")
    for post in load_posts()[:RECENT_POSTS]:
        with st.container(border=True):
            img_col, text_col = st.columns([1, 5], vertical_alignment="center")
            if post.get("featured"):
                img_col.image(str(ROOT / "assets/content/posts" / post["slug"] / post["featured"]), width="stretch", alt="")
            text_col.subheader(post["title"], anchor=False)
            if post.get("date"):
                text_col.caption(fmt_date(post["date"], "%B %d, %Y"))
            with text_col:
                st.page_link(BLOG_PAGE, label="Read", icon=":material/arrow_forward:", icon_position="right",
                             query_params={"post": post["slug"]})
    st.page_link(BLOG_PAGE, label="See all posts", icon=":material/article:")


def projects(p: dict) -> None:
    st.header("Projects", anchor="projects")
    grid = st.grid(3, min_column_width=280, border=True)
    for proj in p["projects"]:
        with grid.cell():
            if proj.get("image"):
                # Thumbnail only; the title below names the project.
                st.image(proj["image"], width="stretch", alt="")
            st.subheader(proj["title"], anchor=False)
            st.markdown(proj["summary"])
            if proj.get("link"):
                st.link_button("View on GitHub", proj["link"], icon=":material/open_in_new:")


def publications(p: dict) -> None:
    st.header("Recent publications", anchor="publications")
    for pub in p["publications"]:
        with st.container(border=True):
            st.subheader(pub["title"], anchor=False)
            st.markdown(f"{', '.join(pub['authors'])}  \n*{pub['venue']}*, {fmt_date(pub['date'], '%B %Y')}")
            with st.expander("Abstract", icon=":material/subject:"):
                st.markdown(pub["abstract"])
            if pub.get("url"):
                st.link_button("Read the paper", pub["url"], icon=":material/open_in_new:")


def contact(p: dict) -> None:
    st.header("Contact", anchor="contact")
    st.markdown(f"The best way to reach me is by email at [{p['email']}](mailto:{p['email']}).")
    social_buttons(p)
    resume = p.get("resume")
    if resume and (ROOT / resume).exists():
        st.download_button(
            "Download résumé",
            (ROOT / resume).read_bytes(),
            file_name="Sandesh_Sharma_Resume.pdf",
            mime="application/pdf",
            icon=":material/download:",
        )
