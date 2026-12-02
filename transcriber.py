import whisper

_model = None  # loaded once, reused after that


def load_model(size="base"):
    global _model
    if _model is None:
        print(f"Loading Whisper model '{size}'...")
        _model = whisper.load_model(size)
    return _model


def transcribe(audio_path, model_size="base"):
    """Returns (full_text, segments). Each segment has start, end, text."""
    model = load_model(model_size)
    result = model.transcribe(audio_path, fp16=False)
    return result["text"].strip(), result["segments"]


if __name__ == "__main__":
    text, segs = transcribe("Recording.m4a")
    print(text[:500])
    print("Segments:", len(segs))