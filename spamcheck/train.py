"""Train the spam model: python train.py"""
from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

BASE = Path(__file__).resolve().parent

def main():
    rows = [line.split("\t", 1) for line in (BASE / "data/sms.tsv").read_text("utf-8").splitlines() if "\t" in line]
    unique = {text.strip(): label for label, text in rows}  # drop duplicates to avoid test leakage
    x_train, x_test, y_train, y_test = train_test_split(
        list(unique), list(unique.values()), test_size=0.2, random_state=42, stratify=list(unique.values()))
    model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
                          MultinomialNB(alpha=0.1))
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    (tn, fp), (fn, tp) = confusion_matrix(y_test, pred, labels=["ham", "spam"]).tolist()
    metrics = {
        "accuracy": round(accuracy_score(y_test, pred) * 100, 1),
        "precision": round(precision_score(y_test, pred, pos_label="spam") * 100, 1),
        "recall": round(recall_score(y_test, pred, pos_label="spam") * 100, 1),
        "tn": tn, "fp": fp, "fn": fn, "tp": tp, "train": len(x_train), "test": len(x_test),
    }
    (BASE / "model").mkdir(exist_ok=True)
    joblib.dump({"pipeline": model, "metrics": metrics}, BASE / "model/spam_model.joblib")
    print(metrics)

if __name__ == "__main__":
    main()
