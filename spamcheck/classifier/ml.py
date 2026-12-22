from functools import lru_cache
import joblib
from django.conf import settings

@lru_cache(maxsize=1)
def load():
    # joblib files can run code when loaded: only load a model you trained yourself.
    return joblib.load(settings.MODEL_PATH)

def classify(text):
    pipeline = load()["pipeline"]
    vec, nb = pipeline[0], pipeline[1]
    row = vec.transform([text])
    if row.nnz == 0:
        return {"label": "unknown", "spam_probability": None, "signals": []}
    spam = list(nb.classes_).index("spam")
    prob = float(pipeline.predict_proba([text])[0][spam])
    weights = nb.feature_log_prob_[spam] - nb.feature_log_prob_[1 - spam]
    terms = vec.get_feature_names_out()
    signals = sorted(((terms[i], float(v * weights[i])) for i, v in zip(row.indices, row.data)),
                     key=lambda s: s[1], reverse=True)
    return {"label": "spam" if prob >= 0.5 else "not spam",
            "spam_probability": round(prob * 100, 1),
            "signals": [term for term, score in signals[:6] if score > 0]}
