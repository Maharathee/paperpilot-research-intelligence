def retrieval_metrics(rankings: dict[str, list[str]], relevant: dict[str, set[str]], k: int = 5) -> dict:
    """Compute macro Recall@k and mean reciprocal rank for a small labelled set."""
 recalls, reciprocal_ranks = [], []
    for query, expected in relevant.items():
 ranked = rankings.get(query, [])
 recalls.append(len(set(ranked[:k]) & expected) / max(1, len(expected)))
 first = next((rank for rank, item in enumerate(ranked, start=1) if item in expected), None)
 reciprocal_ranks.append(1 / first if first else 0.0)
 count = max(1, len(relevant))
    return {'recall_at_k': sum(recalls) / count, 'mrr': sum(reciprocal_ranks) / count, 'queries': len(relevant)}
