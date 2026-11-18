
import streamlit as st
import html
import time

from app.decision_policy import DecisionPolicy


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="LegalAI — Intelligent Legal Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], [data-testid="stApp"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 75% 0%, #1b1b42 0%, transparent 40%),
        #0b1020;
    color: #e9ecf5;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

[data-testid="stSidebar"] {
    background: #101629;
    border-right: 1px solid #26304a;
}

[data-testid="stSidebar"] * {
    color: #dfe5f4;
}

h1, h2, h3 {
    letter-spacing: -0.04em;
}

.brand {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 8px 0 18px;
}

.brand-icon {
    background: linear-gradient(135deg, #6366f1, #a855f7);
    padding: 13px;
    border-radius: 16px;
    font-size: 26px;
}

.brand-title {
    font-size: 25px;
    font-weight: 800;
    color: #ffffff;
}

.brand-subtitle {
    color: #94a3b8;
    font-size: 12px;
}

.hero {
    text-align: center;
    padding: 65px 12px 28px;
}

.hero-icon {
    font-size: 48px;
    margin-bottom: 14px;
}

.hero h1 {
    font-size: clamp(32px, 5vw, 49px);
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 12px;
}

.hero p {
    color: #a6b2cc;
    font-size: 16px;
    line-height: 1.8;
}

.gradient-text {
    background: linear-gradient(90deg, #a5b4fc, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.status-pill {
    display: inline-block;
    border: 1px solid #244a43;
    background: #102d2a;
    color: #6ee7b7;
    border-radius: 30px;
    padding: 6px 13px;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 18px;
}

.section-label {
    color: #94a3b8;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin: 12px 0;
}

.result-header {
    padding: 15px 18px;
    background: #171e35;
    border: 1px solid #2b3552;
    border-radius: 14px;
    margin: 12px 0;
}

.result-header strong {
    color: #ffffff;
}

.verified {
    color: #6ee7b7;
}

.rejected {
    color: #fca5a5;
}

.small-muted {
    color: #94a3b8;
    font-size: 13px;
}

[data-testid="stChatMessage"] {
    background: #151c30;
    border: 1px solid #293450;
    border-radius: 18px;
    padding: 14px;
    margin-bottom: 14px;
}

[data-testid="stChatInput"] {
    border-radius: 18px;
}

.stButton > button {
    border-radius: 12px;
    border: 1px solid #343f60;
    background: #171f36;
    color: #e7eafd;
    min-height: 48px;
    font-weight: 500;
    transition: all .2s ease;
}

.stButton > button:hover {
    border-color: #818cf8;
    background: #242b4d;
    color: #ffffff;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    border: none;
    color: #ffffff;
}

[data-testid="stExpander"] {
    background: #11182b;
    border: 1px solid #2b3552;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD BACKEND ONCE
# --------------------------------------------------

@st.cache_resource
def load_agent():
    return DecisionPolicy()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">⚖️</div>
        <div>
            <div class="brand-title">LegalAI</div>
            <div class="brand-subtitle">INTELLIGENT LEGAL ASSISTANT</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    if st.button("＋ New Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.markdown(
        '<div class="section-label">Your Workspace</div>',
        unsafe_allow_html=True
    )

    st.caption("📚 Information Technology Act, 2000")
    st.caption("🔎 Hybrid Semantic Search")
    st.caption("🛡️ AI Claim Verification")

    st.divider()

    st.markdown(
        '<div class="section-label">System Pipeline</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    **01** · BM25 + Dense Retrieval

    **02** · Cross-Encoder Reranking

    **03** · Evidence Packaging

    **04** · Dual Candidate Generation

    **05** · Candidate Selection

    **06** · Claim Verification
    """)

    st.divider()

    st.caption(
        "Academic research prototype. Responses are based "
        "on the supplied document and are not legal advice."
    )


# --------------------------------------------------
# RESPONSE RENDERING
# --------------------------------------------------

def show_response(result):

    decision = result.get("decision", "UNKNOWN")
    verification = result.get(
        "verification_status", "UNKNOWN"
    )

    answer = result.get("final_answer") or (
        "No verified answer is available."
    )

    if decision == "ACCEPT" and verification == "SUPPORTED":
        st.markdown("""
        <div class="result-header">
            <strong>🛡️ Verification Complete</strong>
            <span class="verified"> · SUPPORTED</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(answer)

    elif decision == "REVIEW":
        st.warning(
            "This answer requires further verification. "
            "No unverified legal answer is displayed."
        )

    else:
        st.markdown(f"""
        <div class="result-header">
            <strong>⚠️ Unable to Verify</strong>
            <span class="rejected"> · {html.escape(verification)}</span>
        </div>
        """, unsafe_allow_html=True)

        st.info(answer)

    evidence = result.get("evidence") or []
    claims = result.get("claims") or []

    if evidence:
        with st.expander(
            f"📚 Legal Sources ({len(evidence)})"
        ):
            for item in evidence:

                section = item.get("section_number", "?")
                title = item.get("section_title", "")
                evidence_id = item.get("evidence_id", "?")

                st.markdown(
                    f"**[{evidence_id}] Section {section}: {title}**"
                )

                st.caption(
                    f"Page: {item.get('page_start', 'N/A')}"
                )

                st.write(item.get("text", ""))
                st.divider()

    if claims:
        with st.expander(
            f"🛡️ Claim Verification ({len(claims)} claims)"
        ):
            for claim in claims:

                status = claim.get("status", "UNKNOWN")

                if status == "SUPPORTED":
                    st.success(
                        f"✓ {claim.get('claim', '')}"
                    )
                else:
                    st.error(
                        f"{status}: {claim.get('claim', '')}"
                    )

                st.caption(claim.get("reason", ""))


# --------------------------------------------------
# HERO / EMPTY STATE
# --------------------------------------------------

if not st.session_state.messages:

    st.markdown("""
    <div class="hero">
        <div class="status-pill">● AI LEGAL RESEARCH PROTOTYPE</div>
        <div class="hero-icon">⚖️</div>
        <h1>Your Legal Research,<br>
            <span class="gradient-text">Powered by Intelligence.</span>
        </h1>
        <p>
            Explore Indian cyber law with evidence-grounded AI.<br>
            Ask questions, discover legal sections, and get
            self-verified answers.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">Explore Legal Topics</div>',
        unsafe_allow_html=True
    )

    examples = [
        (
            "🔐 Identity Theft",
            "What is the punishment for identity theft?"
        ),
        (
            "✍️ Electronic Signatures",
            "What is an electronic signature?"
        ),
        (
            "🛡️ Cyber Terrorism",
            "What is the punishment for cyber terrorism?"
        ),
        (
            "📄 Digital Authentication",
            "How can electronic records be authenticated?"
        ),
    ]

    col1, col2 = st.columns(2)

    for index, (label, question) in enumerate(examples):

        column = col1 if index % 2 == 0 else col2

        with column:
            if st.button(
                label,
                key=f"example_{index}",
                use_container_width=True
            ):
                st.session_state.pending_question = question
                st.rerun()


# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="⚖️" if message["role"] == "assistant" else "👤"
    ):

        if message["role"] == "user":
            st.markdown(message["content"])

        else:
            if "result" in message:
                show_response(message["result"])
            else:
                st.error(message["content"])


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

user_input = st.chat_input(
    "Ask anything about the Information Technology Act..."
)

question = None

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

elif user_input:
    question = user_input


# --------------------------------------------------
# PROCESS NEW QUESTION
# --------------------------------------------------

if question and question.strip():

    question = question.strip()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="⚖️"):

        try:
            start = time.perf_counter()

            with st.spinner(
                "Searching legal evidence and verifying claims..."
            ):
                agent = load_agent()
                result = agent.decide(question)

            elapsed = time.perf_counter() - start

            show_response(result)

            st.caption(
                f"Completed in {elapsed:.2f} seconds · "
                "Evidence-grounded AI"
            )

            st.session_state.messages.append({
                "role": "assistant",
                "result": result,
                "elapsed": elapsed
            })

        except Exception as error:

            st.error(
                "An unexpected error occurred while processing "
                "your question."
            )

            st.caption(str(error))

            st.session_state.messages.append({
                "role": "assistant",
                "content": "Unable to process this question."
            })
