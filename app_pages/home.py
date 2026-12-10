import streamlit as st

from lib import load_profile, social_buttons

p = load_profile()

left, right = st.columns([1, 2.4], vertical_alignment="center")
left.image("assets/images/avatar.jpg", width="stretch", alt=f"Portrait of {p['name']}")
with right:
    st.title(p["name"])
    st.subheader(p["role"])
    social_buttons(p)

st.header("Biography", icon=":material/history_edu:")
st.markdown(p["bio"])

col1, col2 = st.columns(2)
with col1:
    st.subheader("Interests", icon=":material/interests:")
    st.markdown("\n".join(f"- {i}" for i in p["interests"]))
with col2:
    st.subheader("Education", icon=":material/school:")
    for e in p["education"]:
        st.markdown(f"**{e['degree']}**  \n{e['institution']}")

st.subheader("Skills", icon=":material/build:")
st.markdown(" ".join(f":blue-badge[{s}]" for s in p["skills"]))
