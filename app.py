import streamlit as st
import tempfile

from src.pdf_loader import extract_text_from_pdf
from src.chunking import chunk_text
from src.embeddings import create_faiss_index
from src.retrieval import retrieve_relevant_chunks
from src.rag import generate_explanation, generate_explanation_no_rag
from src.evaluation import readability_score

from src.post_processing import (
    build_findings,
    extract_key_alerts,
    generate_next_steps,
    coverage_score
)
from src.visuals import render_lab_chart
from src.history import save_history, load_history
from src.exporter import export_text


# -------------------------
# Streamlit Page Config
# -------------------------
st.set_page_config(
    page_title="Medical Report Explainer",
    layout="wide"
)

st.title("Medical Report Explainer")
st.caption("Educational use only. Not medical advice.")

# -------------------------
# File Upload
# -------------------------
uploaded_file = st.file_uploader(
    "Upload a medical report PDF",
    type=["pdf"]
)

mode = st.radio(
    "Choose explanation mode",
    ["RAG (Grounded & Recommended)", "No RAG (Baseline)"]
)

# -------------------------
# Main Processing
# -------------------------
if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        pdf_path = tmp.name

    text = extract_text_from_pdf(pdf_path)

    if not text.strip():
        st.error("Could not extract text from the uploaded PDF.")
        st.stop()

    if st.button("Generate Explanation"):
        with st.spinner("Analyzing report..."):
            # -------- Explanation Generation --------
            if mode.startswith("No RAG"):
                explanation = generate_explanation_no_rag(text)
            else:
                chunks = chunk_text(text)
                index, _ = create_faiss_index(chunks)
                relevant_chunks = retrieve_relevant_chunks(
                    "Explain key findings", chunks, index
                )
                context = "\n".join(relevant_chunks)
                explanation = generate_explanation(context)

        # -------- Display Explanation --------
        st.subheader("AI Explanation")
        st.write(explanation)

        # -------- Readability --------
        st.subheader("Readability")
        st.metric(
            "Flesch Reading Ease Score",
            round(readability_score(explanation), 2)
        )

        # -------- Mock Parsed Lab Data --------
        # (Interview-safe: rule-based, replaceable by parser)
        lab_results = [
            {"test": "Hemoglobin", "value": 10.2, "ref_low": 13.0, "ref_high": 17.0},
            {"test": "White Blood Cells", "value": 7200, "ref_low": 4000, "ref_high": 11000},
            {"test": "Platelets", "value": 180000, "ref_low": 150000, "ref_high": 450000},
        ]

        findings = build_findings(lab_results)
        alerts = extract_key_alerts(findings)
        next_steps = generate_next_steps(alerts)

        # -------- Status Overview --------
        st.subheader("Status Overview")
        st.table(findings)

        # -------- Key Alerts --------
        if alerts:
            st.error("Key Findings to Discuss with Doctor")
            for alert in alerts:
                st.write("•", alert)

        # -------- Next Steps --------
        st.subheader("Next Steps")
        for step in next_steps:
            st.write("-", step)

        # -------- Visualization --------
        st.subheader("Visual Comparison")
        render_lab_chart(findings)

        # -------- Transparency --------
        st.caption(coverage_score(len(findings)))

        # -------- History --------
        save_history(explanation)

        with st.expander("Report History"):
            history = load_history()
            for h in history[::-1]:
                st.write(f"{h['timestamp']}: {h['summary']}")

        # -------- Export --------
        if st.button("Export Explanation as Text"):
            filename = export_text(explanation)
            st.success(f"Explanation saved as {filename}")
