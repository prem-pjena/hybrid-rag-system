def classify(query: str) -> dict:
    query = query.lower().strip()

    keywords = ["explain", "design", "analyze", "compare", "implement", "architecture"]

    if any(word in query for word in keywords):
        return {
            "label": "complex",
            "confidence": 0.9
        }
    elif len(query) < 20:
        return {
            "label": "simple",
            "confidence": 0.7
        }
    else:
        return {
            "label": "complex",
            "confidence": 0.4
        }