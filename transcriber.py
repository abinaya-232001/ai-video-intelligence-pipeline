import whisper

_model_cache = {}


def load_model(model_size: str):
    if model_size not in _model_cache:
        _model_cache[model_size] = whisper.load_model(model_size)
    return _model_cache[model_size]


def transcribe_audio(audio_path: str, model_size: str = "base") -> dict:
    """
    Returns:
      {
        "language": "en",
        "full_text": "...",
        "segments": [{"start": 0.0, "end": 4.2, "text": "..."}, ...]
      }
    """
    model = load_model(model_size)
    result = model.transcribe(audio_path, verbose=False)

    segments = [
        {"start": round(seg["start"], 2), "end": round(seg["end"], 2), "text": seg["text"].strip()}
        for seg in result["segments"]
    ]

    return {
        "language": result.get("language", "unknown"),
        "full_text": result["text"].strip(),
        "segments": segments,
    }