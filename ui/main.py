import streamlit as st
import pandas as pd
import altair as alt
import sys
import os
import time
from pathlib import Path

# Add root directory to sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
sys.path.append(ROOT_DIR)

ASSETS_DIR = os.path.join(SCRIPT_DIR, 'assets')
LOGO_PATH = os.path.join(ASSETS_DIR, 'logo.jpg')
FAVICON_PATH = os.path.join(ASSETS_DIR, 'favicon.png')

from app.core.business_intelligence import BusinessIntelligenceEngine
from app.core.data_risk_engine import DataRiskEngine
from app.core.reality_estimator import RealityEstimator
from app.core.report_generator import ReportGenerator
from app.core.data_generator import RealEstateGenerator

# Page Configuration
_favicon = FAVICON_PATH if os.path.exists(FAVICON_PATH) else "✨"
st.set_page_config(
    page_title="NovaReality | Ultra-Premium AI Suite",
    page_icon=_favicon,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Ultra-Premium Glassmorphism & iOS 26 Aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* FORCE STRICT DARK MODE EVERYWHERE */
    html, body, .stApp, section[data-testid="stSidebar"], div[data-baseweb="popover"], div[data-baseweb="menu"] {
        color-scheme: dark !important;
        background-color: #020617 !important;
        color: #f8fafc !important;
    }

    /* HIDE STREAMLIT BRANDING ONLY - keep sidebar and its toggle intact */
    #MainMenu { visibility: hidden !important; display: none !important; }
    footer { visibility: hidden !important; display: none !important; }
    [data-testid="stDecoration"] { display: none !important; }
    [data-testid="stStatusWidget"] { display: none !important; }
    [data-testid="stAppDeployButton"] { display: none !important; }
    .stAppDeployButton { display: none !important; }

    /* Make header bar transparent and slim - but keep it in DOM for sidebar toggle */
    [data-testid="stHeader"] {
        background: transparent !important;
        border-bottom: none !important;
        height: 2.5rem !important;
    }

    /* ALWAYS show the sidebar toggle/collapse arrow button */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"],
    [data-testid="stSidebarToggle"],
    button[aria-label="Close sidebar"],
    button[aria-label="Open sidebar"],
    button[aria-label="Collapse sidebar"],
    button[aria-label="Expand sidebar"] {
        visibility: visible !important;
        display: flex !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        z-index: 9999 !important;
    }

    /* SIDEBAR always visible and styled */
    section[data-testid="stSidebar"] {
        visibility: visible !important;
        display: block !important;
        min-width: 240px !important;
    }

    /* Global Shifting Space Background */
    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(15, 23, 42, 1) 0%, rgba(2, 6, 23, 1) 50%, rgba(10, 15, 30, 1) 100%) !important;
        background-attachment: fixed !important;
        color: #f8fafc !important;
    }

    /* Animated Ambient Lights */
    .stApp::before {
        content: '';
        position: fixed;
        top: -10%; left: -10%;
        width: 50vw; height: 50vw;
        background: radial-gradient(circle, rgba(99, 102, 241, 0.15) 0%, rgba(0,0,0,0) 70%);
        pointer-events: none;
        z-index: 0;
    }

    .stApp::after {
        content: '';
        position: fixed;
        bottom: -10%; right: -10%;
        width: 50vw; height: 50vw;
        background: radial-gradient(circle, rgba(168, 85, 247, 0.12) 0%, rgba(0,0,0,0) 70%);
        pointer-events: none;
        z-index: 0;
    }

    /* Header styling */
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif !important;
    }

    .brand-title {
        font-family: 'Outfit', sans-serif;
        font-size: 3.2rem !important;
        font-weight: 800;
        background: linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
        margin-bottom: 0.2rem;
    }

    .brand-subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        font-weight: 400;
        margin-bottom: 2rem;
    }

    /* Glass Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.45) !important;
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 1.5rem;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
        margin-bottom: 1.5rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .glass-card:hover {
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 25px 60px rgba(99, 102, 241, 0.15);
        transform: translateY(-2px);
    }

    /* Metrics Styling */
    div[data-testid="stMetric"] {
        background: rgba(15, 23, 42, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 20px !important;
        padding: 1rem 1.2rem !important;
        box-shadow: inset 0 1px 1px rgba(255,255,255,0.05);
    }

    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #f8fafc !important;
        font-weight: 700 !important;
        font-size: 1.8rem !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 16px !important;
        padding: 0.65rem 1.6rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        box-shadow: 0 10px 25px rgba(79, 70, 229, 0.4) !important;
        transition: all 0.25s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) scale(1.02) !important;
        box-shadow: 0 15px 30px rgba(124, 58, 237, 0.6) !important;
    }

    /* Custom Badges */
    .badge {
        display: inline-block;
        padding: 0.35rem 0.85rem;
        border-radius: 9999px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .badge-green { background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(52, 211, 153, 0.4); }
    .badge-orange { background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid rgba(251, 191, 36, 0.4); }
    .badge-red { background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid rgba(248, 113, 113, 0.4); }
    .badge-purple { background: rgba(168, 85, 247, 0.2); color: #c084fc; border: 1px solid rgba(192, 132, 252, 0.4); }

    /* Input text area & file uploader */
    textarea, input {
        border-radius: 14px !important;
        background: rgba(15, 23, 42, 0.8) !important;
        color: #f8fafc !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.75) !important;
        backdrop-filter: blur(25px);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session Engines
if 'biz_engine' not in st.session_state:
    st.session_state.biz_engine = BusinessIntelligenceEngine()
if 'risk_engine' not in st.session_state:
    st.session_state.risk_engine = DataRiskEngine()
if 'reality_engine' not in st.session_state:
    st.session_state.reality_engine = RealityEstimator()
if 'report_gen' not in st.session_state:
    st.session_state.report_gen = ReportGenerator()
if 'data_gen' not in st.session_state:
    st.session_state.data_gen = RealEstateGenerator()

# Global State Variables
if 'data' not in st.session_state:
    st.session_state.data = None
if 'problem_analysis' not in st.session_state:
    st.session_state.problem_analysis = None
if 'risk_analysis' not in st.session_state:
    st.session_state.risk_analysis = None
if 'reality_analysis' not in st.session_state:
    st.session_state.reality_analysis = None

# Sidebar Navigation
with st.sidebar:
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, width=100)
    st.markdown("## NovaReality")
    st.caption("AI Feasibility & Assessment Engine")
    st.markdown("---")

    page = st.radio(
        "Navigation Menu",
        [
            "0. About / README",
            "1. Business Intelligence",
            "2. Data Quality Engine",
            "3. Model Reality Check",
            "4. Final Report",
            "5. Dataset Generator"
        ]
    )

    st.markdown("---")

    # Issue #5 Fix: Only show dataset status on steps where dataset is relevant
    if page in ["2. Data Quality Engine", "3. Model Reality Check", "4. Final Report", "5. Dataset Generator"]:
        if st.session_state.data is not None:
            st.markdown(
                f"""
                <div class="glass-card" style="padding: 0.8rem 1rem; margin-bottom: 0;">
                    <span class="badge badge-green">Dataset Active</span>
                    <p style="margin-top: 0.5rem; margin-bottom: 0; font-size: 0.85rem; color: #cbd5e1;">
                        <strong>{len(st.session_state.data)}</strong> rows loaded
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                """
                <div class="glass-card" style="padding: 0.8rem 1rem; margin-bottom: 0;">
                    <span class="badge badge-orange">No Data Loaded</span>
                    <p style="margin-top: 0.5rem; margin-bottom: 0; font-size: 0.85rem; color: #94a3b8;">
                        Upload CSV in Step 2 or generate in Step 5.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.markdown(
            """
            <div class="glass-card" style="padding: 0.8rem 1rem; margin-bottom: 0;">
                <span class="badge badge-purple">Text Analysis Active</span>
                <p style="margin-top: 0.5rem; margin-bottom: 0; font-size: 0.85rem; color: #cbd5e1;">
                    Enter business objective to evaluate feasibility.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# Main Application Banner
banner_col1, banner_col2 = st.columns([0.08, 0.92])
with banner_col1:
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, width=70)
with banner_col2:
    st.markdown('<div class="brand-title">NovaReality</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-subtitle">The Ultra-Premium AI Feasibility & Model Reality Suite</div>', unsafe_allow_html=True)

# --- PAGE 0: ABOUT / README ---
if page == "0. About / README":
    st.markdown("""
    <div class="glass-card" style="padding: 2rem 2.5rem;">
        <h2 style="margin-top:0; background: linear-gradient(135deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">What is NovaReality?</h2>
        <p style="color:#cbd5e1; font-size:1.05rem; line-height:1.7;">
            NovaReality is an end-to-end <strong style="color:#f8fafc;">AI Feasibility &amp; Readiness Assessment Suite</strong>
            that helps data scientists, ML engineers, and product teams answer the most important question
            before any model build:
        </p>
        <blockquote style="border-left: 3px solid #6366f1; margin: 1.2rem 0; padding: 0.6rem 1.2rem; color: #a5b4fc; font-style: italic; font-size:1.1rem;">
            "Is this ML project actually worth building — and will it succeed?"
        </blockquote>
        <p style="color:#94a3b8;">
            Instead of blindly jumping into model training, NovaReality walks you through a <strong style="color:#f8fafc;">structured 5-step pipeline</strong>
            — from business problem analysis all the way to a downloadable executive PDF report.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Tech Stack
    st.markdown("### 🛠️ Tech Stack")
    tech_cols = st.columns(4)
    tech_items = [
        ("Streamlit 1.61", "Frontend UI", "#FF4B4B"),
        ("FastAPI 0.141", "REST API Backend", "#009688"),
        ("Pandas 3.x + NumPy 2.x", "Data Processing", "#150458"),
        ("scikit-learn 1.9", "Machine Learning", "#F7931E"),
        ("Altair 6.x (Vega-Lite v6)", "Charting", "#4C78A8"),
        ("SHAP 0.52", "Explainability", "#818cf8"),
        ("fpdf2 2.8", "PDF Reports", "#10b981"),
        ("Pydantic v2", "Data Validation", "#e11d48"),
    ]
    for i, (name, role, color) in enumerate(tech_items):
        with tech_cols[i % 4]:
            st.markdown(
                f'<div class="glass-card" style="padding:0.8rem 1rem; margin-bottom:0.6rem; text-align:center;">'
                f'<p style="margin:0; font-weight:700; font-size:0.9rem; color:#f8fafc;">{name}</p>'
                f'<p style="margin:0; font-size:0.75rem; color:#94a3b8;">{role}</p></div>',
                unsafe_allow_html=True
            )

    # 5-Step Pipeline
    st.markdown("---")
    st.markdown("### 🗺️ 5-Step Pipeline")
    steps = [
        ("1", "Business Intelligence", "Paste any business problem in plain English. Get Feasibility Score, Problem Type, Suggested Target & Metric across 9 ML domains.", "#6366f1"),
        ("2", "Data Quality Engine", "Upload CSV/Excel. Automatic health audit: missing values, duplicates, sensitive columns, interactive Altair distribution chart.", "#a855f7"),
        ("3", "Model Reality Check", "Auto-detect target & problem type. Train Baseline, Linear, and Random Forest models. Get Signal Strength verdict.", "#06b6d4"),
        ("4", "Final Report", "3-component weighted Overall NovaReality Index + named action items + downloadable executive PDF report.", "#10b981"),
        ("5", "Dataset Generator", "Generate logically consistent Real Estate (14-col) or Customer Churn (65-col) synthetic datasets.", "#f59e0b"),
    ]
    for num, title, desc, color in steps:
        st.markdown(
            f'<div class="glass-card" style="padding:1rem 1.4rem; margin-bottom:0.8rem; border-left: 3px solid {color};" >'
            f'<div style="display:flex; align-items:center; gap:0.8rem;">'
            f'<span style="background:{color}; color:#fff; font-weight:800; border-radius:50%; width:28px; height:28px; display:flex; align-items:center; justify-content:center; font-size:0.85rem; flex-shrink:0;">{num}</span>'
            f'<div><p style="margin:0; font-weight:700; color:#f8fafc; font-size:1rem;">{title}</p>'
            f'<p style="margin:0; color:#94a3b8; font-size:0.88rem;">{desc}</p></div></div></div>',
            unsafe_allow_html=True
        )

    # Scoring Formula
    st.markdown("---")
    st.markdown("### 📐 Scoring Formula")
    st.markdown("""
    <div class="glass-card" style="padding:1.2rem 1.6rem;">
        <p style="color:#94a3b8; margin-top:0; margin-bottom:0.5rem;">The <strong style="color:#f8fafc;">Overall NovaReality Index</strong> is calculated transparently as:</p>
        <div style="background:rgba(99,102,241,0.1); border:1px solid rgba(99,102,241,0.3); border-radius:12px; padding:1rem 1.4rem; font-family:monospace; font-size:1rem; color:#a5b4fc; margin:0.6rem 0;">
            Index = (Business × 35%) + (Data Quality × 35%) + (Model Signal × 30%)
        </div>
        <p style="color:#64748b; font-size:0.85rem; margin-bottom:0;">Model Signal: Strong = 90 pts &nbsp;|&nbsp; Moderate = 65 pts &nbsp;|&nbsp; Weak = 30 pts. If Step 3 not run: Business × 40% + Data × 60%.</p>
    </div>
    """, unsafe_allow_html=True)

    # Supported Domains
    st.markdown("---")
    st.markdown("### 🌐 Supported Domains")
    domain_data = {
        "Domain": ["🏥 Healthcare & Clinical", "🏭 Manufacturing & Maintenance", "👥 HR & Talent", "🚚 Logistics & Supply Chain", "📦 Retail & Inventory", "🏦 Banking & Credit", "💻 SaaS & Subscriptions", "🏠 Real Estate", "🎓 Education & EdTech"],
        "Example ML Problems": [
            "Readmission risk, LOS prediction, mortality scoring",
            "Equipment failure, predictive maintenance, defect detection",
            "Employee attrition, hiring propensity, performance prediction",
            "Transit duration, on-time delivery, route optimization",
            "Stockout forecasting, reorder qty, demand planning",
            "Loan default, credit risk, fraud detection",
            "Customer churn, MRR expansion, feature adoption",
            "Property price prediction, rental yield estimation",
            "Student dropout, grade prediction, course completion"
        ]
    }
    st.dataframe(domain_data, use_container_width=True, hide_index=True)

    # Installation
    st.markdown("---")
    st.markdown("### ⚙️ Installation & Setup")
    inst_col1, inst_col2 = st.columns(2)
    with inst_col1:
        st.markdown("**Quick Start (Windows)**")
        st.code("# Just double-click start.bat\n# It will auto-install deps & launch the app", language="bash")
    with inst_col2:
        st.markdown("**Manual Setup**")
        st.code("python -m venv venv\nvenv\\Scripts\\activate\npip install -r requirements.txt\nstreamlit run ui/main.py", language="bash")

    # Requirements
    st.markdown("---")
    st.markdown("### 📦 requirements.txt")
    try:
        with open(os.path.join(ROOT_DIR, 'requirements.txt'), 'r', encoding='utf-8') as f:
            req_content = f.read()
        st.code(req_content, language="text")
    except Exception:
        st.info("requirements.txt not found.")

    # Project Structure
    st.markdown("---")
    st.markdown("### 🗂️ Project Structure")
    st.code("""
NovaReality/
├── app/
│   ├── api/
│   │   └── router.py               # FastAPI route definitions
│   ├── core/
│   │   ├── business_intelligence.py # NLP domain analysis engine
│   │   ├── data_risk_engine.py      # Dataset health & bias auditor
│   │   ├── reality_estimator.py     # Baseline vs complex model comparator
│   │   ├── report_generator.py      # PDF executive report builder
│   │   ├── data_generator.py        # Synthetic dataset generator
│   │   ├── auto_ml.py               # AutoML pipeline utilities
│   │   ├── explainer.py             # SHAP-based model explainer
│   │   └── deployment.py            # Deployment readiness checker
│   └── models/
│       └── schemas.py               # Pydantic data models
├── ui/
│   ├── assets/                      # Logo, favicon
│   └── main.py                      # Streamlit frontend (all 6 pages)
├── .streamlit/config.toml           # Theme & toolbar config
├── main.py                          # FastAPI entry point
├── requirements.txt                 # Pinned Python dependencies
├── start.bat                        # One-click Windows launcher
└── README.md
""", language="text")

    st.markdown("""
    <div style="text-align:center; padding: 2rem 0 0.5rem 0; color:#475569; font-size:0.9rem;">
        Built with ❤️ by <strong style="color:#6366f1;">Altaf Khan</strong> &nbsp;|&nbsp;
        <em>NovaReality — AI Decisions before Data Science.</em>
    </div>
    """, unsafe_allow_html=True)

# --- PAGE 1: BUSINESS INTELLIGENCE ---
elif page == "1. Business Intelligence":
    st.subheader("Step 1: Business Problem Feasibility")
    st.caption("Analyze your natural language business objectives to evaluate Machine Learning viability before building.")

    col1, col2 = st.columns([1.6, 1])

    with col1:
        st.markdown("**Try a sample domain problem statement or enter your own:**")
        s1, s2, s3, s4 = st.columns(4)
        
        sample_input = ""
        if s1.button("🏥 Hospital Readmission"):
            sample_input = "Predict 30-day hospital readmission risk based on patient age, diagnosis codes, length of stay, previous admissions, medication count, lab results, and discharge disposition."
        if s2.button("⚙️ Predictive Maintenance"):
            sample_input = "Predict machine equipment failure in the next 7 days based on sensor vibration, temperature, operating hours, and maintenance logs."
        if s3.button("📦 Out-of-Stock Predictor"):
            sample_input = "Predict which warehouse products will be out of stock next week so we can reorder inventory."
        if s4.button("📉 SaaS Customer Churn"):
            sample_input = "Identify high-risk customers likely to cancel their SaaS subscription next month based on usage drops and support tickets."

        problem_text = st.text_area(
            "Describe your business problem:",
            value=sample_input if sample_input else "",
            height=140,
            placeholder="e.g. Predict which warehouse SKUs will run out of stock next week so we can reorder in time..."
        )

        if st.button("Analyze AI Feasibility 🚀"):
            if len(problem_text.strip()) < 10:
                st.error("Please enter a more detailed business problem description.")
            else:
                with st.spinner("Evaluating business logic & ML feasibility..."):
                    time.sleep(0.3)
                    analysis = st.session_state.biz_engine.analyze(problem_text)
                    st.session_state.problem_analysis = analysis
                st.toast("Feasibility analysis completed!", icon="✨")

    with col2:
        if st.session_state.problem_analysis:
            analysis = st.session_state.problem_analysis
            score_pct = int(analysis.ml_suitability_score * 100)
            
            badge_class = "badge-green" if score_pct >= 75 else "badge-orange" if score_pct >= 50 else "badge-red"
            
            st.markdown(
                f"""
                <div class="glass-card">
                    <span class="{badge_class}">Feasibility Score: {score_pct}/100</span>
                    <h3 style="margin-top: 0.8rem; margin-bottom: 0.3rem;">{analysis.problem_type}</h3>
                    <p style="color: #94a3b8; font-size: 0.9rem;">Suggested Target: <strong style="color:#6366f1;">{analysis.target_variable_suggestion}</strong></p>
                    <p style="color: #94a3b8; font-size: 0.9rem;">Primary Metric: <strong>{analysis.main_metric}</strong></p>
                </div>
                """,
                unsafe_allow_html=True
            )
            st.progress(analysis.ml_suitability_score)

    if st.session_state.problem_analysis:
        analysis = st.session_state.problem_analysis
        st.markdown("---")
        
        # Issue #3 Fix: Show detailed score breakdown calculations
        st.markdown("### 📊 Feasibility Score Breakdown")
        if hasattr(analysis, 'score_breakdown') and analysis.score_breakdown:
            b_cols = st.columns(len(analysis.score_breakdown))
            for i, b_item in enumerate(analysis.score_breakdown):
                b_cols[i % len(b_cols)].info(b_item)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("### ❓ Critical Clarifying Questions")
            for q in analysis.clarifying_questions:
                st.markdown(f"- {q}")
        with c2:
            st.markdown("### 🧠 AI Engine Reasoning")
            for r in analysis.reasoning:
                st.markdown(f"- {r}")

# --- PAGE 2: DATA QUALITY ENGINE ---
elif page == "2. Data Quality Engine":
    st.subheader("Step 2: Data Health & Risk Engine")
    st.caption("Scan datasets for health, missing data, duplicate records, and potential bias indicators.")

    uploaded_file = st.file_uploader("Upload CSV or Excel dataset", type=['csv', 'xlsx'])
    
    if uploaded_file:
        try:
            if uploaded_file.name.endswith('.csv'):
                try:
                    df = pd.read_csv(uploaded_file)
                except Exception:
                    df = pd.read_csv(uploaded_file, encoding='latin-1')
            else:
                df = pd.read_excel(uploaded_file)

            st.session_state.data = df
            st.session_state.risk_analysis = None
            st.success(f"Successfully loaded dataset: **{uploaded_file.name}** ({df.shape[0]} rows, {df.shape[1]} columns)")
        except Exception as e:
            st.error(f"Error loading uploaded file: {e}")

    if st.session_state.data is not None:
        df = st.session_state.data
        
        # Issue #11 Fix: Verify duplicate detection logic
        full_dups = df.duplicated().sum()
        total_cells = df.shape[0] * df.shape[1]
        missing_pct = (df.isnull().sum().sum() / total_cells * 100) if total_cells > 0 else 0.0

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Rows", df.shape[0])
        c2.metric("Total Columns", df.shape[1])
        c3.metric("Missing Cells %", f"{missing_pct:.1f}%")
        c4.metric("Exact Duplicate Rows", full_dups)

        if st.button("Run Deep Data Health Audit 🔍"):
            with st.spinner("Analyzing dataset health & bias risk..."):
                risk_res = st.session_state.risk_engine.analyze_dataframe(df)
                st.session_state.risk_analysis = risk_res

        if st.session_state.risk_analysis:
            risk_res = st.session_state.risk_analysis
            score = risk_res['score']
            risk_level = risk_res['risk_level']
            
            badge_class = "badge-green" if score >= 85 else "badge-orange" if score >= 65 else "badge-red"
            
            st.markdown(
                f"""
                <div class="glass-card" style="margin-top: 1rem;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <h3 style="margin:0;">Data Health Score: {score}/100</h3>
                            <p style="margin:0; color: #94a3b8; font-size: 0.9rem;">Evaluated on missingness, size, duplicates, and bias indicators.</p>
                        </div>
                        <span class="{badge_class}">{risk_level} Risk</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Issue #1 Fix: Altair cornerRadiusTopLeft parameter
            num_cols = df.select_dtypes(include=['float64', 'int64']).columns
            if len(num_cols) > 0:
                st.markdown(f"#### Column Distribution: `{num_cols[0]}`")
                chart = alt.Chart(df).mark_bar(
                    cornerRadiusTopLeft=6,
                    cornerRadiusTopRight=6
                ).encode(
                    x=alt.X(num_cols[0], bin=alt.Bin(maxbins=30), title=num_cols[0]),
                    y=alt.Y('count()', title='Record Count'),
                    color=alt.value('#6366f1')
                ).properties(height=260).configure_view(
                    strokeWidth=0
                ).configure_axis(
                    labelColor='#94a3b8',
                    titleColor='#cbd5e1',
                    gridColor='rgba(255,255,255,0.05)'
                )
                st.altair_chart(chart, use_container_width=True)

            st.markdown("#### Dataset Preview & Schema")
            st.dataframe(df.head(10), use_container_width=True)
    else:
        st.info("💡 Upload a CSV above or generate a dataset in **Step 5: Dataset Generator** to perform data quality checks.")

# --- PAGE 3: REALITY ESTIMATOR ---
elif page == "3. Model Reality Check":
    st.subheader("Step 3: Signal-to-Noise Reality Estimator")
    st.caption("Estimate model performance vs simple baselines to predict if Machine Learning will succeed before training.")

    if st.session_state.data is None:
        st.warning("Please upload or generate a dataset first in Step 2 or Step 5.")
    else:
        df = st.session_state.data
        
        # Issue #6 Fix: Filter out ID/primary key columns from default candidate target selection
        candidate_cols = []
        id_like_cols = []
        for col in df.columns:
            is_id_named = col.lower() in ['id', 'customer_id', 'user_id', 'account_id'] or col.lower().endswith('_id')
            is_all_unique = (df[col].nunique() == len(df)) and (len(df) > 10)
            if is_id_named or is_all_unique:
                id_like_cols.append(col)
            else:
                candidate_cols.append(col)
                
        # Put candidate target columns first, ID columns last
        ordered_cols = candidate_cols + id_like_cols if candidate_cols else list(df.columns)
        
        default_target_idx = 0
        default_target = ordered_cols[default_target_idx]
        
        # Issue #6 Fix: Auto-detect Problem Type based on target data type and cardinality
        target_series = df[default_target]
        is_categorical = target_series.dtype == 'object' or target_series.nunique() <= 10
        auto_prob_type_idx = 1 if is_categorical else 0

        c1, c2 = st.columns(2)
        target = c1.selectbox("Select Target Variable (Y)", ordered_cols, index=default_target_idx)
        
        # Re-evaluate auto detection if user picks a different column
        sel_series = df[target]
        sel_is_cat = sel_series.dtype == 'object' or sel_series.nunique() <= 10
        recommended_prob_type_idx = 1 if sel_is_cat else 0
        
        problem_type = c2.selectbox("Problem Type (Auto-Detected)", ["Regression", "Classification"], index=recommended_prob_type_idx)

        if st.button("Estimate Reality 🔮"):
            with st.spinner("Training baseline & comparative model engines..."):
                res = st.session_state.reality_engine.estimate_reality(df, target, problem_type)
                st.session_state.reality_analysis = res

        if st.session_state.reality_analysis:
            res = st.session_state.reality_analysis
            if "error" in res:
                st.error(res['error'])
            else:
                metric_name = res.get('metric', 'Score')
                signal = res.get('signal_strength', 'Moderate')
                
                badge_class = "badge-green" if signal == "Strong" else "badge-orange" if signal == "Moderate" else "badge-red"

                st.markdown(
                    f"""
                    <div class="glass-card">
                        <span class="{badge_class}">Signal Strength: {signal}</span>
                        <h3 style="margin-top: 0.8rem; margin-bottom: 0.4rem;">{res['recommendation']}</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Performance Chart (Issue #1 Fix: cornerRadiusTopLeft)
                val_baseline = res.get('baseline_accuracy', res.get('baseline_mae', 0))
                val_simple = res.get('simple_model_accuracy', res.get('simple_model_mae', 0))
                val_complex = res.get('complex_model_accuracy', res.get('complex_model_mae', 0))

                chart_df = pd.DataFrame({
                    'Model Architecture': ['Baseline (Dummy)', 'Simple Linear', 'Complex (Random Forest)'],
                    'Score': [val_baseline, val_simple, val_complex]
                })

                chart = alt.Chart(chart_df).mark_bar(
                    cornerRadiusTopLeft=8,
                    cornerRadiusTopRight=8
                ).encode(
                    x=alt.X('Model Architecture:N', sort=None, title='Model Type'),
                    y=alt.Y('Score:Q', title=f'Performance Metric ({metric_name})'),
                    color=alt.Color('Model Architecture:N', scale=alt.Scale(range=['#94a3b8', '#818cf8', '#a855f7']), legend=None)
                ).properties(height=320).configure_view(
                    strokeWidth=0
                ).configure_axis(
                    labelColor='#94a3b8',
                    titleColor='#cbd5e1',
                    gridColor='rgba(255,255,255,0.05)'
                )
                st.altair_chart(chart, use_container_width=True)

# --- PAGE 4: FINAL REPORT ---
elif page == "4. Final Report":
    st.subheader("Step 4: NovaReality Executive Readiness Report")
    st.caption("Consolidate business feasibility, data risk, and reality evaluation into an executive verdict.")

    if not st.session_state.problem_analysis or not st.session_state.risk_analysis:
        st.info("💡 Please complete Step 1 (Business Problem) and Step 2 (Data Quality) to unlock the executive report.")
    else:
        biz_score = st.session_state.problem_analysis.ml_suitability_score * 100
        data_score = st.session_state.risk_analysis['score']
        
        # Issue #7 Fix: Transparent 3-Component Formula
        has_reality = st.session_state.reality_analysis and "error" not in st.session_state.reality_analysis
        reality_score = 0.0
        if has_reality:
            sig = st.session_state.reality_analysis.get('signal_strength', 'Moderate')
            reality_score = 90.0 if sig == 'Strong' else 65.0 if sig == 'Moderate' else 30.0
            
            final_score = (biz_score * 0.35) + (data_score * 0.35) + (reality_score * 0.30)
            formula_text = "Weighted Formula: (Business 35%) + (Data Quality 35%) + (Model Reality Signal 30%)"
        else:
            final_score = (biz_score * 0.40) + (data_score * 0.60)
            formula_text = "Weighted Formula: (Business 40%) + (Data Quality 60%) [Step 3 Reality Check Pending]"

        st.markdown(
            f"""
            <div class="glass-card" style="text-align: center; padding: 2rem;">
                <p style="color: #94a3b8; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.3rem;">Overall NovaReality Index</p>
                <h1 style="font-size: 4rem !important; margin: 0; background: linear-gradient(135deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                    {final_score:.1f} / 100
                </h1>
                <p style="color: #818cf8; font-size: 0.85rem; margin-top: 0.3rem;">{formula_text}</p>
                <p style="color: #cbd5e1; margin-top: 0.8rem;">
                    {"🚀 Ready for ML prototyping & production pipeline construction." if final_score >= 75 else "⚠️ Requires data cleaning or business scope refinement before model prototyping."}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("1. Business Feasibility", f"{biz_score:.0f} / 100")
        with col2:
            st.metric("2. Data Health Score", f"{data_score:.0f} / 100")
        with col3:
            if has_reality:
                st.metric("3. Model Signal Score", f"{reality_score:.0f} / 100 ({st.session_state.reality_analysis.get('signal_strength')})")
            else:
                st.metric("3. Model Signal Score", "Not Run Yet")

        # Issue #9 Fix: Specific Actionable Guidance Section
        st.markdown("### 📋 Specific Action Items")
        actions = []
        if biz_score < 60:
            actions.append("Refine business objective statement with explicit action verbs and clear numerical target variable.")
        if st.session_state.risk_analysis:
            dt = st.session_state.risk_analysis['details']
            if dt['rows'] < 500:
                actions.append(f"Collect more data samples (current dataset has only {dt['rows']} rows; 1,000+ recommended).")
            if dt.get('missing_columns_critical'):
                actions.append(f"Clean or impute columns with >30% missing data: `{', '.join(dt['missing_columns_critical'])}`.")
            if dt.get('duplicates_count', 0) > 0:
                actions.append(f"Deduplicate dataset prior to training: {dt['duplicates_count']} duplicate records detected.")
            if dt.get('sensitive_columns_detected'):
                actions.append(f"Audit sensitive bias columns for potential algorithmic bias: `{', '.join(dt['sensitive_columns_detected'])}`.")
        if has_reality:
            res = st.session_state.reality_analysis
            if res.get('signal_strength') == 'Weak':
                actions.append("Feature engineering required: Complex model shows no signal improvement over baseline.")
            if res.get('overfitting_risk', 0) > 0.15:
                actions.append(f"Address high overfitting risk ({res.get('overfitting_risk')*100:.1f}%): Use regularization or collect more rows.")

        if not actions:
            actions.append("All checks passed cleanly! Proceed directly to model prototyping & feature pipeline construction.")

        for act in actions:
            st.warning(f"👉 {act}")

        st.markdown("---")

        if st.button("Generate & Download Executive PDF Report 📄"):
            with st.spinner("Exporting NovaReality PDF Assessment..."):
                pdf_bytes = st.session_state.report_gen.generate_report(
                    st.session_state.problem_analysis,
                    st.session_state.risk_analysis,
                    st.session_state.reality_analysis
                )
            st.download_button(
                label="📥 Download NovaReality_Report.pdf",
                data=pdf_bytes,
                file_name="NovaReality_Report.pdf",
                mime="application/pdf"
            )

# --- PAGE 5: DATASET GENERATOR ---
elif page == "5. Dataset Generator":
    st.subheader("Step 5: Synthetic Production Dataset Generator")
    st.caption("Generate realistic synthetic datasets for real estate pricing and customer churn analysis.")

    type_choice = st.selectbox("Select Generator Engine", [
        "Real Estate Pricing (Regression)",
        "Customer Churn Simulation (Classification)"
    ])

    n_samples = st.slider("Select Sample Count", min_value=100, max_value=5000, value=1000, step=100)

    if st.button("Generate Synthetic Dataset ⚡"):
        with st.spinner("Generating synthetic data engine..."):
            if "Real Estate" in type_choice:
                df_gen = st.session_state.data_gen.generate_real_estate(n_samples)
                fname = "novareality_real_estate.csv"
            else:
                df_gen = st.session_state.data_gen.generate_customer_churn(n_samples)
                fname = "novareality_customer_churn.csv"

            st.session_state.data = df_gen
            st.session_state.risk_analysis = None
            st.session_state.reality_analysis = None
            st.toast("Dataset generated and loaded into active NovaReality session!", icon="✨")

        st.success(f"Generated **{len(df_gen)}** rows of synthetic data!")
        # Issue #10 Fix: Full width container for preview table
        st.dataframe(df_gen.head(10), use_container_width=True)

        csv_data = df_gen.to_csv(index=False).encode('utf-8')
        st.download_button(
            label=f"📥 Download {fname}",
            data=csv_data,
            file_name=fname,
            mime="text/csv"
        )
