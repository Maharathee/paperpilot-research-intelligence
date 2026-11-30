from collections import defaultdict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class HybridRetriever:
    """Combine TF-IDF lexical search with optional dense embeddings via RRF."""
    def __init__(self, chunks, use_semantic=False):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([chunk.text for chunk in chunks]) if chunks else None
        self.encoder = None
        self.embeddings = None
        if use_semantic and chunks:
            try:
                from sentence_transformers import SentenceTransformer
                self.encoder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
                self.embeddings = self.encoder.encode([chunk.text for chunk in chunks], normalize_embeddings=True)
            except Exception:
                self.encoder = None
                self.embeddings = None

    def search(self, query, top_k=5):
        if not self.chunks or not query.strip():
            return []
        lexical = cosine_similarity(self.vectorizer.transform([query]), self.matrix).ravel()
        rankings = [np.argsort(-lexical).tolist()]
        dense = None
        if self.encoder is not None:
            dense = np.asarray(self.embeddings) @ self.encoder.encode([query], normalize_embeddings=True)[0]
            rankings.append(np.argsort(-dense).tolist())
        fused = defaultdict(float)
        for ranking in rankings:
            for rank, index in enumerate(ranking, start=1):
                fused[int(index)] += 1.0 / (60 + rank)
        ordered = sorted(fused, key=fused.get, reverse=True)[:top_k]
        return [{'chunk': self.chunks[i], 'score': float(fused[i]), 'lexical_score': float(lexical[i]), 'semantic_score': float(dense[i]) if dense is not None else None} for i in ordered]
