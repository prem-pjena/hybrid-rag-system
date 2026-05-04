import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    SLM_MODEL_NAME = os.getenv(
        "SLM_MODEL_NAME",
        "llama3.2:latest"
    )

    LLM_MODEL_NAME = os.getenv(
        "LLM_MODEL_NAME",
        "qwen3.5:4b"
    )

    EMBEDDING_MODEL_NAME = os.getenv(
        "EMBEDDING_MODEL_NAME",
        "nomic-embed-text"
    )

    REQUEST_TIMEOUT = int(
        os.getenv("REQUEST_TIMEOUT", 30)
    )

    DEBUG = os.getenv(
        "DEBUG",
        "false"
    ).lower() == "true"


settings = Settings()