import streamlit as st

st.set_page_config(
    page_title="Ocean City Tide & Weather",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)

pages = {
    "Overview": [
        st.Page("views/overview.py", title="Project overview", default=True),
        st.Page("views/data.py", title="Data at a glance"),
    ],
    "Objectives": [
        st.Page("views/objective1.py", title="1 · Storm forecasting (Jungho An)"),
        st.Page("views/objective2.py", title="2 · Tide data cleaning (Teana Atia)"),
        st.Page("views/objective3.py", title="3 · Extreme water events (Sagar Patel)"),
        st.Page(
            "views/objective4.py", title="4 · Analysis & prediction (Devika Paranjpe)"
        ),
    ],
}
st.navigation(pages).run()

team = sorted(["Jungho An", "Teana Atia", "Devika Paranjpe", "Sagar Patel"])
st.sidebar.markdown("**CSDP 725 Big Data Analytics**  \nTeam (A–Z)")
st.sidebar.markdown("\n".join(f"- {name}" for name in team))

# Wider sidebar without a collapse button, smaller KPI numbers
st.markdown(
    """<style>
section[data-testid="stSidebar"] {width: 380px !important; min-width: 380px !important;}
[data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"] {display: none !important;}
[data-testid="stMetricValue"] {font-size: 1.6rem;}
[data-testid="stSidebarUserContent"] {color: #1F2D36;}
</style>""",
    unsafe_allow_html=True,
)
