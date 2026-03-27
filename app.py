import streamlit as st

from config.settings import APP_TITLE, APP_TAGLINE
from services.gemini_client import generate_roast
from prompts.roast_prompt import build_roast_prompt
from data.sample_resumes import SAMPLE_RESUMES
from utils.score_parser import parse_scores
from ui.layout import render_header, render_score_card


st.set_page_config(page_title=APP_TITLE)

render_header(APP_TITLE, APP_TAGLINE)


st.markdown("### Try Sample Resume")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Software Developer"):
        st.session_state["resume"] = SAMPLE_RESUMES["Software Developer"]

with col2:
    if st.button("Marketing Manager"):
        st.session_state["resume"] = SAMPLE_RESUMES["Marketing Manager"]

with col3:
    if st.button("Senior Manager"):
        st.session_state["resume"] = SAMPLE_RESUMES["Senior Manager"]


resume_text = st.text_area(
    "Paste Resume",
    value=st.session_state.get("resume",""),
    height=300
)


colA, colB = st.columns(2)

with colA:
    target_role = st.text_input("Target Role")

with colB:
    target_company = st.text_input("Target Company")


intensity = st.select_slider(
    "Roast Intensity",
    options=["🤝 Gentle","😬 Medium","🔥 Savage"],
    value="😬 Medium"
)


if st.button("🔥 Roast My Resume"):

    prompt = build_roast_prompt(
        resume_text,
        target_role,
        target_company,
        intensity
    )

    with st.spinner("Roasting... 🔥"):

        result = generate_roast(prompt)

    scores = parse_scores(result)

    st.markdown("## Resume Scorecard")

    render_score_card(scores)

    st.markdown("## 🔥 Roast")

    st.markdown(result)