"""Small supervised text classifier trained on synthetic examples.
Scores are not calibrated probabilities; never automate sensitive decisions.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

TRAIN = {
    "rules": [
        "copy invoice numbers into spreadsheet", "match purchase orders by exact identifier",
        "send scheduled recurring weekly report", "route records using fixed threshold",
        "validate mandatory fields in form", "reconcile identical transaction references",
        "transfer structured data between systems", "send reminders when deadline passes",
        "apply fixed business rules to numeric records", "calculate totals from standard invoices"],
    "ai_assist": [
        "classify unstructured customer support tickets", "summarize long meeting notes",
        "extract fields from varied document layouts", "categorize free text feedback",
        "draft response to natural language inquiry", "identify themes in survey comments",
        "summarize lengthy policy document", "detect patterns in text complaints",
        "extract entities from emails", "suggest tags for support messages"],
    "human_review": [
        "decide employee hiring eligibility", "approve medical diagnosis and treatment",
        "determine credit loan eligibility", "terminate employee based on performance",
        "make legal judgment on contract obligations", "decide insurance claim denial",
        "approve sensitive personal information disclosure", "decide promotion or compensation",
        "make safety critical operational decision", "determine disciplinary action for staff"]
}
MODEL = make_pipeline(TfidfVectorizer(ngram_range=(1,2), sublinear_tf=True),
                      LogisticRegression(random_state=42, max_iter=1000))
MODEL.fit([t for rows in TRAIN.values() for t in rows],
          [k for k, rows in TRAIN.items() for _ in rows])
SENSITIVE = ("hiring","employee screening","medical","diagnosis","credit","loan","termination",
             "terminate","legal judgment","insurance claim","disciplinary","safety critical",
             "safety-critical","compensation","personal information","promotion","fire employee")

def classify(text: str, sensitive: bool = False):
    probs = MODEL.predict_proba([text])[0]
    scores = dict(zip(MODEL.classes_.tolist(), probs.tolist()))
    label = max(scores, key=scores.get)
    triggers = [w for w in SENSITIVE if w in text.lower()]
    unknown = MODEL[0].transform([text]).nnz == 0
    review = sensitive or bool(triggers) or unknown or scores[label] < 0.55 or label == "human_review"
    return dict(prediction=label, scores=scores, recommendation="human_review" if review else label,
                requires_review=review, safety_triggers=triggers,
                reason="Sensitive or uncertain: manual assessment required." if review else
                "Candidate for discovery and controlled pilot, not automatic approval.",
                training_examples=sum(map(len,TRAIN.values())), model="TF-IDF + logistic regression")
