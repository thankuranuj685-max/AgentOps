import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Tuple
from backend.models import TelemetryPayload


class MLAnomalyAndClusterEngine:
    """
    Combines Isolation Forest for multi-dimensional performance anomaly detection
    with TF-IDF + Cosine Similarity to group related stack traces into single incidents.
    """

    def __init__(self):
        # Baseline normal operating telemetry: [latency_ms, cpu_percent, memory_mb, is_error]
        rng = np.random.default_rng(42)
        normal_lat = rng.normal(45, 10, 200)
        normal_cpu = rng.normal(25, 6, 200)
        normal_mem = rng.normal(250, 20, 200)
        normal_err = np.zeros(200)
        self.baseline = np.column_stack([normal_lat, normal_cpu, normal_mem, normal_err])

        self.model = IsolationForest(contamination=0.05, random_state=42)
        self.model.fit(self.baseline)

        self.vectorizer = TfidfVectorizer(stop_words="english")

    def score_telemetry(self, payload: TelemetryPayload) -> Tuple[bool, float]:
        is_error = 1.0 if (payload.status_code >= 500 or payload.error_type) else 0.0
        features = np.array([[payload.latency_ms, payload.cpu_percent, payload.memory_mb, is_error]])
        pred = self.model.predict(features)[0]  # -1 = anomaly, 1 = normal
        raw_score = -self.model.decision_function(features)[0]
        normalized_score = float(np.clip((raw_score + 0.3) * 1.4, 0.0, 0.99))

        is_anomaly = bool(pred == -1 or is_error == 1.0)
        return is_anomaly, round(normalized_score, 3)

    def find_matching_cluster(
        self, new_trace: str, existing_traces: List[str], threshold: float = 0.65
    ) -> int:
        """Returns index of matching incident cluster, or -1 if this is a novel failure."""
        if not existing_traces or not new_trace.strip():
            return -1
        corpus = existing_traces + [new_trace]
        tfidf = self.vectorizer.fit_transform(corpus)
        sims = cosine_similarity(tfidf[-1], tfidf[:-1]).flatten()
        best_idx = int(np.argmax(sims))
        if sims[best_idx] >= threshold:
            return best_idx
        return -1
