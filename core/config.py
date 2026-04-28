import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    MODEL_NAME = os.getenv("MODEL_NAME", "llama3.2:latest")
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", 30))
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"


settings = Settings()