import streamlit as st

from lib import load_profile

p = load_profile()

st.title("Projects")
cols = st.columns(2)
for i, proj in enumerate(p["projects"]):
    with cols[i % 2].container(border=True, height="stretch"):
        if proj.get("image"):
            # Thumbnail only; the title below names the project.
            st.image(proj["image"], width="stretch", alt="")
        st.subheader(proj["title"])
        st.markdown(proj["summary"])
        if proj.get("link"):
            st.link_button("View on GitHub", proj["link"], icon=":material/open_in_new:")
