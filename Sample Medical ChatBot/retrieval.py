"""
Minimal BM25 keyword retrieval — no embeddings, no vector DB, no external
ML dependencies. 
"""

import math
import re
from dataclasses import dataclass, field

STOPWORDS = {
    "the", "a", "an", "is", "are", "of", "to", "and", "in", "on", "for",
    "it", "this", "that", "with", "as", "by", "be", "was", "were", "or",
    "do", "does", "did", "why", "how", "what", "can", "could", "should",
    "would", "i", "you", "your", "my",
}

TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    tokens = TOKEN_RE.findall(text.lower())
    return [t for t in tokens if t not in STOPWORDS]


@dataclass
class Document:
    id: str
    title: str
    text: str
    tokens: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.tokens:
            self.tokens = tokenize(f"{self.title} {self.text}")


@dataclass
class ScoredDocument:
    doc: Document
    score: float


class BM25Index:
    def __init__(self, documents: list[dict], k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.docs = [Document(id=d["id"], title=d["title"], text=d["text"]) for d in documents]
        self.n = len(self.docs)
        self.avg_len = sum(len(d.tokens) for d in self.docs) / max(self.n, 1)
        self.df: dict[str, int] = {}
        for d in self.docs:
            for term in set(d.tokens):
                self.df[term] = self.df.get(term, 0) + 1

    def _idf(self, term: str) -> float:
        n_term = self.df.get(term, 0)
        return math.log(1 + (self.n - n_term + 0.5) / (n_term + 0.5))

    def _score(self, query_tokens: list[str], doc: Document) -> float:
        tf: dict[str, int] = {}
        for t in doc.tokens:
            tf[t] = tf.get(t, 0) + 1

        score = 0.0
        for term in query_tokens:
            f = tf.get(term, 0)
            if f == 0:
                continue
            numerator = f * (self.k1 + 1)
            denominator = f + self.k1 * (1 - self.b + self.b * (len(doc.tokens) / self.avg_len))
            score += self._idf(term) * (numerator / denominator)
        return score

    def retrieve(self, query: str, top_k: int = 3) -> list[ScoredDocument]:
        query_tokens = tokenize(query)
        scored = [
            ScoredDocument(doc=d, score=self._score(query_tokens, d))
            for d in self.docs
        ]
        scored = [s for s in scored if s.score > 0]
        scored.sort(key=lambda s: s.score, reverse=True)
        return scored[:top_k]
