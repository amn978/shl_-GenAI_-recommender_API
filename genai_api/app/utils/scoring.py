def confidence_score(score, max_score=10):
    return round(min(score / max_score, 1.0), 2)