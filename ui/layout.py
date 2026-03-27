import streamlit as st

def render_header(title, tagline):

    st.title(title)
    st.markdown(f"#### {tagline}")
    st.markdown("---")


def render_score_card(scores):

    col1, col2, col3 = st.columns(3)

    with col1:
        impact = float(scores.get("impact","5").split("/")[0])
        st.metric("Impact Score", f"{impact}/10")
        st.progress(impact/10)

    with col2:
        clarity = float(scores.get("clarity","5").split("/")[0])
        st.metric("Clarity Score", f"{clarity}/10")
        st.progress(clarity/10)

    with col3:
        role = float(scores.get("role","5").split("/")[0])
        st.metric("Role Alignment", f"{role}/10")
        st.progress(role/10)