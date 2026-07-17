import re
from collections import Counter

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are", "was", "were", "in", "on",
    "at", "to", "for", "of", "with", "this", "that", "it", "i", "you", "we", "they",
    "he", "she", "be", "have", "has", "had", "not", "so", "as", "by", "from", "if",
    "just", "like", "about", "there", "what", "which", "who", "when", "where",
    "how", "do", "does", "did", "can", "will", "would", "could", "should", "um", "uh"
}


def extract_keywords(full_text: str, top_n: int = 10) -> list:
    """Simple frequency-based keyword extraction — no heavy NLP dependency needed."""
    words = re.findall(r"[a-zA-Z']+", full_text.lower())
    filtered = [w for w in words if w not in STOPWORDS and len(w) > 2]
    counts = Counter(filtered)
    return [{"word": w, "count": c} for w, c in counts.most_common(top_n)]