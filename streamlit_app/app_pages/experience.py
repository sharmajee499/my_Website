import streamlit as st

from lib import fmt_date, load_profile

p = load_profile()

st.title("Experience")
for job in p["experience"]:
    with st.container(border=True):
        st.subheader(job["title"])
        period = f"{fmt_date(job['start'])} – {fmt_date(job['end']) or 'Present'}"
        st.markdown(f"[{job['company']}]({job['company_url']})  \n:gray[{period} · {job['location']}]")
        st.markdown(job["description"])

st.header("Accomplishments", icon=":material/workspace_premium:")
for a in p["accomplishments"]:
    with st.container(border=True):
        st.markdown(f"**{a['title']}**")
        period = fmt_date(a["start"]) + (f" – {fmt_date(a['end'])}" if a.get("end") else "")
        st.markdown(f"[{a['organization']}]({a['organization_url']}) · :gray[{period}]")
        if a.get("description"):
            st.caption(a["description"])
        if a.get("certificate_url"):
            st.link_button("See certificate", a["certificate_url"], icon=":material/verified:")
