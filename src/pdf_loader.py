import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract text from a medical report PDF using PyMuPDF.
    Robust for scanned and mixed PDFs.
    """
    doc = fitz.open(pdf_path)
    text_blocks = []

    for page in doc:
        text = page.get_text("text")
        if text:
            text_blocks.append(text)

    doc.close()
    return "\n".join(text_blocks)
