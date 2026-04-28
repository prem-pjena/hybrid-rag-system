from .classifier import classify


def route(query: str) -> dict:
    classification = classify(query)

    if (
        classification["label"] == "simple"
        and classification["confidence"] > 0.6
    ):
        return {
            "model": "slm",
            "reason": "simple_high_confidence"
        }

    return {
        "model": "llm",
        "reason": "fallback_low_confidence_or_complex"
    }