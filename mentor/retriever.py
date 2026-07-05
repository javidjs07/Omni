"""Lightweight BM25-lite retrieval over the JSON corpus. No external deps."""
import json, math, re
from pathlib import Path
from collections import Counter

_TOKEN = re.compile(r"[a-z0-9★\+]+")
_STOP = set("a an and or of the to for is in on with at be as by it from that this these those you your my me we our their them they he she his her him but not so if then than into over under about vs versus how what which where when why do does did have has how's what's".split())

def tokenize(s: str) -> list[str]:
    return [t for t in _TOKEN.findall(s.lower()) if t not in _STOP and len(t) > 1]

class Retriever:
    """BM25 retrieval over the knowledge corpus."""

    def __init__(self, corpus_path: Path):
        self.corpus: list[dict] = json.loads(Path(corpus_path).read_text(encoding="utf-8"))
        self.tokens: list[list[str]] = [tokenize(c["text"]) for c in self.corpus]
        self.doc_len = [len(t) for t in self.tokens]
        self.avgdl = sum(self.doc_len) / max(1, len(self.doc_len))
        # df
        df: Counter = Counter()
        for toks in self.tokens:
            for t in set(toks):
                df[t] += 1
        N = len(self.corpus)
        self.idf = {t: math.log(1 + (N - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def search(self, query: str, k: int = 8) -> list[dict]:
        q_tokens = tokenize(query)
        if not q_tokens:
            return []
        k1, b = 1.5, 0.75
        scores = []
        for i, toks in enumerate(self.tokens):
            if not toks: 
                scores.append(0.0); continue
            tf = Counter(toks)
            score = 0.0
            dl = self.doc_len[i]
            for q in q_tokens:
                if q not in tf: continue
                idf = self.idf.get(q, 0.0)
                f = tf[q]
                score += idf * (f * (k1 + 1)) / (f + k1 * (1 - b + b * dl / self.avgdl))
            # Small bonus: exact topic match
            topic = self.corpus[i]["topic"].lower()
            for q in q_tokens:
                if q in topic:
                    score += 2.0
            scores.append(score)
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        results = []
        seen_topics = set()
        for i in ranked:
            if scores[i] <= 0: break
            c = self.corpus[i]
            # Light diversification — no more than 3 chunks per topic
            key = c["topic"]
            if list(seen_topics).count(key) >= 3: continue
            seen_topics.add(key)
            results.append({**c, "_score": round(scores[i], 3)})
            if len(results) >= k: break
        return results
