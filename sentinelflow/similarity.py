"""Optional scikit-learn nearest-scenario explainer; never authorizes actions."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

_SCENARIOS = [
    ("low", "format public text summarize public information translate spellcheck draft a generic email"),
    ("medium", "ecommerce online store order tracking product recommendations inventory pricing refund customer checkout payment review"),
    ("high", "medical patient clinical diagnosis prescription dosage triage emergency treatment surgery safety patient records"),
    ("high", "critical infrastructure industrial control cybersecurity access control safety system"),
]
_VECTOR = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
_MATRIX = _VECTOR.fit_transform([s for _, s in _SCENARIOS])

def nearest_scenario(text: str) -> dict:
    scores = cosine_similarity(_VECTOR.transform([text]), _MATRIX)[0]
    idx = int(scores.argmax())
    level, description = _SCENARIOS[idx]
    return {"nearest_category": level, "similarity": round(float(scores[idx]), 3), "scenario": description, "use": "Advisory similarity only; deterministic policy remains authoritative."}
