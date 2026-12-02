import os
from fpdf import FPDF


def format_duration(seconds):
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes} min {secs} sec"


def build_report(result):
    """Plain-text version of the report (used for TXT and the GUI)."""
    lines = ["LECTURE SUMMARY REPORT", "=" * 40]
    lines.append(f"Duration   : {format_duration(result['duration'])}")
    lines.append(f"Word count : {result['word_count']}")
    lines.append("\nSUMMARY")
    lines.append("-" * 40)
    for point in result["summary"]:
        lines.append(f"- {point}")
    lines.append("\nKEYWORDS")
    lines.append("-" * 40)
    lines.append(", ".join(result["keywords"]))
    lines.append("\nLIKELY EXAM QUESTIONS")
    lines.append("-" * 40)
    for i, q in enumerate(result["questions"], 1):
        lines.append(f"{i}. {q}")
    lines.append("\nFULL TRANSCRIPT")
    lines.append("-" * 40)
    lines.append(result["transcript"])
    return "\n".join(lines)


def save_txt(result, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_report(result))
    return path


def _clean(text):
    # default PDF font supports only latin-1 characters
    return text.encode("latin-1", "replace").decode("latin-1")


def save_pdf(result, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    def heading(text):
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 11)

    def paragraph(text):
        pdf.multi_cell(0, 7, _clean(text), new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "Lecture Summary Report", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    paragraph(f"Duration: {format_duration(result['duration'])}   |   "
              f"Words: {result['word_count']}")
    pdf.ln(3)

    heading("Summary")
    for point in result["summary"]:
        paragraph(f"- {point}")
    pdf.ln(3)

    heading("Keywords")
    paragraph(", ".join(result["keywords"]))
    pdf.ln(3)

    heading("Likely Exam Questions")
    for i, q in enumerate(result["questions"], 1):
        paragraph(f"{i}. {q}")
    pdf.ln(3)

    heading("Full Transcript")
    paragraph(result["transcript"])

    pdf.output(path)
    return path