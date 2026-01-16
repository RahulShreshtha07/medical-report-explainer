import subprocess


def generate_explanation(context: str) -> str:
    """
    RAG-based explanation.
    Uses ONLY retrieved context.
    Educational use only. Not medical advice.
    """
    prompt = f"""
You are a medical report explainer.

Rules:
- Explain in simple, patient-friendly language
- Do NOT provide diagnosis or treatment advice
- Do NOT add information not present in the context
- Keep tone calm and educational

Context:
{context}

Explanation:
"""

    process = subprocess.Popen(
        ["ollama", "run", "llama3.1:8b"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8"
    )

    output, _ = process.communicate(prompt)
    return output.strip()


def generate_explanation_no_rag(text: str) -> str:
    """
    NON-RAG baseline explanation.
    Uses full document text (may hallucinate).
    Educational use only. Not medical advice.
    """
    prompt = f"""
You are a medical report explainer.

Explain the following medical report in simple language.
Do NOT provide diagnosis or treatment advice.
Do NOT add information not present in the text.

Medical Report:
{text}

Explanation:
"""

    process = subprocess.Popen(
        ["ollama", "run", "llama3.1:8b"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8"
    )

    output, _ = process.communicate(prompt)
    return output.strip()
