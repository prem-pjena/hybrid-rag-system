class EmbeddingService:
    def generate_embedding(self, text: str) -> list[float]:
        response = ollama.embeddings(
            model=settings.EMBEDDING_MODEL_NAME,
            prompt=text
    )

        return response["embedding"]