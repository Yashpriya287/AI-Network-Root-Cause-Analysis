import streamlit as st
from graph import graph

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Network Root Cause Analysis",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.metric-box{
    background:#262730;
    padding:18px;
    border-radius:12px;
    border:1px solid #444;
    text-align:center;
}

.report-box{
    background:#0f1117;
    padding:25px;
    border-radius:10px;
    border:1px solid #333;
}

.title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#4FC3F7;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Header
# --------------------------------------------------

st.markdown(
    "<div class='title'>🛡️ AI Network Root Cause Analysis</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Powered by XGBoost • SHAP • LangGraph • Groq LLM</div>",
    unsafe_allow_html=True
)

st.write("")
st.write("")

# --------------------------------------------------
# User Input
# --------------------------------------------------

st.subheader("🔍 Select Network Sample")

sample_index = st.number_input(
    "Sample Index",
    min_value=0,
    max_value=1000,
    value=0,
    step=1
)

analyze = st.button(
    "🚀 Analyze Network Traffic",
    use_container_width=True
)

# --------------------------------------------------
# Run Analysis
# --------------------------------------------------

if analyze:

    with st.spinner("Analyzing Network Traffic..."):

        result = graph.invoke(
            {
                "sample_index": sample_index
            }
        )

    st.success("Analysis Completed Successfully!")

    st.divider()

    # --------------------------------------------------
    # Metrics
    # --------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            label="🛡️ Predicted Attack",
            value=result["attack_name"]
        )

    with col2:

        st.metric(
            label="📊 Confidence",
            value=f"{result['confidence']:.2f}%"
        )

    st.divider()

    # --------------------------------------------------
    # Features
    # --------------------------------------------------

    st.subheader("📈 Top Contributing Features")

    st.dataframe(
        result["top_features"],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # --------------------------------------------------
    # Report
    # --------------------------------------------------

    st.subheader("🤖 AI Cybersecurity Report")

    st.markdown(result["report"])

    st.divider()

    # --------------------------------------------------
    # Download
    # --------------------------------------------------

    st.download_button(
        "📥 Download Report",
        result["report"],
        file_name="network_security_report.md",
        mime="text/markdown"
    )