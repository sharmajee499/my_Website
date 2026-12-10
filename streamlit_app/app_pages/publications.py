import streamlit as st

from lib import fmt_date, load_profile

p = load_profile()

st.title("Publications")
for pub in p["publications"]:
    with st.container(border=True):
        st.subheader(pub["title"])
        st.markdown(f"{', '.join(pub['authors'])}  \n*{pub['venue']}*, {fmt_date(pub['date'], '%B %Y')}")
        with st.expander("Abstract", icon=":material/subject:"):
            st.markdown(pub["abstract"])
        if pub.get("url"):
            st.link_button("Read the paper", pub["url"], icon=":material/open_in_new:")
