import re
from datetime import datetime

import streamlit as st

from rag_pipeline import BankingRAGPipeline


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================
st.set_page_config(
    page_title="SmartBank AI | Banking Support",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# CUSTOM FINTECH UI
# ==========================================================
st.markdown(
    """
    <style>
    :root {
        --navy: #10233f;
        --navy-2: #17395f;
        --blue: #2866a5;
        --ink: #172b4d;
        --muted: #64748b;
        --surface: #ffffff;
        --page: #edf2f8;
        --line: #d8e1ec;
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background: var(--page) !important;
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(237, 242, 248, 0.92);
    }

    [data-testid="stMain"] > div {
        padding-top: 1.4rem;
        padding-bottom: 8rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d2039 0%, #142f50 100%);
        border-right: 1px solid #294664;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.6rem;
    }

     [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] span {
        color: #f4f7fb;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] * {
        color: #172b4d !important;
    }

    [data-testid="stSidebar"] [data-testid="stAlert"] {
        border-radius: 12px;
        border: 1px solid #b9e3ca;
        background: #eaf8ef;
    }

    [data-testid="stSidebar"] [data-testid="stAlert"] * {
        color: #17663b !important;
    }

    .brand-mark {
        display: flex;
        align-items: center;
        gap: 10px;
        color: #ffffff;
        font-size: 1.25rem;
        font-weight: 800;
        letter-spacing: -0.3px;
        margin: 0 0 3px 0;
    }

    .brand-subtitle {
        color: #b8c9dc !important;
        font-size: 0.83rem;
        margin: 0 0 1.4rem 0;
    }

    .sidebar-caption {
        color: #a9bdd2 !important;
        font-size: 0.75rem;
        line-height: 1.5;
    }

    .page-eyebrow {
        color: #3975b4;
        font-size: 0.76rem;
        font-weight: 800;
        letter-spacing: 1.6px;
        text-transform: uppercase;
        margin-bottom: 0.25rem;
    }

    .page-title {
        color: #10233f;
        font-size: clamp(1.7rem, 3vw, 2.25rem);
        font-weight: 850;
        letter-spacing: -0.9px;
        line-height: 1.15;
        margin: 0;
    }

    .page-subtitle {
        color: #64748b;
        font-size: 0.98rem;
        margin-top: 0.55rem;
        margin-bottom: 1.25rem;
    }

    .hero-panel {
        position: relative;
        overflow: hidden;
        background: linear-gradient(115deg, #10233f 0%, #17395f 58%, #285783 100%);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 22px;
        padding: 30px 32px;
        color: #ffffff;
        margin: 1.1rem 0 1.25rem 0;
        box-shadow: 0 14px 34px rgba(16,35,63,0.16);
    }

    .hero-panel:after {
        content: "";
        position: absolute;
        width: 230px;
        height: 230px;
        border-radius: 50%;
        right: -65px;
        top: -105px;
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(255,255,255,0.09);
    }

    .hero-kicker {
        color: #b9d8f5;
        font-size: 0.75rem;
        font-weight: 800;
        letter-spacing: 1.7px;
        text-transform: uppercase;
        margin-bottom: 9px;
    }

    .hero-panel h2 {
        color: #ffffff !important;
        font-size: clamp(1.45rem, 2.6vw, 2rem);
        font-weight: 800;
        letter-spacing: -0.6px;
        margin: 0 0 9px 0;
    }

    .hero-panel p {
        color: #dce9f7 !important;
        font-size: 0.95rem;
        line-height: 1.65;
        max-width: 780px;
        margin: 0;
    }

    .hero-pill {
        display: inline-block;
        margin-top: 18px;
        border: 1px solid rgba(210,232,255,0.3);
        background: rgba(255,255,255,0.09);
        color: #e8f3ff;
        border-radius: 999px;
        padding: 6px 12px;
        font-size: 0.76rem;
        font-weight: 650;
    }

    .metric-card {
        background: #ffffff;
        border: 1px solid #d7e1ed;
        border-radius: 17px;
        padding: 19px 20px 17px 20px;
        min-height: 142px;
        box-shadow: 0 6px 18px rgba(16,35,63,0.055);
    }

    .metric-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 13px;
    }

    .metric-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 39px;
        height: 39px;
        border-radius: 12px;
        background: #edf4fc;
        font-size: 1.2rem;
    }

    .metric-label {
        color: #64748b;
        font-size: 0.78rem;
        font-weight: 700;
    }

    .metric-value {
        color: #10233f;
        font-size: 2rem;
        line-height: 1;
        font-weight: 850;
        letter-spacing: -0.8px;
    }

    .metric-note {
        color: #8291a5;
        font-size: 0.72rem;
        margin-top: 8px;
    }

    .section-heading {
        color: #10233f;
        font-size: 1.22rem;
        font-weight: 800;
        letter-spacing: -0.25px;
        margin: 1.45rem 0 0.25rem 0;
    }

    .section-help {
        color: #64748b;
        font-size: 0.88rem;
        margin: 0 0 0.85rem 0;
    }

    div.stButton > button {
        border-radius: 12px;
        min-height: 48px;
        border: 1px solid #d4deea;
        background: #ffffff;
        color: #183653;
        font-weight: 650;
        text-align: left;
        box-shadow: 0 3px 10px rgba(16,35,63,0.035);
        transition: all 0.18s ease;
    }

    div.stButton > button:hover {
        border-color: #6c9dcc;
        color: #174f82;
        background: #f7fbff;
        transform: translateY(-1px);
    }

    [data-testid="stSidebar"] div.stButton > button {
        background: #1b3b5d !important;
        color: #ffffff !important;
        border: 1px solid #355777 !important;
        text-align: center;
    }

    [data-testid="stSidebar"] div.stButton > button p {
        color: #ffffff !important;
    }

    [data-testid="stChatMessage"] {
        background: #ffffff;
        border: 1px solid #dce5ef;
        border-radius: 16px;
        padding: 15px 17px;
        box-shadow: 0 4px 13px rgba(16,35,63,0.035);
        margin-bottom: 12px;
    }

    [data-testid="stChatInput"] {
        background: #ffffff;
        border: 1px solid #cbd8e6;
        border-radius: 16px;
        box-shadow: 0 8px 26px rgba(16,35,63,0.12);
    }

    [data-testid="stChatInput"] textarea {
        color: #172b4d !important;
    }

    [data-testid="stExpander"] {
        background: #ffffff;
        border: 1px solid #d9e3ee;
        border-radius: 13px;
    }

    .empty-chat {
        background: linear-gradient(135deg, #ffffff, #f5f9fd);
        border: 1px dashed #bdcddd;
        border-radius: 17px;
        padding: 22px;
        margin: 1rem 0;
        text-align: center;
    }

    .empty-chat-title {
        color: #17395f;
        font-size: 1.05rem;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .empty-chat-text {
        color: #718096;
        font-size: 0.86rem;
    }

    .security-callout {
        background: #fff8e9;
        border: 1px solid #f1d69b;
        border-left: 5px solid #e4a72d;
        border-radius: 13px;
        color: #765317;
        padding: 17px 19px;
        line-height: 1.6;
        margin: 1rem 0;
    }

    .feature-card {
        background: #ffffff;
        border: 1px solid #d9e3ee;
        border-radius: 16px;
        padding: 19px;
        min-height: 145px;
        box-shadow: 0 5px 15px rgba(16,35,63,0.04);
    }

    .feature-title {
        color: #17395f;
        font-size: 1rem;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .feature-text {
        color: #64748b;
        font-size: 0.85rem;
        line-height: 1.55;
    }

    .footer-text {
        color: #8796a9;
        text-align: center;
        font-size: 0.75rem;
        padding: 22px 0 8px 0;
    }

    [data-testid="stForm"] {
        background: #ffffff;
        border: 1px solid #d9e3ee;
        border-radius: 16px;
        padding: 20px;
    }

    @media (max-width: 768px) {
        .hero-panel { padding: 23px; }
        .metric-card { min-height: 125px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================================
# SESSION STATE
# ==========================================================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = ""

if "complaints" not in st.session_state:
    st.session_state.complaints = []

if "bot" not in st.session_state:
    st.session_state.bot = None


# ==========================================================
# LOAD RAG PIPELINE
# ==========================================================
@st.cache_resource(show_spinner=False)
def load_banking_bot():
    return BankingRAGPipeline()


try:
    if st.session_state.bot is None:
        with st.spinner("Initializing SmartBank AI knowledge engine..."):
            st.session_state.bot = load_banking_bot()

    bot = st.session_state.bot
    bot_status = True
    initialization_error = ""
except Exception as error:
    bot = None
    bot_status = False
    initialization_error = str(error)


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================
with st.sidebar:
    st.markdown(
        '<div class="brand-mark">🏦 SmartBank AI</div>'
        '<p class="brand-subtitle">Intelligent Banking Support</p>',
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown("### WORKSPACE")

    selected_page = st.radio(
        "Select a section",
        [
            "💬 AI Chat Support",
            "🛡️ Fraud & Security",
            "📝 Complaint Registration",
            "ℹ️ About Project",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("### RESPONSE LANGUAGE")

    language = st.selectbox(
        "Choose your preferred language",
        ["English", "Telugu"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    if bot_status:
        st.success("● AI Assistant: Online")
    else:
        st.error("● AI Assistant: Offline")

    st.markdown(
        '<p class="sidebar-caption">Powered by Retrieval-Augmented Generation '
        '(RAG) + Groq LLM</p>',
        unsafe_allow_html=True,
    )

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = ""
        st.rerun()

    st.markdown("---")
    st.markdown(
        '<p class="sidebar-caption">Academic demonstration using fictional '
        'SmartBank documents. Do not enter confidential banking information.</p>',
        unsafe_allow_html=True,
    )


# ==========================================================
# ERROR STATE
# ==========================================================
if not bot_status:
    st.markdown(
        '<div class="page-eyebrow">SMARTBANK AI WORKSPACE</div>'
        '<h1 class="page-title">Banking Customer Support</h1>',
        unsafe_allow_html=True,
    )
    st.error(
        "The AI assistant could not be initialized. Check your API key, "
        "installed dependencies, and the terminal error."
    )
    st.code(initialization_error)
    st.stop()


# ==========================================================
# HELPER: PAGE HEADER
# ==========================================================
def page_header(eyebrow, title, subtitle):
    st.markdown(
        f"""
        <div class="page-eyebrow">{eyebrow}</div>
        <h1 class="page-title">{title}</h1>
        <p class="page-subtitle">{subtitle}</p>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# HELPER: CREDENTIAL-SHARING SAFETY CHECK
# ==========================================================
def contains_possible_secret(text):
    """Detect likely credential values, not ordinary questions about passwords."""
    patterns = [
        r"\b(?:otp|one[- ]time password)\s*(?:is|:|=)?\s*\d{4,8}\b",
        r"\b(?:upi pin|atm pin|pin)\s*(?:is|:|=)?\s*\d{4,6}\b",
        r"\b(?:cvv|cvc)\s*(?:is|:|=)?\s*\d{3,4}\b",
        r"\b(?:password)\s*(?:is|:|=)\s*\S+",
        r"\b(?:\d[ -]*?){13,19}\b",
    ]
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)


# ==========================================================
# AI CHAT SUPPORT DASHBOARD
# ==========================================================
if selected_page == "💬 AI Chat Support":
    page_header(
        "SMARTBANK AI / CUSTOMER EXPERIENCE",
        "Banking Customer Support",
        "A document-grounded assistant for everyday banking questions and security guidance.",
    )

    unique_documents = len({chunk["source"] for chunk in bot.chunks})
    total_chunks = len(bot.chunks)
    total_messages = len(st.session_state.messages)

    st.markdown(
        """
        <div class="hero-panel">
            <div class="hero-kicker">YOUR DIGITAL BANKING ASSISTANT</div>
            <h2>Welcome to SmartBank AI 👋</h2>
            <p>
                Get clear answers about accounts, cards, loans, transactions and
                digital banking. SmartBank AI searches its knowledge documents
                before preparing a response.
            </p>
            <span class="hero-pill">● RAG knowledge engine ready</span>
            <span class="hero-pill">🔒 Security-first guidance</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    metric_columns = st.columns(3)
    metrics = [
        ("📚", "Knowledge documents", unique_documents, "Banking reference files loaded"),
        ("🧠", "Indexed text chunks", total_chunks, "Searchable knowledge segments"),
        ("💬", "Conversation messages", total_messages, "Messages in this session"),
    ]

    for column, metric in zip(metric_columns, metrics):
        icon, label, value, note = metric
        with column:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-top">
                        <span class="metric-label">{label}</span>
                        <span class="metric-icon">{icon}</span>
                    </div>
                    <div class="metric-value">{value}</div>
                    <div class="metric-note">{note}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        '<div class="section-heading">💬 Chat with SmartBank AI</div>'
        '<p class="section-help">Choose a suggested question or type your own banking question below.</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-heading" style="font-size:1rem;margin-top:1rem;">Frequently asked questions</div>',
        unsafe_allow_html=True,
    )

    quick_questions = [
        "What should I do if my debit card is lost?",
        "How can I reset my internet banking password?",
        "What should I do if my UPI transaction fails?",
        "How can I report a suspicious banking transaction?",
    ]

    quick_columns = st.columns(2)
    for index, question in enumerate(quick_questions):
        with quick_columns[index % 2]:
            if st.button(
                question,
                key=f"quick_question_{index}",
                use_container_width=True,
            ):
                st.session_state.pending_question = question
                st.rerun()

    # Conversation history
    if not st.session_state.messages:
        st.markdown(
            """
            <div class="empty-chat">
                <div class="empty-chat-title">Your conversation starts here</div>
                <div class="empty-chat-text">
                    Ask a question about the sample banking policies. Answers are
                    generated using retrieved document context.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="section-heading" style="font-size:1rem;">Conversation</div>',
            unsafe_allow_html=True,
        )

    for message in st.session_state.messages:
        avatar = "🧑" if message["role"] == "user" else "🏦"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

            if message["role"] == "assistant":
                sources = message.get("sources", [])
                if sources:
                    with st.expander("📚 Sources used for this answer"):
                        for source in sources:
                            st.markdown(f"- `{source}`")

    # Streamlit anchors chat input at the bottom. Extra page padding above
    # keeps the final FAQ/message content from being hidden behind it.
    typed_question = st.chat_input("Ask SmartBank AI about a banking service...")

    question = typed_question or st.session_state.pending_question

    if question:
        st.session_state.pending_question = ""

        if contains_possible_secret(question):
            st.warning(
                "For your safety, this message appears to contain a possible "
                "banking credential or card number. It has not been sent to the "
                "AI or added to the conversation. Please remove the sensitive "
                "value and ask your question again."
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
                    "Searching the banking knowledge base and preparing your answer..."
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

                        if sources:
                            with st.expander("📚 Sources used for this answer"):
                                for source in sources:
                                    st.markdown(f"- `{source}`")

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

    st.markdown(
        '<p class="footer-text">SmartBank AI • Academic Project Demonstration • Generative AI + RAG</p>',
        unsafe_allow_html=True,
    )


# ==========================================================
# FRAUD & SECURITY CENTRE
# ==========================================================
elif selected_page == "🛡️ Fraud & Security":
    page_header(
        "PROTECT YOURSELF",
        "Fraud & Security Centre",
        "Practical awareness tips for safer digital and everyday banking.",
    )

    st.markdown(
        """
        <div class="security-callout">
            <b>⚠️ Security reminder</b><br>
            Never share your OTP, ATM PIN, UPI PIN, CVV, password or complete
            card details with anyone, including people claiming to be bank employees.
        </div>
        """,
        unsafe_allow_html=True,
    )

    security_topics = {
        "📱 UPI fraud": [
            "Never enter your UPI PIN to receive money.",
            "Verify the receiver before approving a payment.",
            "Do not scan unknown QR codes to receive money.",
            "Do not approve unexpected collect requests.",
        ],
        "🎣 Phishing messages": [
            "Avoid clicking suspicious banking links.",
            "Do not download unknown APK files.",
            "Check website addresses carefully.",
            "Use only verified banking applications.",
        ],
        "💳 Lost or stolen card": [
            "Contact the bank using a verified official channel.",
            "Request immediate card blocking.",
            "Ask about the replacement-card procedure.",
            "Monitor transactions for suspicious activity.",
        ],
        "📞 Fake customer support": [
            "Do not trust unverified customer-care numbers.",
            "Never install remote-access applications at a stranger's request.",
            "Never disclose banking credentials over a call.",
            "Use contact details from the bank's official website.",
        ],
    }

    topic_columns = st.columns(2)
    for index, (topic, tips) in enumerate(security_topics.items()):
        with topic_columns[index % 2]:
            with st.expander(topic, expanded=True):
                for tip in tips:
                    st.markdown(f"- {tip}")

    st.markdown(
        '<div class="section-heading">Report cyber financial fraud in India</div>',
        unsafe_allow_html=True,
    )
    left, right = st.columns(2)
    with left:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-title">☎️ National cyber-fraud helpline</div>
                <div class="metric-value">1930</div>
                <div class="feature-text">
                    Contact the national cyber-fraud helpline promptly if you
                    experience cyber financial fraud.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-title">🌐 Cyber Crime Reporting Portal</div>
                <div class="feature-text">
                    Use the official National Cyber Crime Reporting Portal to
                    report cybercrime.
                    <br><br>
                    <a href="https://cybercrime.gov.in/" target="_blank">
                        Open cybercrime.gov.in
                    </a>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.caption(
        "For urgent account or card issues, also contact your bank through a "
        "verified official channel."
    )


# ==========================================================
# COMPLAINT REGISTRATION (DEMO)
# ==========================================================
elif selected_page == "📝 Complaint Registration":
    page_header(
        "CUSTOMER CARE",
        "Complaint Registration",
        "Create and review a sample complaint record within this demo application.",
    )

    st.info(
        "Demo only: this form does not contact a real bank or submit an actual "
        "complaint. Do not enter account numbers, card numbers, OTPs, PINs, "
        "passwords, addresses or other sensitive personal information."
    )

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
                "banking information."
            ),
            max_chars=1000,
            height=140,
        )

        submitted = st.form_submit_button(
            "Register demo complaint",
            use_container_width=True,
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
                }
                st.session_state.complaints.append(complaint)
                st.success("Demo complaint registered successfully.")
                st.markdown(f"**Demo complaint ID:** `{complaint_id}`")
                st.markdown("**Status:** Received (Demo)")

    if st.session_state.complaints:
        st.markdown(
            '<div class="section-heading">Your demo complaints</div>',
            unsafe_allow_html=True,
        )
        for complaint in reversed(st.session_state.complaints):
            with st.expander(complaint["id"]):
                st.write("**Category:**", complaint["category"])
                st.write("**Description:**", complaint["description"])
                st.write("**Status:**", complaint["status"])

        st.caption(
            "Demo complaint records are kept only in the current Streamlit session "
            "and are not stored in a permanent database."
        )


