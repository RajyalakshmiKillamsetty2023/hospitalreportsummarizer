import html
import os
import re
import uuid
import streamlit as st

st.set_page_config(
    page_title="MedAI — Report Intelligence",
    page_icon="⚕",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"], .main {
    background: #F4F6F9 !important;
    color: #1A1D23 !important;
    font-family: 'Inter', system-ui, sans-serif !important;
}

#MainMenu, footer, header,
.stDeployButton, [data-testid="stToolbar"],
[data-testid="stDecoration"] { visibility: hidden !important; display: none !important; }

.block-container {
    padding: 2.5rem 3rem 4rem !important;
    max-width: 1200px !important;
    margin: 0 auto;
}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: #111827 !important;
    border-right: 1px solid #1F2937 !important;
    min-width: 240px !important;
    max-width: 240px !important;
}
[data-testid="stSidebar"] > div:first-child { padding: 0 !important; }
[data-testid="stSidebar"] * { font-family: 'Inter', sans-serif !important; }

.sb-logo {
    display: flex; align-items: center; gap: 12px;
    padding: 24px 20px 20px;
    border-bottom: 1px solid #1F2937;
    margin-bottom: 8px;
}
.sb-logo-icon {
    width: 38px; height: 38px;
    background: linear-gradient(135deg, #10B981, #059669);
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px; flex-shrink: 0;
    box-shadow: 0 2px 8px rgba(16,185,129,0.3);
}
.sb-logo-name { font-size: 17px; font-weight: 800; color: #F9FAFB !important; letter-spacing: -0.3px; }
.sb-logo-tag  { font-size: 9px; font-weight: 600; color: #6B7280 !important; letter-spacing: 1.2px; text-transform: uppercase; margin-top: 1px; }
.sb-nav-label { font-size: 9.5px; font-weight: 700; letter-spacing: 1.4px; text-transform: uppercase; color: #4B5563 !important; padding: 16px 20px 6px; display: block; }

/* Nav buttons */
[data-testid="stSidebar"] .stButton { margin: 0 !important; padding: 0 !important; }
[data-testid="stSidebar"] .stButton > button {
    width: 100% !important;
    background: transparent !important;
    border: none !important;
    border-left: 3px solid transparent !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    color: #9CA3AF !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 11px 20px !important;
    transition: all 0.15s ease !important;
    cursor: pointer !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #1F2937 !important;
    color: #E5E7EB !important;
    border-left-color: #374151 !important;
    box-shadow: none !important;
    transform: none !important;
}
[data-testid="stSidebar"] .stButton > button:focus { box-shadow: none !important; outline: none !important; }
.nav-active [data-testid="stSidebar"] .stButton > button,
[data-testid="stSidebar"] .nav-active .stButton > button {
    background: #064E3B !important;
    color: #10B981 !important;
    border-left-color: #10B981 !important;
    font-weight: 700 !important;
}

.sb-report-card { margin: 16px 12px 0; background: #1F2937; border: 1px solid #374151; border-radius: 10px; padding: 14px; }
.sb-report-name { font-size: 11.5px; font-weight: 600; color: #E5E7EB !important; word-break: break-all; margin-bottom: 12px; line-height: 1.4; }
.sb-stats { display: flex; gap: 6px; }
.sb-stat { flex: 1; text-align: center; background: #111827; border-radius: 7px; padding: 8px 4px; }
.sb-stat-n   { font-family: 'JetBrains Mono', monospace; font-size: 20px; font-weight: 700; line-height: 1; }
.sb-stat-lbl { font-size: 8.5px; font-weight: 600; letter-spacing: 0.8px; text-transform: uppercase; color: #6B7280 !important; margin-top: 4px; }

/* ── MAIN BUTTONS ── */
.main .stButton > button, .block-container .stButton > button {
    font-family: 'Inter', sans-serif !important; font-weight: 600 !important; font-size: 13px !important;
    border-radius: 8px !important; border: 1px solid #D1D5DB !important;
    background: #FFFFFF !important; color: #111827 !important;
    padding: 9px 18px !important; transition: all 0.15s ease !important;
    box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important; cursor: pointer !important;
}
.main .stButton > button:hover, .block-container .stButton > button:hover {
    border-color: #10B981 !important; color: #059669 !important;
    box-shadow: 0 2px 8px rgba(16,185,129,0.15) !important; transform: none !important;
}
.main .stButton > button[kind="primary"], .block-container .stButton > button[kind="primary"] {
    background: #10B981 !important; color: #FFFFFF !important;
    border-color: #10B981 !important; box-shadow: 0 2px 8px rgba(16,185,129,0.25) !important;
}
.main .stButton > button[kind="primary"]:hover, .block-container .stButton > button[kind="primary"]:hover {
    background: #059669 !important; border-color: #059669 !important; color: #FFFFFF !important;
}

/* ── PAGE HEADINGS ── */
.eyebrow { font-size: 11px; font-weight: 700; letter-spacing: 1.6px; text-transform: uppercase; color: #10B981; margin-bottom: 6px; }
.page-title { font-size: 28px; font-weight: 800; color: #111827; letter-spacing: -0.6px; margin-bottom: 6px; line-height: 1.2; }
.page-sub   { font-size: 14px; color: #6B7280; margin-bottom: 32px; line-height: 1.6; }
.divider    { border: none; border-top: 1px solid #E5E7EB; margin: 28px 0; }

/* ── UPLOAD ── */
.upload-zone {
    border: 2px dashed #D1D5DB; border-radius: 14px; padding: 60px 40px;
    text-align: center; background: #FFFFFF; margin-bottom: 8px;
    transition: border-color 0.2s, background 0.2s;
    position: relative; overflow: hidden;
}
.upload-zone:hover { border-color: #10B981; background: #F0FDF9; }
.upload-zone::after {
    content: ''; position: absolute; top: 0; left: -100%; right: 0; height: 2px;
    background: linear-gradient(90deg, transparent, #10B981, transparent);
    animation: shimmer 2.5s ease-in-out infinite;
}
@keyframes shimmer { 0%{left:-100%} 100%{left:200%} }
.upload-icon { font-size: 48px; margin-bottom: 14px; display: block; }
.upload-h    { font-size: 18px; font-weight: 700; color: #111827; margin-bottom: 6px; }
.upload-p    { font-size: 13px; color: #9CA3AF; line-height: 1.5; }
[data-testid="stFileUploader"] > div:first-child { display: none !important; }
[data-testid="stFileUploader"] section { border: none !important; padding: 0 !important; background: none !important; }

/* ── STAT CARDS ── */
.stat-row { display: grid; grid-template-columns: repeat(4,1fr); gap: 14px; margin-bottom: 28px; }
.stat-card { background: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 12px; padding: 20px 22px; box-shadow: 0 1px 4px rgba(0,0,0,0.04); display: flex; flex-direction: column; gap: 8px; }
.stat-label { font-size: 11px; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase; color: #9CA3AF; }
.stat-value { font-family: 'JetBrains Mono', monospace; font-size: 36px; font-weight: 700; line-height: 1; color: #111827; }
.stat-card.s-critical { border-left: 4px solid #EF4444; }
.stat-card.s-critical .stat-value { color: #DC2626; }
.stat-card.s-warn { border-left: 4px solid #F59E0B; }
.stat-card.s-warn .stat-value { color: #D97706; }
.stat-card.s-good { border-left: 4px solid #10B981; }
.stat-card.s-good .stat-value { color: #059669; }

/* ── ALERTS ── */
.alert { border-radius: 12px; padding: 20px 24px; margin-bottom: 24px; border: 1px solid; font-size: 13.5px; line-height: 1.7; }
.alert-red   { background: #FEF2F2; border-color: #FECACA; border-left: 4px solid #DC2626; }
.alert-green { background: #F0FDF4; border-color: #BBF7D0; border-left: 4px solid #16A34A; }
.alert-title { font-size: 10.5px; font-weight: 800; letter-spacing: 1.2px; text-transform: uppercase; margin-bottom: 12px; }
.alert-red   .alert-title { color: #DC2626; }
.alert-green .alert-title { color: #16A34A; }
.finding-item { margin-bottom: 14px; padding-bottom: 14px; border-bottom: 1px solid rgba(220,38,38,0.12); }
.finding-item:last-child { margin-bottom:0; padding-bottom:0; border-bottom:none; }
.finding-name { font-weight: 700; color: #991B1B; margin-bottom: 3px; font-size: 14px; }
.finding-desc { font-size: 13px; color: #450A0A; line-height: 1.65; }

/* ── CHIPS ── */
.chip-row { display:flex; flex-wrap:wrap; gap:8px; margin-bottom:6px; }
.chip { display:inline-flex; align-items:center; padding:5px 13px; border-radius:20px; font-size:12.5px; font-weight:600; border:1px solid; }
.chip-d { border-color:#FECACA; color:#DC2626; background:#FEF2F2; }
.chip-m { border-color:#DDD6FE; color:#7C3AED; background:#F5F3FF; }
.chip-s { border-color:#FDE68A; color:#92400E; background:#FFFBEB; }
.section-label { font-size:10.5px; font-weight:700; letter-spacing:1px; text-transform:uppercase; color:#9CA3AF; margin-bottom:8px; }

/* ── LAB TABLE ── */
.lab-wrap { background:#FFFFFF; border:1px solid #E5E7EB; border-radius:12px; overflow:hidden; box-shadow:0 1px 4px rgba(0,0,0,0.04); }
.lab-head { display:grid; grid-template-columns:2.5fr 1.5fr 1.5fr 1fr; padding:13px 22px; background:#F9FAFB; border-bottom:1px solid #E5E7EB; font-size:10.5px; font-weight:700; letter-spacing:0.8px; text-transform:uppercase; color:#9CA3AF; }
.lab-row  { display:grid; grid-template-columns:2.5fr 1.5fr 1.5fr 1fr; padding:15px 22px; border-bottom:1px solid #F3F4F6; align-items:center; transition:background 0.1s; }
.lab-row:last-child { border-bottom:none; }
.lab-row:hover { background:#F9FAFB; }
.lab-name { font-size:13.5px; font-weight:600; color:#111827; }
.lab-val  { font-family:'JetBrains Mono',monospace; font-size:14px; font-weight:700; }
.lab-unit { font-size:11px; color:#9CA3AF; margin-left:4px; font-weight:400; }
.lab-ref  { font-family:'JetBrains Mono',monospace; font-size:12px; color:#9CA3AF; }
.lab-dev  { font-size:11px; color:#9CA3AF; margin-top:2px; }
.badge { display:inline-block; padding:3px 10px; border-radius:5px; font-size:10.5px; font-weight:700; letter-spacing:0.3px; text-transform:uppercase; font-family:'JetBrains Mono',monospace; }
.badge-critical { background:#FEF2F2; color:#DC2626; border:1px solid #FECACA; }
.badge-high     { background:#FFFBEB; color:#D97706; border:1px solid #FDE68A; }
.badge-low      { background:#FFFBEB; color:#D97706; border:1px solid #FDE68A; }
.badge-normal   { background:#F0FDF4; color:#16A34A; border:1px solid #BBF7D0; }
.badge-unknown  { background:#F9FAFB; color:#9CA3AF; border:1px solid #E5E7EB; }

/* ── CHAT ── */
.chat-outer {
    background: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 14px;
    overflow: hidden; box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    display: flex; flex-direction: column;
}
.chat-header {
    padding: 16px 22px; border-bottom: 1px solid #F3F4F6; background: #F9FAFB;
    display: flex; align-items: center; gap: 10px; flex-shrink: 0;
}
.chat-header-dot {
    width: 10px; height: 10px; border-radius: 50%; background: #10B981;
    box-shadow: 0 0 0 3px rgba(16,185,129,0.2); animation: pulse 2s infinite;
}
@keyframes pulse { 0%,100%{box-shadow:0 0 0 3px rgba(16,185,129,0.2)} 50%{box-shadow:0 0 0 5px rgba(16,185,129,0.1)} }
.chat-header-name { font-size: 14px; font-weight: 700; color: #111827; }
.chat-header-sub  { font-size: 11.5px; color: #9CA3AF; }

.chat-messages {
    min-height: 380px; max-height: 500px;
    overflow-y: auto; padding: 24px 22px;
    display: flex; flex-direction: column; gap: 16px; scroll-behavior: smooth;
}
.chat-messages::-webkit-scrollbar { width: 4px; }
.chat-messages::-webkit-scrollbar-thumb { background: #E5E7EB; border-radius: 4px; }

.msg-user { display:flex; justify-content:flex-end; }
.bubble-user {
    background: #10B981; color: #FFFFFF;
    padding: 12px 16px; border-radius: 18px 18px 4px 18px;
    max-width: 68%; font-size: 13.5px; line-height: 1.65; word-break: break-word;
    box-shadow: 0 2px 8px rgba(16,185,129,0.25);
}
.msg-bot { display:flex; justify-content:flex-start; align-items:flex-end; gap:8px; }
.bot-avatar {
    width: 32px; height: 32px; border-radius: 50%;
    background: linear-gradient(135deg,#10B981,#059669);
    display: flex; align-items:center; justify-content:center;
    font-size: 14px; flex-shrink: 0; box-shadow: 0 2px 6px rgba(16,185,129,0.25);
}
.bubble-bot {
    background: #F3F4F6; color: #111827;
    padding: 12px 16px; border-radius: 18px 18px 18px 4px;
    max-width: 68%; font-size: 13.5px; line-height: 1.65; word-break: break-word;
    border: 1px solid #E5E7EB;
}
.chat-welcome { text-align:center; padding:40px 20px; color:#9CA3AF; }
.chat-welcome-icon { font-size:48px; margin-bottom:12px; display:block; }
.chat-welcome-h    { font-size:16px; font-weight:700; color:#374151; margin-bottom:6px; }
.chat-welcome-p    { font-size:13px; line-height:1.6; }

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] { background:#F9FAFB !important; border-radius:10px 10px 0 0 !important; border:1px solid #E5E7EB !important; border-bottom:none !important; gap:0 !important; padding:0 !important; }
.stTabs [data-baseweb="tab"] { font-family:'Inter',sans-serif !important; font-size:13px !important; font-weight:600 !important; color:#6B7280 !important; padding:12px 24px !important; border-radius:0 !important; }
.stTabs [aria-selected="true"] { color:#10B981 !important; border-bottom:2px solid #10B981 !important; background:#FFFFFF !important; }
.stTabs [data-baseweb="tab-panel"] { background:#FFFFFF; border:1px solid #E5E7EB; border-top:none; border-radius:0 0 10px 10px; padding:24px !important; }

/* ── MISC ── */
.stProgress > div > div > div { background:#10B981 !important; }
.stTextInput input { font-family:'Inter',sans-serif !important; font-size:13.5px !important; border-radius:9px !important; border:1.5px solid #E5E7EB !important; background:#FFFFFF !important; color:#111827 !important; padding:11px 14px !important; }
.stTextInput input:focus { border-color:#10B981 !important; box-shadow:0 0 0 3px rgba(16,185,129,0.12) !important; outline:none !important; }
.stTextInput input::placeholder { color:#D1D5DB !important; }
.stMarkdown h2,.stMarkdown h3 { color:#111827 !important; font-weight:700 !important; letter-spacing:-0.3px; }
.stMarkdown p,.stMarkdown li  { color:#374151 !important; font-size:14px !important; line-height:1.75 !important; }

/* About */
.about-card { background:#FFFFFF; border:1px solid #E5E7EB; border-radius:12px; padding:24px 28px; margin-bottom:16px; box-shadow:0 1px 4px rgba(0,0,0,0.04); }
.about-card h4 { font-size:12px; font-weight:800; letter-spacing:1px; text-transform:uppercase; color:#9CA3AF; margin-bottom:16px; }
.tech-row { display:flex; justify-content:space-between; align-items:center; padding:10px 0; border-bottom:1px solid #F3F4F6; font-size:13.5px; }
.tech-row:last-child { border-bottom:none; }
.tech-lbl { color:#6B7280; font-weight:500; }
.tech-val { color:#111827; font-weight:600; font-family:'JetBrains Mono',monospace; font-size:12px; }
.disclaimer { background:#FFFBEB; border:1px solid #FDE68A; border-left:4px solid #F59E0B; border-radius:10px; padding:14px 18px; font-size:13px; color:#78350F; line-height:1.6; }
.warn-box { background:#FFFBEB; border:1px solid #FDE68A; border-radius:10px; padding:16px 20px; font-size:13.5px; color:#92400E; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def load_pipeline():
    from modules.pdf_extractor     import PDFExtractor
    from modules.text_preprocessor import TextPreprocessor
    from modules.medical_extractor import MedicalExtractor
    from modules.critical_detector import CriticalDetector
    from modules.summarizer        import Summarizer
    from modules.chatbot           import Chatbot
    return PDFExtractor, TextPreprocessor, MedicalExtractor, CriticalDetector, Summarizer, Chatbot


for k, v in {
    "page": "upload", "processed": False, "filename": None,
    "extracted": None, "findings": None, "summary": None,
    "critical_note": None, "chat_history": [],
    "chat_context": "", "vector_store_dir": None,
    "_pending_q": "",
}.items():
    if k not in st.session_state:
        st.session_state[k] = v


def cnt(status):
    return sum(1 for v in (st.session_state.findings or {}).values() if v["status"] == status)

def badge_html(status):
    return f'<span class="badge badge-{status.lower()}">{status}</span>'

def chip_html(text, kind):
    return f'<span class="chip chip-{kind}">{html.escape(str(text))}</span>'

def strip_headings(text):
    return re.sub(r'^\s*#{1,6}\s*', '', text, flags=re.MULTILINE)

def clean_md(text):
    return re.sub(r'^\s*#{1,6}\s*', '', text, flags=re.MULTILINE).strip()


# ── SIDEBAR ──
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
        <div class="sb-logo-icon">⚕</div>
        <div>
            <div class="sb-logo-name">MedAI</div>
            <div class="sb-logo-tag">Report Intelligence</div>
        </div>
    </div>
    <span class="sb-nav-label">Navigation</span>
    """, unsafe_allow_html=True)

    nav_items = [
        ("upload",  "📄", "Upload"),
        ("summary", "📋", "Summary"),
        ("lab",     "🔬", "Lab Results"),
        ("chat",    "💬", "Ask MedAI"),
        ("about",   "ℹ️",  "About"),
    ]
    for key, icon, label in nav_items:
        is_active = st.session_state.page == key
        if is_active:
            st.markdown('<div class="nav-active">', unsafe_allow_html=True)
        if st.button(f"{icon}  {label}", key=f"nav_{key}", use_container_width=True):
            st.session_state.page = key
            st.rerun()
        if is_active:
            st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.processed:
        crit_col = "#EF4444" if cnt("CRITICAL") > 0 else "#6B7280"
        abn_col  = "#F59E0B" if (cnt("HIGH") + cnt("LOW")) > 0 else "#6B7280"
        st.markdown(f"""
        <div class="sb-report-card">
            <div class="sb-report-name">📄 {html.escape(st.session_state.filename or "")}</div>
            <div class="sb-stats">
                <div class="sb-stat">
                    <div class="sb-stat-n" style="color:{crit_col}">{cnt("CRITICAL")}</div>
                    <div class="sb-stat-lbl">Critical</div>
                </div>
                <div class="sb-stat">
                    <div class="sb-stat-n" style="color:{abn_col}">{cnt("HIGH")+cnt("LOW")}</div>
                    <div class="sb-stat-lbl">Abnormal</div>
                </div>
                <div class="sb-stat">
                    <div class="sb-stat-n" style="color:#10B981">{cnt("NORMAL")}</div>
                    <div class="sb-stat-lbl">Normal</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("＋  New Report", use_container_width=True, key="new_report_btn"):
            for k in ["processed","filename","extracted","findings","summary",
                      "critical_note","chat_history","chat_context","vector_store_dir"]:
                st.session_state[k] = [] if k == "chat_history" else (False if k == "processed" else None)
            st.session_state._pending_q = ""
            st.session_state.page = "upload"
            st.rerun()


# ══ UPLOAD ══
if st.session_state.page == "upload":

    if st.session_state.processed:
        st.markdown('<div class="eyebrow">Status</div>', unsafe_allow_html=True)
        st.markdown('<div class="page-title">Report ready ✓</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="page-sub">{html.escape(st.session_state.filename or "")} is loaded. Navigate using the sidebar.</div>', unsafe_allow_html=True)
        st.stop()

    st.markdown('<div class="eyebrow">Step 1 of 1</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Upload a medical report</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Upload any medical PDF — blood work, radiology, discharge summaries, lab panels.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="upload-zone">
        <span class="upload-icon">📋</span>
        <div class="upload-h">Drop your PDF here or click Browse below</div>
        <div class="upload-p">Supports text-based and scanned PDFs · Max 200 MB</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("Choose a PDF file", type=["pdf"], label_visibility="collapsed")

    if uploaded:
        st.markdown(f"""
        <div style="background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;
                    padding:12px 16px;font-size:13.5px;color:#166534;margin-bottom:12px;font-weight:500;">
            ✓ &nbsp; <strong>{html.escape(uploaded.name)}</strong> ready to analyse
        </div>""", unsafe_allow_html=True)

        col_l, col_btn, col_r = st.columns([2, 2, 2])
        with col_btn:
            analyse = st.button("Analyse report →", type="primary", use_container_width=True)

        if analyse:
            PDFExtractor, TextPreprocessor, MedicalExtractor, CriticalDetector, Summarizer, Chatbot = load_pipeline()
            os.makedirs("data/uploads", exist_ok=True)
            path = f"data/uploads/{uploaded.name}"
            with open(path, "wb") as f:
                f.write(uploaded.read())

            prog = st.progress(0)
            stat = st.empty()

            def step(msg, pct):
                stat.markdown(f'<div style="font-size:13px;color:#6B7280;padding:8px 0">⏳ &nbsp;{msg}</div>', unsafe_allow_html=True)
                prog.progress(pct)

            step("Extracting text from PDF…", 10)
            text    = PDFExtractor.extract_text(path)
            cleaned = TextPreprocessor.clean_text(text)
            if len(cleaned.strip()) < 50:
                st.error("Could not extract enough text. Try a clearer or text-based PDF.")
                st.stop()

            step("Reading medical information…", 30)
            extractor = MedicalExtractor()
            extracted = extractor.extract_information(cleaned)

            step("Checking lab values against reference ranges…", 55)
            detector = CriticalDetector()
            lab_vals = extracted.get("lab_values", {}) if isinstance(extracted, dict) else {}
            findings = detector.evaluate(lab_vals)

            step("Writing clinical summary…", 72)
            summarizer    = Summarizer()
            abnormal      = detector.get_critical_summary(findings)
            critical_note = summarizer.generate_critical_note(abnormal)
            summary       = summarizer.generate_summary(extracted, findings)

            step("Preparing chat assistant…", 85)
            fallback_ctx = "\n\n".join([s for s in [summary, critical_note] if s])
            report_id    = uuid.uuid4().hex
            vector_store_dir = os.path.join("data", "vector_store", report_id)
            chatbot = Chatbot(initial_context=fallback_ctx, store_dir=vector_store_dir)

            step("Indexing report for Q&A…", 95)
            chatbot.rag.index_document(cleaned)

            prog.progress(100)
            stat.empty()

            st.session_state.update({
                "processed": True, "filename": uploaded.name,
                "extracted": extracted, "findings": findings,
                "summary": summary, "critical_note": critical_note,
                "chat_history": [], "chat_context": fallback_ctx,
                "vector_store_dir": vector_store_dir,
            })
            st.session_state.page = "summary"
            st.rerun()


# ══ SUMMARY ══
elif st.session_state.page == "summary":

    if not st.session_state.processed:
        st.markdown('<div class="warn-box">⚠️ No report loaded — upload a PDF first.</div>', unsafe_allow_html=True)
        st.stop()

    extracted = st.session_state.extracted or {}
    pi = extracted.get("patient_info", {}) if isinstance(extracted, dict) else {}
    patient_name = pi.get("name") or "Patient"
    patient_age  = pi.get("age")  or "—"
    patient_sex  = pi.get("gender") or "—"

    st.markdown('<div class="eyebrow">Overview</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-title">{html.escape(str(patient_name))}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-sub">Age {patient_age} &nbsp;·&nbsp; {patient_sex} &nbsp;·&nbsp; {html.escape(st.session_state.filename or "")}</div>', unsafe_allow_html=True)

    n_crit = cnt("CRITICAL"); n_abn = cnt("HIGH") + cnt("LOW")
    n_norm = cnt("NORMAL");   n_tot = n_crit + n_abn + n_norm

    st.markdown(f"""
    <div class="stat-row">
        <div class="stat-card">
            <div class="stat-label">Tests reviewed</div>
            <div class="stat-value" style="color:#111827">{n_tot}</div>
        </div>
        <div class="stat-card s-critical">
            <div class="stat-label">🔴 Critical</div>
            <div class="stat-value">{n_crit}</div>
        </div>
        <div class="stat-card s-warn">
            <div class="stat-label">⚠️ Abnormal</div>
            <div class="stat-value">{n_abn}</div>
        </div>
        <div class="stat-card s-good">
            <div class="stat-label">✓ Normal</div>
            <div class="stat-value">{n_norm}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.critical_note:
        abnormal_vals = {k: v for k, v in (st.session_state.findings or {}).items()
                         if v["status"] in ("CRITICAL","HIGH","LOW")}
        if abnormal_vals:
            cleaned = strip_headings(st.session_state.critical_note)
            lines   = [l.strip() for l in cleaned.split("\n") if l.strip()]
            items_html = ""
            i = 0
            while i < len(lines):
                line = lines[i]
                if ":" in line and i + 1 < len(lines):
                    desc = lines[i+1]
                    items_html += f'<div class="finding-item"><div class="finding-name">{html.escape(line)}</div><div class="finding-desc">{html.escape(desc)}</div></div>'
                    i += 2
                else:
                    items_html += f'<div style="margin-bottom:6px">{html.escape(line)}</div>'
                    i += 1
            st.markdown(f'<div class="alert alert-red"><div class="alert-title">⚠ Abnormal findings — consult your doctor</div>{items_html}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="alert alert-green"><div class="alert-title">✓ All values within normal range</div>No critical or abnormal lab values detected.</div>', unsafe_allow_html=True)

    if isinstance(extracted, dict):
        dx   = list(dict.fromkeys(extracted.get("diagnoses", []) + extracted.get("diseases", [])))
        meds = extracted.get("medications", [])
        syms = extracted.get("symptoms", [])
        if dx or meds or syms:
            st.markdown('<hr class="divider">', unsafe_allow_html=True)
        if dx:
            st.markdown('<div class="section-label">Diagnoses & Diseases</div>', unsafe_allow_html=True)
            st.markdown('<div class="chip-row">' + "".join(chip_html(t,"d") for t in dx) + '</div>', unsafe_allow_html=True)
        if meds:
            st.markdown('<div class="section-label" style="margin-top:14px">Medications</div>', unsafe_allow_html=True)
            st.markdown('<div class="chip-row">' + "".join(chip_html(m,"m") for m in meds) + '</div>', unsafe_allow_html=True)
        if syms:
            st.markdown('<div class="section-label" style="margin-top:14px">Symptoms</div>', unsafe_allow_html=True)
            st.markdown('<div class="chip-row">' + "".join(chip_html(s,"s") for s in syms) + '</div>', unsafe_allow_html=True)

    if st.session_state.summary:
        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.markdown('<div class="section-label" style="margin-bottom:16px">AI-generated summary</div>', unsafe_allow_html=True)
        text = st.session_state.summary
        if "## PATIENT SUMMARY" in text and "## DOCTOR SUMMARY" in text:
            parts  = text.split("## DOCTOR SUMMARY")
            p_part = clean_md(parts[0].replace("## PATIENT SUMMARY",""))
            d_part = clean_md(parts[1])
        else:
            p_part = d_part = clean_md(text)
        tab_pat, tab_doc = st.tabs(["👤  For the patient", "🩺  For the doctor"])
        with tab_pat:
            st.markdown(p_part)
        with tab_doc:
            st.markdown(d_part)


# ══ LAB RESULTS ══
elif st.session_state.page == "lab":

    if not st.session_state.processed:
        st.markdown('<div class="warn-box">⚠️ No report loaded — upload a PDF first.</div>', unsafe_allow_html=True)
        st.stop()

    findings = st.session_state.findings or {}
    if not findings:
        st.markdown('<div class="warn-box">ℹ️ No lab values detected in this report.</div>', unsafe_allow_html=True)
        st.stop()

    st.markdown('<div class="eyebrow">Results</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Lab Findings</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">All extracted values compared against standard clinical reference ranges.</div>', unsafe_allow_html=True)

    n_crit = cnt("CRITICAL"); n_high = cnt("HIGH")
    n_low  = cnt("LOW");      n_norm = cnt("NORMAL")
    st.markdown(f"""
    <div class="stat-row">
        <div class="stat-card s-critical"><div class="stat-label">🔴 Critical</div><div class="stat-value">{n_crit}</div></div>
        <div class="stat-card s-warn"><div class="stat-label">↑ High</div><div class="stat-value">{n_high}</div></div>
        <div class="stat-card s-warn"><div class="stat-label">↓ Low</div><div class="stat-value">{n_low}</div></div>
        <div class="stat-card s-good"><div class="stat-label">✓ Normal</div><div class="stat-value">{n_norm}</div></div>
    </div>
    """, unsafe_allow_html=True)

    col_l, col_r = st.columns([3,1])
    with col_r:
        filt = st.selectbox("Filter", ["All results","Critical only","Abnormal only","Normal only"], label_visibility="collapsed")

    display = findings
    if filt == "Critical only":   display = {k:v for k,v in findings.items() if v["status"]=="CRITICAL"}
    elif filt == "Abnormal only": display = {k:v for k,v in findings.items() if v["status"] in ("CRITICAL","HIGH","LOW")}
    elif filt == "Normal only":   display = {k:v for k,v in findings.items() if v["status"]=="NORMAL"}

    if not display:
        st.markdown('<div class="warn-box">ℹ️ No values match this filter.</div>', unsafe_allow_html=True)
        st.stop()

    VAL_COLOR = {"CRITICAL":"#DC2626","HIGH":"#D97706","LOW":"#D97706","NORMAL":"#16A34A","UNKNOWN":"#9CA3AF"}
    rows_html = ""
    for test, info in display.items():
        status  = info["status"]
        val     = info["value"]
        unit    = info.get("unit","")
        rng     = info.get("range")
        dev     = info.get("deviation","")
        color   = VAL_COLOR.get(status,"#111827")
        rng_str = f"{rng['low']}–{rng['high']}" if rng else "—"
        dev_h   = f'<div class="lab-dev">{html.escape(str(dev))}</div>' if dev else ""
        rows_html += f"""
        <div class="lab-row">
            <div class="lab-name">{html.escape(str(test))}</div>
            <div><span class="lab-val" style="color:{color}">{html.escape(str(val))}</span><span class="lab-unit">{html.escape(str(unit))}</span>{dev_h}</div>
            <div class="lab-ref">{html.escape(rng_str)} <span style="font-size:10px;color:#9CA3AF">{html.escape(str(unit))}</span></div>
            <div>{badge_html(status)}</div>
        </div>"""

    st.markdown(f'<div class="lab-wrap"><div class="lab-head"><div>Test</div><div>Value</div><div>Reference range</div><div>Status</div></div>{rows_html}</div>', unsafe_allow_html=True)


# ══ CHAT ══
elif st.session_state.page == "chat":

    if not st.session_state.processed:
        st.markdown('<div class="warn-box">⚠️ No report loaded — upload a PDF first.</div>', unsafe_allow_html=True)
        st.stop()

    from modules.chatbot import Chatbot
    chatbot = Chatbot(initial_context=st.session_state.chat_context or "", store_dir=st.session_state.vector_store_dir)
    chatbot.load_history(st.session_state.chat_history)

    st.markdown('<div class="eyebrow">Q&A</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Ask MedAI</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Ask anything about your report — or any general medical question.</div>', unsafe_allow_html=True)

    # Quick chips
    quick = [
        "What are the critical findings?",
        "Explain my hemoglobin level",
        "How can I improve my hemoglobin?",
        "What medications were found?",
        "What follow-up tests do I need?",
        "Should I be worried?",
    ]
    q_cols = st.columns(3)
    selected_chip = None
    for i, q in enumerate(quick):
        if q_cols[i % 3].button(q, key=f"qchip_{i}"):
            selected_chip = q

    st.markdown("<div style='margin-bottom:12px'></div>", unsafe_allow_html=True)

    # Chat window
    history_pairs = chatbot.get_history_pairs()
    if not history_pairs:
        chat_body = """
        <div class="chat-welcome">
            <span class="chat-welcome-icon">💬</span>
            <div class="chat-welcome-h">Hi! I'm MedAI</div>
            <div class="chat-welcome-p">Ask me anything about your report,<br>lab values, medications, or general medical questions.</div>
        </div>"""
    else:
        chat_body = ""
        for user_q, bot_a in history_pairs:
            safe_q = html.escape(str(user_q))
            safe_a = html.escape(str(bot_a)).replace("\n","<br>")
            chat_body += f"""
            <div class="msg-user"><div class="bubble-user">{safe_q}</div></div>
            <div class="msg-bot"><div class="bot-avatar">⚕</div><div class="bubble-bot">{safe_a}</div></div>"""

    st.markdown(f"""
    <div class="chat-outer">
        <div class="chat-header">
            <div class="chat-header-dot"></div>
            <div>
                <div class="chat-header-name">MedAI Assistant</div>
                <div class="chat-header-sub">Answers from your report + medical knowledge</div>
            </div>
        </div>
        <div class="chat-messages">{chat_body}</div>
    </div>
    """, unsafe_allow_html=True)

    # Input — callback avoids the session state crash
    def _on_input():
        val = st.session_state.get("_chat_widget","").strip()
        if val:
            st.session_state._pending_q = val
        st.session_state["_chat_widget"] = ""

    col_in, col_btn = st.columns([5,1])
    with col_in:
        st.text_input("", placeholder="Type your question and press Enter…",
                      key="_chat_widget", label_visibility="collapsed", on_change=_on_input)
    with col_btn:
        send_clicked = st.button("Send →", type="primary", use_container_width=True)

    if send_clicked:
        val = st.session_state.get("_chat_widget","").strip()
        if val:
            st.session_state._pending_q = val
            st.session_state["_chat_widget"] = ""

    user_query = selected_chip or st.session_state._pending_q
    if user_query:
        st.session_state._pending_q = ""
        with st.spinner("MedAI is thinking…"):
            try:
                resp   = chatbot.ask(user_query)
                answer = resp["answer"]
                if not answer or len(answer.strip()) < 5:
                    answer = "I couldn't generate a response. Please try rephrasing."
            except Exception as e:
                answer = f"Something went wrong: {str(e)[:200]}"
        st.session_state.chat_history = chatbot.get_history()
        st.rerun()

    if chatbot.get_history():
        _, col_clr = st.columns([5,1])
        with col_clr:
            if st.button("🗑  Clear", use_container_width=True):
                st.session_state.chat_history = []
                st.rerun()


# ══ ABOUT ══
elif st.session_state.page == "about":

    st.markdown('<div class="eyebrow">About</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">MedAI — Report Intelligence</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">An AI-powered medical report assistant.</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("""
        <div class="about-card">
            <h4>What it does</h4>
            <p style="font-size:13.5px;color:#374151;line-height:1.75;margin:0">
                MedAI reads your medical PDF, extracts lab values, checks them against clinical
                reference ranges, and generates plain-language summaries. The chat assistant
                answers questions about your report <em>and</em> general medical questions.
            </p>
        </div>
        <div class="disclaimer">
            <strong>⚠ For educational purposes only.</strong><br>
            MedAI is not a diagnostic tool. Always consult a qualified doctor for health decisions.
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="about-card">
            <h4>Technology stack</h4>
            <div class="tech-row"><span class="tech-lbl">LLM</span><span class="tech-val">Qwen2.5-7B-Instruct</span></div>
            <div class="tech-row"><span class="tech-lbl">Embeddings</span><span class="tech-val">all-MiniLM-L6-v2</span></div>
            <div class="tech-row"><span class="tech-lbl">Vector store</span><span class="tech-val">FAISS (IndexFlatL2)</span></div>
            <div class="tech-row"><span class="tech-lbl">PDF parsing</span><span class="tech-val">pdfplumber + PyMuPDF</span></div>
            <div class="tech-row"><span class="tech-lbl">Interface</span><span class="tech-val">Streamlit</span></div>
            <div class="tech-row"><span class="tech-lbl">Reference ranges</span><span class="tech-val">45 tests covered</span></div>
        </div>
        <div class="about-card">
            <h4>Project</h4>
            <p style="font-size:13.5px;color:#374151;line-height:1.75;margin:0">
                Guided by <strong>Dr. Y. Anuradha</strong>.<br>
                Built with open-source models via the Hugging Face Inference API.
            </p>
        </div>
        """, unsafe_allow_html=True)