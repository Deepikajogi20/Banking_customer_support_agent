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


# ==========================================================
# GLOBAL FOOTER
# ==========================================================