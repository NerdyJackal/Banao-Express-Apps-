
import streamlit as st
from yap_engine import interpret

st.set_page_config(
    page_title="YapTranslator | Decode the Fine Print",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #30205A55, transparent 38%),
        radial-gradient(ellipse at 90% 15%, #164E6350, transparent 35%),
        #080D19;
    color: #F1F5F9;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

[data-testid="stSidebar"] {
    background: #0D1526;
    border-right: 1px solid #273650;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
}

.hero {
    padding: 32px;
    border: 1px solid #394568;
    border-radius: 22px;
    background: linear-gradient(125deg, #1B2340, #142D42 65%, #242044);
    margin: 15px 0 28px 0;
    animation: enter .6s ease-out;
    overflow: hidden;
}

.eyebrow {
    color: #C4B5FD;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero h1 {
    color: white;
    font-size: clamp(32px, 5vw, 48px);
    margin: 12px 0;
}

.hero p {
    color: #C1CBE0;
    font-size: 15px;
}

.panel {
    background: linear-gradient(145deg, #141F34, #10192B);
    border: 1px solid #273650;
    border-radius: 16px;
    padding: 20px;
    margin: 10px 0;
    animation: enter .5s ease-out;
}

.stTextArea textarea {
    background: #111B2D !important;
    color: white !important;
    border: 1px solid #34445F !important;
    border-radius: 12px !important;
}

.stButton > button {
    background: linear-gradient(110deg, #8B5CF6, #6366F1);
    color: white;
    border: 0;
    border-radius: 11px;
    padding: 11px 17px;
    font-weight: 700;
    transition: .2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 7px 25px #8B5CF655;
    color: white;
}

.result-card {
    background: #141F34;
    border: 1px solid #273650;
    border-radius: 15px;
    padding: 20px;
    margin: 12px 0;
}

.bottom-line {
    border-left: 4px solid #A78BFA;
}

.red-flag {
    border-left: 4px solid #FB7185;
}

.action {
    border-left: 4px solid #34D399;
}

.evidence {
    border-left: 4px solid #67E8F9;
}

.tag {
    color: #C4B5FD;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

@keyframes enter {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

hr {
    border-color: #273650;
}

@media(max-width:640px) {
    .block-container {
        padding: 1rem 1rem 3rem;
    }
    .hero {
        padding: 22px;
    }
}
</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "source_text" not in st.session_state:
    st.session_state.source_text = ""


# SIDEBAR
with st.sidebar:
    st.markdown("## 📄 YAPTRANSLATOR")
    st.caption("DOCUMENT DECODER")
    st.divider()

    st.markdown("### What we decode")
    st.markdown("""
    - Legal notices
    - Institutional policies
    - Government forms
    - Official letters
    - Terms and conditions
    """)

    st.divider()

    if st.button("↻ Clear workspace", use_container_width=True):
        st.session_state.analysis = None
        st.session_state.source_text = ""
        st.rerun()

    st.caption("POWERED BY GEMINI AI")


# HERO
st.markdown("""
<div class="hero">
    <div class="eyebrow">THE END OF CONFUSING PAPERWORK</div>
    <h1>Translating<br>bureaucratic mess.</h1>
    <p>Big words. Complicated clauses. Endless paperwork.<br>
    Paste it here. Get the actual meaning and what to do next.</p>
</div>
""", unsafe_allow_html=True)


# INPUT
st.markdown("### 📑 Decode your document")
st.caption("Paste the text from your document below.")

source = st.text_area(
    "DOCUMENT TEXT",
    height=260,
    placeholder="Paste your legal notice, official letter, policy or bureaucratic document here..."
)

st.caption("Your text is processed by Gemini AI to produce an explanatory summary.")

if st.button(
    "✦ Decode this document",
    type="primary",
    use_container_width=True
):
    if not source.strip():
        st.warning("Paste some document text first.")
    else:
        try:
            with st.spinner("Gemini is decoding the bureaucratic language..."):
                data = interpret(source)

            st.session_state.analysis = data
            st.session_state.source_text = source

            st.success("Document successfully analysed.")

        except Exception as e:
            st.error(f"Analysis failed: {e}")


# RESULTS
data = st.session_state.analysis

if data:
    st.markdown("---")
    st.markdown("## Your document, decoded.")
    st.caption("Here's what the original document actually communicates.")

    # BOTTOM LINE
    st.markdown("""
    <div class="result-card bottom-line">
        <div class="tag">01 / THE BOTTOM LINE</div>
        <h3>What does this mean?</h3>
    """, unsafe_allow_html=True)

    st.write(data.get("bottom_line", "No summary available."))

    st.markdown("</div>", unsafe_allow_html=True)

    # RED FLAGS AND ACTIONS
    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="result-card red-flag">
            <div class="tag">02 / RED FLAGS</div>
            <h3>⚠️ Things to watch</h3>
        </div>
        """, unsafe_allow_html=True)

        flags = data.get("red_flags", [])

        if flags:
            for flag in flags:
                st.warning(flag)
        else:
            st.info("No specific red flags identified in the text.")

    with right:
        st.markdown("""
        <div class="result-card action">
            <div class="tag">03 / ACTION CHECKLIST</div>
            <h3>✓ What to do next</h3>
        </div>
        """, unsafe_allow_html=True)

        actions = data.get("action_checklist", [])

        if actions:
            for i, action in enumerate(actions):
                st.checkbox(action, key=f"action_{i}")
        else:
            st.info("No specific actions identified.")

    # EVIDENCE
    st.markdown("---")
    st.markdown("### 🔎 Supporting evidence")
    st.caption("See which parts of the original document support the analysis.")

    evidence = data.get("evidence", [])

    if evidence:
        for i, item in enumerate(evidence):
            with st.expander(item.get("claim", f"Evidence {i+1}")):
                st.markdown("**Original excerpt**")
                st.info(item.get("excerpt", ""))

                st.markdown("**What it means**")
                st.write(item.get("interpretation", ""))
    else:
        st.info("No supporting excerpts were returned.")

    # UNCERTAINTIES
    st.markdown("---")
    st.markdown("### ❔ What remains unclear")

    uncertainties = data.get("uncertainties", [])

    if uncertainties:
        for item in uncertainties:
            st.info(item)
    else:
        st.success("No additional uncertainties identified by the analysis.")

    # DISCLAIMER
    st.markdown("---")

    st.caption(
        "IMPORTANT: YapTranslator is an AI-powered explanatory tool, "
        "not a lawyer or legal authority. AI can misunderstand documents. "
        "Verify deadlines, obligations and legal consequences with the "
        "issuing authority or a qualified professional."
    )


# FOOTER
st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#64748B;font-size:11px'>"
    "YAPTRANSLATOR · LESS CONFUSION. CLEARER ACTION."
    "</p>",
    unsafe_allow_html=True
)
