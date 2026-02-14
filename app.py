import streamlit as st

st.set_page_config(
    page_title="Enterprise Sales Intelligence",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------
# DARK / LIGHT TOGGLE
# ----------------------------
dark_mode = st.sidebar.toggle("🌗 Dark Mode", value=True)

if dark_mode:
    bg = "#0F172A"
    text = "white"
    sub = "#94A3B8"
    card_text = "white"
else:
    bg = "#F9FAFB"
    text = "#111827"
    sub = "#4B5563"
    card_text = "white"

# ----------------------------
# CLEAN STYLING
# ----------------------------
st.markdown(f"""
<style>
.main {{
    background-color: {bg};
    color: {text};
}}

.hero {{
    padding: 60px 0 40px 0;
    text-align: center;
}}

.hero-title {{
    font-size: 44px;
    font-weight: 700;
    color: {text};
}}

.hero-sub {{
    font-size: 18px;
    color: {sub};
    margin-top: 10px;
}}

.card {{
    padding: 28px;
    border-radius: 16px;
    height: 200px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: 0.2s;
    color: {card_text};
}}

.card:hover {{
    transform: translateY(-4px);
}}

.card-title {{
    font-size: 20px;
    font-weight: 600;
}}

.card-text {{
    font-size: 14px;
    opacity: 0.9;
}}

div.stButton > button {{
    border-radius: 10px;
    height: 38px;
    font-weight: 600;
}}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HERO SECTION
# ----------------------------
st.markdown('<div class="hero">', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Enterprise Sales Intelligence Platform</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Descriptive • Diagnostic • Predictive • Prescriptive Analytics</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# ----------------------------
# GRID LAYOUT
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card" style="background: linear-gradient(135deg,#2563EB,#1D4ED8);">
        <div>
            <div class="card-title">📊 Basic Analysis</div>
            <div class="card-text">
                Revenue, profit, region & category breakdown.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Basic Analysis"):
        st.switch_page("pages/0_Basic_Analysis.py")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card" style="background: linear-gradient(135deg,#F59E0B,#D97706);">
        <div>
            <div class="card-title">📈 Forecast</div>
            <div class="card-text">
                Time-series forecasting with growth insights.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Forecast"):
        st.switch_page("pages/2_Forecast.py")

with col2:
    st.markdown("""
    <div class="card" style="background: linear-gradient(135deg,#10B981,#047857);">
        <div>
            <div class="card-title">🚀 Solution Engine</div>
            <div class="card-text">
                Discount simulation, elasticity modeling & optimization.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Solution Engine"):
        st.switch_page("pages/1_Overview.py")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card" style="background: linear-gradient(135deg,#8B5CF6,#6D28D9);">
        <div>
            <div class="card-title">📥 Executive Export</div>
            <div class="card-text">
                Generate structured executive PDF reports.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Download Report"):
        st.switch_page("pages/3_Download_Report.py")

st.markdown("---")
st.caption("Enterprise BI Platform | Built by Pratik")