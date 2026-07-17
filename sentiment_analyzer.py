from transformers import pipeline
from config import SENTIMENT_MODEL

_sentiment_pipeline = None


def get_pipeline():
    global _sentiment_pipeline
    if _sentiment_pipeline is None:
        _sentiment_pipeline = pipeline("sentiment-analysis", model=SENTIMENT_MODEL)
    return _sentiment_pipeline


def analyze_segments(segments: list) -> list:
    """Adds a sentiment label + confidence score to each transcript segment."""
    clf = get_pipeline()
    enriched = []

    for seg in segments:
        text = seg["text"]
        if not text:
            sentiment = {"label": "NEUTRAL", "score": 0.0}
        else:
            result = clf(text[:512])[0]  # truncate — model has a 512-token limit
            sentiment = {"label": result["label"], "score": round(result["score"], 3)}

        enriched.append({**seg, "sentiment": sentiment})

    return enriched


def aggregate_sentiment(enriched_segments: list) -> dict:
    """Rolls segment-level sentiment into an overall video sentiment summary."""
    if not enriched_segments:
        return {"overall": "NEUTRAL", "positive_pct": 0, "negative_pct": 0, "total_segments": 0}

    total = len(enriched_segments)
    positive = sum(1 for s in enriched_segments if s["sentiment"]["label"] == "POSITIVE")
    negative = total - positive

    return {
        "overall": "POSITIVE" if positive >= negative else "NEGATIVE",
        "positive_pct": round(positive / total * 100, 1),
        "negative_pct": round(negative / total * 100, 1),
        "total_segments": total,
    }