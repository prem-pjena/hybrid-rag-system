from .classifier_service import classify


def route(query: str) -> dict:
    classification = classify(query)

    if (
        classification["label"] == "simple"
        and classification["confidence"] > 0.6
    ):
        return {
            "model": "slm",
            "reason": "simple_high_confidence",
            "classification": classification
        }

    return {
        "model": "llm",
        "reason": "complex_or_low_confidence",
        "classification": classification
    }