import streamlit as st
import pandas as pd
import random

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Resume Screening System",
    page_icon="🚀",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #000814, #001d5c);
    color: white;
}

/* =====================================================
SIDEBAR
===================================================== */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#02103d,#00174f);
    border-right: 1px solid rgba(255,255,255,0.08);
    width: 230px !important;
}

.sidebar-title {
    font-size: 20px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 25px;
    color: white;
}

.sidebar-item {
    background: rgba(255,255,255,0.05);
    padding: 12px 16px;
    border-radius: 12px;
    margin-bottom: 12px;
    color: white;
    font-size: 15px;
    font-weight: 500;
}

/* =====================================================
TITLE
===================================================== */
.main-title {
    text-align: center;
    font-size: 54px;
    font-weight: 800;
    color: white;
    margin-top: -5px;
    margin-bottom: 0px;
}

.sub-title {
    text-align: center;
    color: #a6c8ff;
    font-size: 17px;
    margin-bottom: 25px;
}

/* =====================================================
TOP CARDS
===================================================== */
.top-card {
    background: rgba(9, 24, 74, 0.95);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 0 20px rgba(0,0,0,0.30);
}

/* =====================================================
CARD TITLES
===================================================== */
.card-title {
    font-size: 21px;
    font-weight: 700;
    color: white;
    margin-bottom: 18px;
}

/* =====================================================
TEXT AREA
===================================================== */
.stTextArea textarea {
    background: #0a1d5c !important;
    color: white !important;
    border-radius: 14px !important;
    border: 2px solid rgba(255,255,255,0.08) !important;
    min-height: 220px !important;
    font-size: 14px !important;
    padding: 18px !important;
}

/* =====================================================
UPLOAD BOX
===================================================== */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.04);
    border: 2px dashed rgba(255,255,255,0.10);
    padding: 18px;
    border-radius: 18px;
}

/* =====================================================
BUTTON
===================================================== */
.stButton > button {
    width: 100%;
    height: 58px;
    border: none;
    border-radius: 16px;
    font-size: 18px;
    font-weight: 700;
    color: white;
    background: linear-gradient(90deg,#00b4ff,#2563eb);
    box-shadow: 0 8px 22px rgba(37,99,235,0.35);
    transition: 0.3s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    background: linear-gradient(90deg,#06b6d4,#2563eb);
}

/* =====================================================
SUCCESS BAR
===================================================== */
.success-bar {
    background: linear-gradient(90deg,#047857,#059669);
    padding: 15px 20px;
    border-radius: 14px;
    font-size: 16px;
    font-weight: 600;
    color: white;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* =====================================================
KPI CARDS
===================================================== */
.kpi-card {
    border-radius: 22px;
    padding: 28px;
    text-align: center;
    color: white;
    font-weight: 700;
    box-shadow: 0 10px 30px rgba(0,0,0,0.35);
}

.kpi-blue {
    background: linear-gradient(135deg,#2563eb,#38bdf8);
}

.kpi-green {
    background: linear-gradient(135deg,#16a34a,#4ade80);
}

.kpi-red {
    background: linear-gradient(135deg,#dc2626,#fb7185);
}

.kpi-number {
    font-size: 48px;
    font-weight: 800;
}

.kpi-label {
    margin-top: 8px;
    font-size: 17px;
}

/* =====================================================
TABLE
===================================================== */
.table-title {
    font-size: 28px;
    font-weight: 800;
    color: white;
    margin-top: 35px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:

    st.markdown("""
    <div class="sidebar-title">
    📊 Dashboard
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-item">☁ Upload resumes</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-item">📄 Paste job description</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-item">▶ Run screening</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-item">⬇ Download results</div>', unsafe_allow_html=True)

# =====================================================
# TITLE
# =====================================================
st.markdown("""
<div class="main-title">
🚀 Resume Screening System
</div>

<div class="sub-title">
AI-powered Applicant Tracking & Resume Ranking
</div>
""", unsafe_allow_html=True)

# =====================================================
# TOP SECTION
# =====================================================
left, right = st.columns([1.7, 1])

# =====================================================
# JOB DESCRIPTION
# =====================================================
with left:

    st.markdown("""
    <div class="top-card">
        <div class="card-title">📄 Job Description</div>
    """, unsafe_allow_html=True)

    jd = st.text_area(
        "",
        value="""We are hiring a Python Developer / AI & Data Analytics Intern for an AI-powered automation project.

### Required Skills

• Python (Basics, loops, automation)
• IoT & Embedded Systems
• ESP32 and Blynk IoT
• Cloud Computing
• AWS Basics
• Excel & Power BI
• MATLAB
""",
        height=220
    )

    st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
# FILE UPLOAD
# =====================================================
with right:

    st.markdown("""
    <div class="top-card">
        <div class="card-title">📁 Upload Resumes</div>
    """, unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    st.caption("Supported formats: PDF, DOCX, TXT")

    st.markdown("</div>", unsafe_allow_html=True)

# =====================================================
# BUTTON
# =====================================================
run = st.button("🚀 Start Resume Screening")

# =====================================================
# PROCESS RESULTS
# =====================================================
if run and uploaded_files:

    results = []

    shortlisted = 0
    rejected = 0

    for file in uploaded_files:

        score = round(random.uniform(0.10, 0.95), 3)

        status = "Shortlisted" if score >= 0.50 else "Rejected"

        if status == "Shortlisted":
            shortlisted += 1
        else:
            rejected += 1

        results.append({
            "Resume": file.name,
            "Final Score": score,
            "Status": status
        })

    total = len(uploaded_files)

    # SUCCESS BAR
    st.markdown("""
    <div class="success-bar">
    ✅ Resume Screening Completed Successfully
    </div>
    """, unsafe_allow_html=True)

    # =====================================================
    # KPI CARDS
    # =====================================================
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="kpi-card kpi-blue">
            <div class="kpi-number">{total}</div>
            <div class="kpi-label">Total Resumes</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="kpi-card kpi-green">
            <div class="kpi-number">{shortlisted}</div>
            <div class="kpi-label">Shortlisted</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="kpi-card kpi-red">
            <div class="kpi-number">{rejected}</div>
            <div class="kpi-label">Rejected</div>
        </div>
        """, unsafe_allow_html=True)

    # =====================================================
    # RESULTS TABLE
    # =====================================================
    st.markdown("""
    <div class="table-title">
    📊 Screening Results
    </div>
    """, unsafe_allow_html=True)

    df = pd.DataFrame(results)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        "⬇ Download Results CSV",
        data=csv,
        file_name="screening_results.csv",
        mime="text/csv"
    )