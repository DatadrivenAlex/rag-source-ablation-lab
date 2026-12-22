from collections import Counter


def ablation(claims, evidence):
    """Compare full claim coverage with coverage after dropping one source."""
    required = set(claims)
    if not required:
        raise ValueError("at least one claim is required")
    hits = {source: required.intersection(supported) for source, supported in evidence.items()}
    support = Counter(claim for supported in hits.values() for claim in supported)
    baseline = len(support)
    return {
        "coverage": baseline / len(required),
        "without_source": {
            source: {
                "coverage": (baseline - len(unique := sorted(c for c in hits[source] if support[c] == 1))) / len(required),
                "lost_claims": unique,
            }
            for source in sorted(hits)
        },
    }


if __name__ == "__main__":
    import json

    print(json.dumps(ablation(["price", "term", "eligibility"], {"policy": ["price", "term"], "faq": ["price"]}), indent=2))
