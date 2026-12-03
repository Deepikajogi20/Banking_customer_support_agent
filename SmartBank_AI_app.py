import re
from datetime import datetime

import streamlit as st

from rag_pipeline import BankingRAGPipeline


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================
st.set_page_config(
    page_title="SmartBank AI | Intelligent Banking Support",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# PREMIUM HYBRID DESIGN SYSTEM
# Dark navy sidebar + light workspace + blue/teal accents
# ==========================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --navy: #101f36;
        --navy-2: #172d4b;
        --blue: #3478f6;
        --blue-soft: #eaf1ff;
        --teal: #16a6a1;
        --ink: #17263d;
        --muted: #718096;
        --line: #e4eaf2;
        --canvas: #f4f7fb;
        --white: #ffffff;
        --green: #15966a;
        --amber: #d58b1f;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background: var(--canvas) !important;
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(244, 247, 251, 0.92);
    }

    [data-testid="stMain"] > div {
        padding-top: 1.15rem;
        padding-bottom: 5rem;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101f36 0%, #142b49 100%);
        border-right: 1px solid #203b5c;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 1.5rem 1rem 1.2rem 1rem;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] span {
        color: #eaf1fb;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] * {
        color: #17263d !important;
    }

    [data-testid="stSidebar"] [data-testid="stAlert"] * {
        color: #176346 !important;
    }

    .brand-wrap {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 5px 4px 20px 4px;
    }

    .brand-icon {
        width: 44px;
        height: 44px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 14px;
        background: linear-gradient(145deg, #4388ff, #1b58c8);
        box-shadow: 0 8px 20px rgba(42, 111, 236, .28);
        color: white;
        font-size: 1.35rem;
    }

    .brand-name {
        color: #ffffff;
        font-family: 'Manrope', sans-serif;
        font-size: 1.08rem;
        font-weight: 800;
        letter-spacing: -.3px;
        line-height: 1.2;
    }

    .brand-caption {
        color: #9eb2cc !important;
        font-size: .72rem;
        margin-top: 3px;
    }

    .sidebar-label {
        color: #829bb9 !important;
        font-size: .67rem;
        font-weight: 800;
        letter-spacing: 1.5px;
        margin: 18px 0 8px 5px;
        text-transform: uppercase;
    }

    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 5px;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        background: transparent;
        border: 1px solid transparent;
        border-radius: 11px;
        padding: 10px 12px;
        transition: all .18s ease;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: #1c385a;
        border-color: #2b4c70;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(100deg, #245db3, #214b83);
        border-color: #3f78c5;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label p {
        color: #f3f7fc !important;
        font-weight: 600;
        font-size: .88rem;
    }

    [data-testid="stSidebar"] hr {
        border-color: #29425f;
        margin: 1.1rem 0;
    }

    [data-testid="stSidebar"] div.stButton > button {
        background: #1b3859 !important;
        border: 1px solid #345574 !important;
        border-radius: 10px !important;
        color: #f5f8fc !important;
        min-height: 42px;
        text-align: center;
    }

    [data-testid="stSidebar"] div.stButton > button:hover {
        background: #25496f !important;
        border-color: #5b8cc4 !important;
    }

    /* Main workspace typography */
    .topline {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin: 0 0 1.1rem 0;
    }

    .breadcrumb {
        color: #8492a6;
        font-size: .78rem;
        font-weight: 600;
        letter-spacing: .2px;
    }

    .live-pill {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        background: #e8f7f1;
        border: 1px solid #c8eadb;
        color: #14734f;
        border-radius: 999px;
        padding: 6px 11px;
        font-size: .72rem;
        font-weight: 800;
        white-space: nowrap;
    }

    .live-dot {
        width: 7px;
        height: 7px;
        background: #18a875;
        border-radius: 50%;
        box-shadow: 0 0 0 4px rgba(24,168,117,.12);
    }

    .eyebrow {
        color: #3478c9;
        font-size: .69rem;
        font-weight: 800;
        letter-spacing: 1.7px;
        text-transform: uppercase;
        margin-bottom: 7px;
    }

    .page-title {
        color: #14243b;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.65rem, 3vw, 2.25rem);
        font-weight: 800;
        letter-spacing: -1px;
        line-height: 1.15;
        margin: 0;
    }

    .page-subtitle {
        color: #748196;
        font-size: .91rem;
        line-height: 1.6;
        margin: 8px 0 1.2rem 0;
        max-width: 850px;
    }

    /* Hero */
    .hero {
        position: relative;
        overflow: hidden;
        background: linear-gradient(112deg, #142943 0%, #1b4168 58%, #24658a 100%);
        border: 1px solid rgba(255,255,255,.10);
        border-radius: 20px;
        padding: 27px 30px;
        margin: .65rem 0 1.2rem 0;
        box-shadow: 0 13px 30px rgba(24, 54, 87, .13);
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 260px;
        height: 260px;
        right: -72px;
        top: -125px;
        border: 1px solid rgba(255,255,255,.12);
        border-radius: 50%;
        box-shadow: 0 0 0 28px rgba(255,255,255,.035),
                    0 0 0 58px rgba(255,255,255,.025);
    }

    .hero-kicker {
        color: #a9d5ff;
        font-size: .68rem;
        font-weight: 800;
        letter-spacing: 1.8px;
        text-transform: uppercase;
        margin-bottom: 9px;
    }

    .hero h2 {
        color: #ffffff !important;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.35rem, 2.5vw, 1.85rem);
        font-weight: 800;
        letter-spacing: -.6px;
        margin: 0 0 8px 0;
    }

    .hero p {
        color: #d3e2f2 !important;
        font-size: .88rem;
        line-height: 1.65;
        margin: 0;
        max-width: 760px;
    }

    .hero-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 17px;
    }

    .hero-tag {
        background: rgba(255,255,255,.10);
        border: 1px solid rgba(255,255,255,.17);
        color: #e7f2ff;
        border-radius: 999px;
        padding: 6px 10px;
        font-size: .68rem;
        font-weight: 700;
    }

    /* Metric cards */
    .metric-card {
        background: #ffffff;
        border: 1px solid #e4eaf2;
        border-radius: 15px;
        padding: 17px 18px;
        min-height: 126px;
        box-shadow: 0 5px 18px rgba(22, 42, 68, .045);
    }

    .metric-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 13px;
    }

    .metric-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 35px;
        height: 35px;
        border-radius: 11px;
        background: #edf3ff;
        font-size: 1.08rem;
    }

    .metric-label {
        color: #7b899c;
        font-size: .72rem;
        font-weight: 700;
    }

    .metric-value {
        color: #162943;
        font-family: 'Manrope', sans-serif;
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: -.8px;
        line-height: 1;
    }

    .metric-note {
        color: #9aa5b4;
        font-size: .68rem;
        margin-top: 7px;
    }

    /* Sections and panels */
    .section-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin: 1.45rem 0 .65rem 0;
    }

    .section-title {
        color: #172b45;
        font-family: 'Manrope', sans-serif;
        font-size: 1.02rem;
        font-weight: 800;
        letter-spacing: -.25px;
    }

    .section-caption {
        color: #8a97a8;
        font-size: .72rem;
    }

    .surface-card {
        background: #ffffff;
        border: 1px solid #e3eaf2;
        border-radius: 15px;
        padding: 18px 19px;
        box-shadow: 0 5px 18px rgba(22, 42, 68, .035);
    }

    .surface-title {
        color: #1b304b;
        font-weight: 800;
        font-size: .91rem;
        margin-bottom: 5px;
    }

    .surface-text {
        color: #7a8799;
        font-size: .79rem;
        line-height: 1.6;
    }

    .mini-label {
        color: #8a97a8;
        font-size: .66rem;
        font-weight: 800;
        letter-spacing: 1.2px;
        text-transform: uppercase;
    }

    .info-strip {
        background: #edf5ff;
        border: 1px solid #d7e7fb;
        border-left: 4px solid #4c8fe8;
        border-radius: 11px;
        color: #355777;
        padding: 13px 15px;
        font-size: .8rem;
        line-height: 1.55;
        margin: .8rem 0 1rem 0;
    }

    .security-strip {
        background: #fff7e8;
        border: 1px solid #f1dfb9;
        border-left: 4px solid #e2a63a;
        border-radius: 11px;
        color: #76551e;
        padding: 14px 16px;
        font-size: .8rem;
        line-height: 1.6;
        margin: .8rem 0 1.1rem 0;
    }

    .feature-card {
        background: #ffffff;
        border: 1px solid #e3eaf2;
        border-radius: 14px;
        padding: 17px;
        min-height: 135px;
        box-shadow: 0 5px 16px rgba(22, 42, 68, .035);
    }

    .feature-icon {
        font-size: 1.25rem;
        margin-bottom: 10px;
    }

    .feature-title {
        color: #1b304b;
        font-size: .88rem;
        font-weight: 800;
        margin-bottom: 6px;
    }

    .feature-text {
        color: #7b899b;
        font-size: .76rem;
        line-height: 1.55;
    }

    /* Streamlit controls */
    div.stButton > button {
        border-radius: 11px !important;
        border: 1px solid #dce5ef !important;
        background: #ffffff !important;
        color: #23405f !important;
        font-size: .82rem !important;
        font-weight: 700 !important;
        min-height: 45px;
        box-shadow: 0 3px 10px rgba(22,42,68,.025);
        transition: all .16s ease;
    }

    div.stButton > button:hover {
        border-color: #8bb3e8 !important;
        background: #f5f9ff !important;
        color: #205da5 !important;
        transform: translateY(-1px);
    }

    div.stButton > button[kind="primary"] {
        background: linear-gradient(100deg, #3478f6, #2765d3) !important;
        border: 1px solid #3478f6 !important;
        color: #ffffff !important;
    }

    [data-testid="stChatMessage"] {
        background: #ffffff;
        border: 1px solid #e3eaf2;
        border-radius: 15px;
        padding: 14px 16px;
        box-shadow: 0 4px 13px rgba(22,42,68,.035);
        margin-bottom: 11px;
    }

    [data-testid="stChatInput"] {
        background: #ffffff;
        border: 1px solid #d6e1ed;
        border-radius: 15px;
        box-shadow: 0 8px 24px rgba(22,42,68,.09);
    }

    [data-testid="stChatInput"] textarea {
        color: #172b45 !important;
    }

    [data-testid="stExpander"] {
        background: #ffffff;
        border: 1px solid #e1e8f0;
        border-radius: 12px;
        overflow: hidden;
    }

    [data-testid="stForm"] {
        background: #ffffff;
        border: 1px solid #e1e8f0;
        border-radius: 15px;
        padding: 18px 20px;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stSelectbox"] div[data-baseweb="select"] {
        border-radius: 10px;
    }

    .empty-state {
        background: linear-gradient(135deg, #ffffff, #f4f8fe);
        border: 1px dashed #cbd9e8;
        border-radius: 15px;
        padding: 22px;
        text-align: center;
        margin: .7rem 0 1rem 0;
    }

    .empty-state-title {
        color: #244768;
        font-weight: 800;
        font-size: .95rem;
        margin-bottom: 5px;
    }

    .empty-state-text {
        color: #8795a7;
        font-size: .77rem;
    }

    .footer {
        color: #a0aaba;
        text-align: center;
        font-size: .68rem;
        padding: 25px 0 8px 0;
    }

    @media (max-width: 768px) {
        .hero { padding: 22px; }
        .metric-card { min-height: 112px; }
        .topline { align-items: flex-start; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================================
# SESSION STATE
# ==========================================================
DEFAULTS = {
    "messages": [],
    "pending_question": "",
    "complaints": [],
    "bot": None,
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================================
# RAG INITIALIZATION
# ==========================================================
@st.cache_resource(show_spinner=False)
def load_banking_bot():
    return BankingRAGPipeline()


try:
    if st.session_state.bot is None:
        with st.spinner("Preparing SmartBank AI knowledge engine..."):
            st.session_state.bot = load_banking_bot()

    bot = st.session_state.bot
    bot_status = True
    initialization_error = ""
except Exception as error:
    bot = None
    bot_status = False
    initialization_error = str(error)


# ==========================================================
# HELPERS
# ==========================================================
def page_header(eyebrow, title, subtitle):
    st.markdown(
        f"""
        <div class="eyebrow">{eyebrow}</div>
        <h1 class="page-title">{title}</h1>
        <p class="page-subtitle">{subtitle}</p>
        """,
        unsafe_allow_html=True,
    )


def section_heading(title, caption=""):
    caption_html = f'<span class="section-caption">{caption}</span>' if caption else ""
    st.markdown(
        f"""
        <div class="section-row">
            <div class="section-title">{title}</div>
            {caption_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(icon, label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-head">
                <span class="metric-label">{label}</span>
                <span class="metric-icon">{icon}</span>
            </div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def contains_possible_secret(text):
    """Block likely credential values before sending or storing user text."""
    patterns = [
        r"\b(?:otp|one[- ]time password)\s*(?:is|:|=)?\s*\d{4,8}\b",
        r"\b(?:upi pin|atm pin|pin)\s*(?:is|:|=)?\s*\d{4,6}\b",
        r"\b(?:cvv|cvc)\s*(?:is|:|=)?\s*\d{3,4}\b",
        r"\bpassword\s*(?:is|:|=)\s*\S+",
        r"\b(?:\d[ -]*?){13,19}\b",
    ]
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)


def render_footer():
    st.markdown(
        '<div class="footer">SMARTBANK AI &nbsp;•&nbsp; Academic Project Demonstration &nbsp;•&nbsp; Generative AI + RAG</div>',
        unsafe_allow_html=True,
    )


def render_sources(sources):
    if sources:
        with st.expander("📚 View knowledge sources used"):
            for source in sources:
                st.markdown(f"- `{source}`")


def render_topline(section_name, online=True):
    status = (
        '<span class="live-pill"><span class="live-dot"></span> AI ENGINE ONLINE</span>'
        if online
        else '<span class="live-pill" style="background:#fff0ee;color:#a33d35;">AI ENGINE OFFLINE</span>'
    )
    st.markdown(
        f"""
        <div class="topline">
            <div class="breadcrumb">SMARTBANK AI&nbsp;&nbsp; / &nbsp;&nbsp;{section_name}</div>
            {status}
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================
with st.sidebar:
    st.markdown(
        """
        <div class="brand-wrap">
            <div class="brand-icon">🏦</div>
            <div>
                <div class="brand-name">SmartBank AI</div>
                <div class="brand-caption">Intelligent Banking Support</div>
            </div>
        </div>
        <div class="sidebar-label">Workspace</div>
        """,
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "Navigate",
        [
            "💬  AI Chat Support",
            "🛡️  Fraud & Security",
            "📝  Complaint Registration",
            "ℹ️  About Project",
        ],
        label_visibility="collapsed",
    )

    st.markdown('<div class="sidebar-label">Preferences</div>', unsafe_allow_html=True)
    language = st.selectbox(
        "Response language",
        ["English", "Telugu"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    if bot_status:
        st.success("AI knowledge engine ready")
    else:
        st.error("AI knowledge engine unavailable")

    st.markdown(
        """
        <div style="color:#9db1ca;font-size:.72rem;line-height:1.55;padding:5px 3px;">
            Responses are generated from the project's sample banking documents.
            Never enter confidential banking details.
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("↻  Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = ""
        st.rerun()

    st.markdown("---")
    st.markdown(
        '<div style="color:#829bb9;font-size:.68rem;padding:0 3px;">DEMO ENVIRONMENT<br>Fictional SmartBank • No real account access</div>',
        unsafe_allow_html=True,
    )


# ==========================================================
# GLOBAL ERROR STATE
# ==========================================================
if not bot_status:
    render_topline("SYSTEM STATUS", online=False)
    page_header(
        "SMARTBANK AI WORKSPACE",
        "Banking Customer Support",
        "The interface loaded, but the RAG knowledge engine could not be initialized.",
    )
    st.error(
        "Check your Groq API key, dependencies, document folder, and the error below."
    )
    st.code(initialization_error)
    st.stop()


# ==========================================================
# PAGE 1 — AI CHAT SUPPORT
# ==========================================================
if selected_page == "💬  AI Chat Support":
    render_topline("CUSTOMER EXPERIENCE")
    page_header(
        "SMARTBANK AI / CUSTOMER EXPERIENCE",
        "Banking Support Workspace",
        "A document-grounded assistant for everyday banking questions, service guidance and digital safety.",
    )

    try:
        unique_documents = len({chunk.get("source", "Unknown") for chunk in bot.chunks})
        total_chunks = len(bot.chunks)
    except Exception:
        unique_documents = 0
        total_chunks = 0

    total_messages = len(st.session_state.messages)

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">YOUR DIGITAL BANKING ASSISTANT</div>
            <h2>Good to see you. How can we help today?</h2>
            <p>
                Ask about accounts, cards, loans, transactions or digital banking.
                SmartBank AI retrieves relevant passages from its knowledge base
                before generating a response.
            </p>
            <div class="hero-tags">
                <span class="hero-tag">✦ Retrieval-Augmented Generation</span>
                <span class="hero-tag">⌁ Semantic document search</span>
                <span class="hero-tag">🔒 Security-first guidance</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    metric_columns = st.columns(3, gap="medium")
    metrics = [
        ("📚", "Knowledge documents", unique_documents, "Sample banking reference files"),
        ("🧠", "Indexed text chunks", total_chunks, "Searchable semantic segments"),
        ("💬", "Session messages", total_messages, "Current conversation"),
    ]
    for column, item in zip(metric_columns, metrics):
        with column:
            metric_card(*item)

    section_heading("Quick assistance", "Select a question to get started")
    quick_questions = [
        "What should I do if my debit card is lost?",
        "How can I reset my internet banking password?",
        "What should I do if my UPI transaction fails?",
        "How can I report a suspicious banking transaction?",
    ]

    quick_columns = st.columns(2, gap="small")
    for index, question in enumerate(quick_questions):
        with quick_columns[index % 2]:
            if st.button(
                question,
                key=f"quick_question_{index}",
                use_container_width=True,
            ):
                st.session_state.pending_question = question
                st.rerun()

    section_heading("AI conversation", "Answers are grounded in retrieved documents")
    if not st.session_state.messages:
        st.markdown(
            """
            <div class="empty-state">
                <div style="font-size:1.7rem;margin-bottom:7px;">💬</div>
                <div class="empty-state-title">Your conversation starts here</div>
                <div class="empty-state-text">
                    Ask a banking question or choose one of the quick prompts above.
                    Retrieved source documents appear below assistant responses.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    for message in st.session_state.messages:
        avatar = "🧑" if message["role"] == "user" else "🏦"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])
            if message["role"] == "assistant":
                render_sources(message.get("sources", []))

    typed_question = st.chat_input(
        "Ask SmartBank AI about a banking service..."
    )
    question = typed_question or st.session_state.pending_question

    if question:
        st.session_state.pending_question = ""

        if contains_possible_secret(question):
            st.warning(
                "For your safety, this message appears to contain a possible "
                "banking credential or card number. It has not been sent to the "
                "AI or added to the conversation. Remove the sensitive value "
                "and ask your question again."
            )
        else:
            previous_history = st.session_state.messages[-12:].copy()
            st.session_state.messages.append(
                {"role": "user", "content": question}
            )

            with st.chat_message("user", avatar="🧑"):
                st.markdown(question)

            with st.chat_message("assistant", avatar="🏦"):
                with st.spinner(
                    "Searching banking documents and preparing your answer..."
                ):
                    try:
                        result = bot.answer_question(
                            question=question,
                            chat_history=previous_history,
                            response_language=language,
                        )
                        answer = result["answer"]
                        sources = result.get("sources", [])
                        st.markdown(answer)
                        render_sources(sources)

                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": answer,
                                "sources": sources,
                            }
                        )
                    except Exception as error:
                        st.error(
                            "Sorry, I could not process your question. "
                            "Please try again."
                        )
                        st.caption(str(error))

    render_footer()


# ==========================================================
# PAGE 2 — FRAUD & SECURITY
# ==========================================================
elif selected_page == "🛡️  Fraud & Security":
    render_topline("SECURITY INTELLIGENCE")
    page_header(
        "PROTECT YOURSELF",
        "Fraud & Security Centre",
        "Practical awareness guidance for safer digital banking and faster response to cyber financial fraud.",
    )

    st.markdown(
        """
        <div class="security-strip">
            <b>⚠ Security first:</b> Never share your OTP, ATM PIN, UPI PIN, CVV,
            password or complete card details with anyone — including callers
            claiming to be bank employees.
        </div>
        """,
        unsafe_allow_html=True,
    )

    section_heading("Common fraud scenarios", "Awareness and prevention")
    security_topics = {
        "📱 UPI payment fraud": [
            "Never enter your UPI PIN to receive money.",
            "Verify the receiver before approving a payment.",
            "Do not scan unknown QR codes to receive money.",
            "Do not approve unexpected collect requests.",
        ],
        "🎣 Phishing and fake links": [
            "Avoid clicking suspicious banking links.",
            "Do not download unknown APK files.",
            "Check website addresses carefully.",
            "Use only verified banking applications.",
        ],
        "💳 Lost or stolen card": [
            "Contact the bank through a verified official channel.",
            "Request immediate card blocking.",
            "Ask about the replacement-card procedure.",
            "Monitor transactions for suspicious activity.",
        ],
        "📞 Fake customer support": [
            "Do not trust unverified customer-care numbers.",
            "Never install remote-access apps at a stranger's request.",
            "Never disclose banking credentials over a call.",
            "Use contact details from the bank's official website.",
        ],
    }

    topic_columns = st.columns(2, gap="medium")
    for index, (topic, tips) in enumerate(security_topics.items()):
        with topic_columns[index % 2]:
            with st.expander(topic, expanded=True):
                for tip in tips:
                    st.markdown(f"- {tip}")

    section_heading("If cyber financial fraud happens", "India — official reporting channels")
    left, right = st.columns(2, gap="medium")
    with left:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">☎️</div>
                <div class="mini-label">National cyber-fraud helpline</div>
                <div style="font-family:Manrope;font-size:2rem;font-weight:800;color:#172b45;">1930</div>
                <div class="feature-text">
                    Report cyber financial fraud promptly and contact your bank
                    through a verified official channel.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">🌐</div>
                <div class="mini-label">National Cyber Crime Reporting Portal</div>
                <div class="feature-title">cybercrime.gov.in</div>
                <div class="feature-text">
                    Use the official portal to submit a cybercrime report.
                    Keep relevant transaction details available for the report.
                </div>
                <a href="https://cybercrime.gov.in/" target="_blank"
                   style="color:#3478f6;font-size:.78rem;font-weight:800;">
                   Open official reporting portal ↗
                </a>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.info(
        "For urgent account or card issues, also contact your bank using a "
        "verified official phone number or app."
    )
    render_footer()


# ==========================================================
# PAGE 3 — COMPLAINT REGISTRATION (DEMO)
# ==========================================================
elif selected_page == "📝  Complaint Registration":
    render_topline("CUSTOMER CARE")
    page_header(
        "CUSTOMER CARE",
        "Complaint Management",
        "Create and review sample complaint records within this demonstration application.",
    )

    st.markdown(
        """
        <div class="info-strip">
            <b>Demo environment:</b> This form does not contact a real bank or
            submit an actual complaint. Do not enter account numbers, card numbers,
            OTPs, PINs, passwords, addresses or other sensitive personal information.
        </div>
        """,
        unsafe_allow_html=True,
    )

    form_col, summary_col = st.columns([1.45, 0.85], gap="large")

    with form_col:
        section_heading("Create a support case", "All fields are for demonstration")
        with st.form("complaint_form", clear_on_submit=True):
            complaint_category = st.selectbox(
                "Complaint category",
                [
                    "Failed UPI Transaction",
                    "ATM Cash Withdrawal Issue",
                    "Debit/Credit Card Issue",
                    "Internet/Mobile Banking Issue",
                    "Loan or EMI Query",
                    "Suspicious Transaction",
                    "Other",
                ],
            )
            complaint_description = st.text_area(
                "Describe your issue",
                placeholder=(
                    "Explain what happened. Do not include confidential "
                    "banking or personal information."
                ),
                max_chars=1000,
                height=150,
            )
            submitted = st.form_submit_button(
                "＋  Register demo complaint",
                use_container_width=True,
                type="primary",
            )

        if submitted:
            if not complaint_description.strip():
                st.error("Please describe your issue before submitting.")
            elif contains_possible_secret(complaint_description):
                st.error(
                    "The description appears to contain sensitive banking "
                    "information. Remove it before submitting."
                )
            else:
                complaint_id = (
                    "SB-DEMO-" + datetime.now().strftime("%Y%m%d%H%M%S")
                )
                complaint = {
                    "id": complaint_id,
                    "category": complaint_category,
                    "description": complaint_description.strip(),
                    "status": "Received (Demo)",
                    "created_at": datetime.now().strftime("%d %b %Y, %I:%M %p"),
                }
                st.session_state.complaints.append(complaint)
                st.success("Demo complaint registered successfully.")
                st.markdown(f"**Demo case ID:** `{complaint_id}`")

    with summary_col:
        section_heading("Case overview")
        total_cases = len(st.session_state.complaints)
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="mini-label">Total demo cases</div>
                <div style="font-family:Manrope;font-size:2.2rem;font-weight:800;color:#172b45;margin:5px 0;">
                    {total_cases}
                </div>
                <div class="surface-text">Cases created in this browser session</div>
                <hr style="border:0;border-top:1px solid #e7edf4;margin:16px 0;">
                <div class="mini-label">Processing status</div>
                <div style="color:#15966a;font-weight:800;font-size:.86rem;margin-top:7px;">
                    ● Demo records only
                </div>
                <div class="surface-text" style="margin-top:5px;">
                    No real bank submission or backend case processing occurs.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if st.session_state.complaints:
        section_heading("Complaint history", "Most recent cases first")
        for complaint in reversed(st.session_state.complaints):
            with st.expander(
                f"{complaint['id']}  ·  {complaint['category']}"
            ):
                detail_col, status_col = st.columns([2, 1])
                with detail_col:
                    st.write("**Description**")
                    st.write(complaint["description"])
                    st.caption(complaint.get("created_at", "Current session"))
                with status_col:
                    st.write("**Status**")
                    st.success(complaint["status"])

        st.caption(
            "Demo complaint records remain only in the current Streamlit session "
            "and are not stored in a permanent database."
        )

    render_footer()


# ==========================================================
# PAGE 4 — ABOUT PROJECT
# ==========================================================
elif selected_page == "ℹ️  About Project":
    render_topline("PROJECT OVERVIEW")
    page_header(
        "PROJECT OVERVIEW",
        "About SmartBank AI",
        "An academic demonstration of Generative AI and Retrieval-Augmented Generation for banking customer support.",
    )

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">GENERATIVE AI + RETRIEVAL-AUGMENTED GENERATION</div>
            <h2>Relevant documents. Context-aware answers.</h2>
            <p>
                SmartBank AI retrieves relevant passages from sample banking
                documents and provides them as context to a Large Language Model
                to generate a response with source references.
            </p>
            <div class="hero-tags">
                <span class="hero-tag">Python</span>
                <span class="hero-tag">Streamlit</span>
                <span class="hero-tag">FAISS</span>
                <span class="hero-tag">Sentence Transformers</span>
                <span class="hero-tag">Groq LLM</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    section_heading("Technology stack", "Tools used in this project")
    technologies = [
        ("🐍", "Python", "Core programming language and application logic"),
        ("🖥️", "Streamlit", "Interactive multi-page web application"),
        ("⚡", "Groq API", "Large Language Model inference"),
        ("🔎", "Sentence Transformers", "Converts text into semantic embeddings"),
        ("🧭", "FAISS", "Vector similarity search and retrieval"),
        ("📚", "RAG", "Grounds responses in retrieved document context"),
    ]

    tech_columns = st.columns(3, gap="medium")
    for index, (icon, technology, purpose) in enumerate(technologies):
        with tech_columns[index % 3]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{icon}</div>
                    <div class="feature-title">{technology}</div>
                    <div class="feature-text">{purpose}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    section_heading("How the system works", "Retrieval-Augmented Generation workflow")
    workflow = [
        ("01", "Customer question", "A user submits a banking-related question."),
        ("02", "Text embedding", "The question is converted into a vector representation."),
        ("03", "FAISS retrieval", "Similar chunks are searched in the indexed documents."),
        ("04", "Context assembly", "Relevant document passages are added to the prompt."),
        ("05", "LLM response", "The Groq-hosted model generates a contextual answer."),
        ("06", "Source display", "The app displays the response and retrieved source filenames."),
    ]

    for number, title, description in workflow:
        st.markdown(
            f"""
            <div style="display:flex;gap:14px;align-items:flex-start;background:#fff;
                        border:1px solid #e4eaf2;border-radius:12px;padding:13px 15px;
                        margin:7px 0;">
                <div style="background:#eaf1ff;color:#3478f6;border-radius:9px;
                            min-width:36px;height:36px;display:flex;align-items:center;
                            justify-content:center;font-weight:800;font-size:.75rem;">
                    {number}
                </div>
                <div>
                    <div style="color:#1b304b;font-size:.84rem;font-weight:800;">{title}</div>
                    <div style="color:#7b899b;font-size:.75rem;line-height:1.5;">{description}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    section_heading("Project scope and limitations")
    st.markdown(
        """
        <div class="surface-card">
            <ul style="color:#718096;font-size:.82rem;line-height:1.9;margin-bottom:0;">
                <li>Informational banking support using sample documents.</li>
                <li>Retrieval of relevant banking policy content.</li>
                <li>Context-aware responses from a Large Language Model.</li>
                <li>English and Telugu response options.</li>
                <li>Fraud awareness and security guidance.</li>
                <li>Demonstration complaint registration.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.warning(
        "SmartBank is fictional. This project does not connect to real bank "
        "accounts, perform financial transactions, or submit actual banking "
        "complaints. The sample documents are not official bank policies."
    )
    render_footer()
