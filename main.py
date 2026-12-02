import os
import sys

from transcriber import transcribe
from summarizer import summarize, get_keywords, generate_questions
from exporter import save_txt, save_pdf


def process_lecture(audio_path, model_size="base", num_sentences=5):
    text, segments = transcribe(audio_path, model_size)
    return {
        "transcript": text,
        "summary": summarize(text, num_sentences),
        "keywords": get_keywords(text),
        "questions": generate_questions(text),
        "word_count": len(text.split()),
        "duration": segments[-1]["end"] if segments else 0,
    }


if __name__ == "__main__":
    audio = sys.argv[1] if len(sys.argv) > 1 else "lecture.mp3"
    print("Processing", audio, "...")

    result = process_lecture(audio)

    name = os.path.splitext(os.path.basename(audio))[0]
    txt_path = save_txt(result, f"output/{name}_report.txt")
    pdf_path = save_pdf(result, f"output/{name}_report.pdf")

    print("\nSUMMARY:")
    for point in result["summary"]:
        print("-", point)
    print("\nKEYWORDS:", ", ".join(result["keywords"]))
    print("\nSaved:", txt_path, "and", pdf_path)