# ==========================================================
# ABOUT PROJECT
# ==========================================================
elif selected_page == "ℹ️ About Project":
    page_header(
        "PROJECT OVERVIEW",
        "About SmartBank AI",
        "An academic demonstration of Generative AI and Retrieval-Augmented Generation for banking support.",
    )

    st.markdown(
        """
        <div class="hero-panel">
            <div class="hero-kicker">GENERATIVE AI + RETRIEVAL-AUGMENTED GENERATION</div>
            <h2>Answers grounded in banking documents</h2>
            <p>
                SmartBank AI retrieves relevant passages from sample banking
                documents and provides them as context to a Large Language Model
                to generate a response.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-heading">Technology stack</div>',
        unsafe_allow_html=True,
    )

    technologies = [
        ("🐍 Python", "Core programming language"),
        ("🖥️ Streamlit", "Interactive web application"),
        ("⚡ Groq API", "Large Language Model inference"),
        ("🔎 Sentence Transformers", "Convert text into semantic embeddings"),
        ("🧭 FAISS", "Vector similarity search and retrieval"),
        ("📚 RAG", "Document-grounded question answering"),
    ]

    tech_columns = st.columns(3)
    for index, (technology, purpose) in enumerate(technologies):
        with tech_columns[index % 3]:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-title">{technology}</div>
                    <div class="feature-text">{purpose}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        '<div class="section-heading">System workflow</div>',
        unsafe_allow_html=True,
    )
    st.code(
        "Customer question\n"
        "       ↓\n"
        "Text embedding\n"
        "       ↓\n"
        "FAISS similarity search\n"
        "       ↓\n"
        "Relevant banking document chunks\n"
        "       ↓\n"
        "Groq LLM with retrieved context\n"
        "       ↓\n"
        "AI-generated response with source filenames",
        language="text",
    )

    st.markdown(
        '<div class="section-heading">Project scope</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        - Informational banking support using sample documents.
        - Retrieval of relevant banking policy content.
        - Context-aware responses from a Large Language Model.
        - English and Telugu response options.
        - Fraud awareness and security guidance.
        - Demonstration complaint registration.
        """
    )

    st.warning(
        "SmartBank is fictional. This project does not connect to real bank "
        "accounts, perform financial transactions, or submit actual banking "
        "complaints. The sample documents are not official bank policies."
    )