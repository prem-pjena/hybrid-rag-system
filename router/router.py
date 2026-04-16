from .classifier import classify


def route(query: str) -> dict:
    result = classify(query)

    if result["label"] == "simple" and result["confidence"] > 0.6:
        return {
            "model": "slm",
            "reason": "simple_high_confidence"
        }
    else:
        return {
            "model": "llm",
            "reason": "fallback_low_confidence_or_complex"
        }