import streamlit as st

from lib import ROOT, load_profile, social_buttons

p = load_profile()

st.title("Contact")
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
