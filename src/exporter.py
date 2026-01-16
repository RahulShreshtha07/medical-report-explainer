def export_text(text: str, filename="explanation.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    return filename
