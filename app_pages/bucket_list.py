import streamlit as st

from lib import ROOT

st.title("The bucket list")
st.markdown((ROOT / "assets" / "content" / "pages" / "bucket_list.md").read_text(encoding="utf-8"))
