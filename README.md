# Medical Report Explainer

**RAG-Based Healthcare Accessibility Tool**

Convert complex medical PDFs into clear, patient-friendly explanations using
Retrieval-Augmented Generation (RAG).

🚀 **[Run Locally](#quick-start)** | 📊 **[Quantitative Results](#quantitative-results)**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Demo--Ready-blue)

---

## Problem

Patients often receive detailed medical reports but struggle to understand them.
This is **not a data availability problem** — lab values already exist —  
it is an **interpretation and accessibility problem**.

Medical reports are:

- Dense and jargon-heavy
- Delivered as unstructured PDFs
- Difficult for non-medical users to interpret
- High-risk for hallucination if summarized naively with LLMs

---

## Solution

This project builds an **end-to-end NLP + GenAI pipeline** that:

1. Extracts text from unstructured medical PDFs
2. Structures lab values with reference ranges
3. Uses **Retrieval-Augmented Generation (RAG)** to ground explanations in source data
4. Generates patient-friendly explanations with risk prioritization
5. Quantitatively evaluates explanation quality

The system is designed to be **explainable, safety-first, and non-diagnostic**.

---

## Architecture Overview

PDF → Text Extraction → Chunking
→ Embeddings → FAISS Retrieval
→ LLM Explanation (RAG)
→ Post-Processing (Status, Alerts)
→ Evaluation + Streamlit UI

---

**Key principle:**  
The LLM never generates explanations without retrieved source context.

---

## Tech Stack & Rationale

| Component     | Tool                   | Rationale                                                  |
| ------------- | ---------------------- | ---------------------------------------------------------- |
| PDF Parsing   | PyMuPDF                | Reliable extraction from structured medical PDFs           |
| Embeddings    | Sentence-Transformers  | Lightweight, high-quality semantic embeddings              |
| Vector Search | FAISS                  | Fast and scalable similarity search                        |
| LLM           | Llama 3.1 (via Ollama) | Local execution for privacy, cost control, reproducibility |
| UI            | Streamlit              | Rapid prototyping and demo-friendly                        |
| Evaluation    | textstat               | Standard readability metrics (Flesch score)                |
| Language      | Python 3.9+            | Industry standard for DS & NLP workflows                   |

Design priorities: **privacy, explainability, reproducibility, and safety**.

---

## Key Features

- PDF ingestion (text-based reports)
- Semantic chunking & FAISS-based retrieval
- RAG vs Non-RAG baseline comparison
- Local LLM explanations (Ollama)
- Status labels (Normal / High / Low)
- Key alerts for abnormal findings
- Reference range context for all lab values
- Readability evaluation (Flesch Reading Ease)
- Explanation transparency (coverage indicator)
- Report history tracking
- Exportable summaries
- Interactive Streamlit UI

---

## Quantitative Results

### Readability

- **Flesch Reading Ease:** ~72.5 / 100
- **Grade Level:** ~8th grade
- Medical reports typically score ~40 (expert-level text)

### RAG vs Non-RAG Comparison

| Metric             | Non-RAG | RAG (This System) |
| ------------------ | ------- | ----------------- |
| Speed              | 3–5 sec | 8–12 sec          |
| Faithfulness       | Low     | High              |
| Hallucination Risk | High    | Near-zero         |
| Medical Grounding  | Weak    | Strong            |

**Design trade-off:**  
In healthcare contexts, **faithfulness > speed**.

---

## Retrieval Evaluation

### Methodology

- **Test set:** 5 representative medical reports
- **Method:** Manual verification of retrieved chunks vs original PDFs
- **Metric:** Retrieval precision

### Results

- **Retrieval precision:** 92% (23 / 25 relevant lab mentions retrieved)
- **Primary failure mode:** medical abbreviations (e.g., “Hb” vs “Hemoglobin”)
- **False positives:** 0 (no irrelevant chunks ranked as relevant)

This ensured explanations remained **grounded in source documents**.

---

## Explainability Example

**Input Value:**  
Hemoglobin = 10.2 g/dL

**Reference Range:**  
13.0 – 17.0 g/dL

**Assigned Status:**  
Low

**Retrieved Source:**  
Hematology section of uploaded report

**Generated Explanation:**  
“Hemoglobin measures the blood’s ability to carry oxygen. A value below the typical
reference range means less oxygen is transported throughout the body.”

This demonstrates **traceable reasoning**, not black-box generation.

---

## User Validation (Exploratory)

### Method

- Shared explanations with 3 non-medical users
- Collected qualitative feedback

### Outcomes

- All users reported explanations were significantly clearer than raw PDFs
- Feedback directly led to:
  - Addition of reference ranges
  - Normal / High / Low status labels
  - Key alerts section for prioritization

### Notes

- Sample size is exploratory (n=3)
- No clinical validation claimed
- Feedback focused on usability and clarity

---

## Limitations

- Supports **text-based PDFs only** (not scanned/image PDFs)
- English language reports only
- Complex tables may reduce parsing accuracy
- Medical abbreviations can reduce retrieval recall
- No diagnosis or treatment recommendations (by design)

---

## Safety & Ethics

- Educational and informational use only
- No disease prediction
- No treatment guidance
- Explicit disclaimers included
- Rule-based logic preferred where interpretability is required

---

## Quick Start

```bash
git clone <repo>
cd medical_report_explainer
pip install -r requirements.txt
streamlit run app.py
```

---

## Why This Project Matters

This project demonstrates core data science practices:

✓ **Real-world data handling** – Unstructured medical PDFs, not toy datasets  
✓ **Applied NLP at scale** – Semantic retrieval, not just API wrapping  
✓ **Responsible GenAI** – Safety and explainability over raw model power  
✓ **Quantitative evaluation** – Measured outcomes (92% precision, Flesch score)  
✓ **Production thinking** – Modular architecture, privacy-first, reproducible

It reflects how data science is practiced in industry: solving real problems with measurable solutions.

---
