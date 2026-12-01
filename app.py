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
        st.Page("views/objective1.py", title="1: Storm forecasting (Jungho An)"),
        st.Page("views/objective2.py", title="2: Tide data cleaning (Teana Atia)"),
        st.Page("views/objective3.py", title="3: Extreme water events (Sagar Patel)"),
        st.Page(
            "views/objective4.py", title="4: Analysis & prediction (Devika Paranjpe)"
        ),
    ],
}
st.navigation(pages).run()

team = sorted(["Jungho An", "Teana Atia", "Devika Paranjpe", "Sagar Patel"])
st.sidebar.markdown("**Team members**")
st.sidebar.markdown("\n".join(f"- {name}" for name in team))

# Wider sidebar without a collapse button, course and project title above the page menu,
# smaller KPI numbers, bordered figure grid
st.markdown(
    """<style>
section[data-testid="stSidebar"] {width: 380px !important; min-width: 380px !important;}
[data-testid="stSidebarHeader"] {height: 1.5rem; padding-bottom: 0;}
[data-testid="stSidebarNav"]::before {content: "CSDP 725 Big Data Analytics"; display: block; padding: 0 1.5rem;
    font-size: 0.8rem; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: #16697A;}
[data-testid="stSidebarNavItems"]::before {content: "Ocean City Tide and Weather Data Analysis"; display: block;
    padding: 0.25rem 1.5rem 1rem 1.5rem; margin-bottom: 0.75rem; border-bottom: 1px solid rgba(49, 51, 63, 0.2);
    font-size: 1.25rem; font-weight: 700; line-height: 1.3; color: #0B2A3C;}
[data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"] {display: none !important;}
[data-testid="stMetricValue"] {font-size: 1.6rem;}
[data-testid="stSidebarUserContent"] {color: #1F2D36;}
[data-testid="stColumn"] > [data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stColumn"] > [data-testid="stVerticalBlockBorderWrapper"] > div,
[data-testid="stColumn"] > [data-testid="stVerticalBlockBorderWrapper"] > div > [data-testid="stVerticalBlock"] {height: 100%;}
[data-testid="stColumn"] > [data-testid="stVerticalBlockBorderWrapper"] > div > [data-testid="stVerticalBlock"]
    > [data-testid="stVerticalBlockBorderWrapper"]:last-child {flex: 1;}
.fig-grid {display: grid; gap: 16px; margin-bottom: 1rem;}
.fig-card {border: 1px solid rgba(49, 51, 63, 0.2); border-radius: 0.5rem; padding: 12px; background: #FFFFFF;
           display: flex; flex-direction: column;}
.fig-card img {width: 100%; object-fit: contain;}
.fig-title {font-weight: 600; margin-top: 10px; color: #1F2D36;}
.fig-note {font-size: 0.875rem; color: rgba(49, 51, 63, 0.6); margin-top: 4px;}
</style>""",
    unsafe_allow_html=True,
)
