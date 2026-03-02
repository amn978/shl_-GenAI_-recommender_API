def hybrid_retrieval(parsed, vector_results):
    filtered = []

    for item in vector_results:
        score = 0
        text = item.lower()

        for skill in parsed["hard_skills"]:
            if skill in text:
                score += 2

        for skill in parsed["soft_skills"]:
            if skill in text:
                score += 1

        filtered.append((item, score))

    filtered.sort(key=lambda x: x[1], reverse=True)
    return filtered