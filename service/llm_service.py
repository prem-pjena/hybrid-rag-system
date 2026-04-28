import time
import ollama

from core.config import settings


class LLMService:
    def generate_reply(self, message: str):
        prompt = self.build_prompt(message)
        return self.call_llm(prompt)

    def build_prompt(self, message: str):
        return f"""You are a helpful AI tutor.
Answer clearly and in simple words.

User Question: {message}
"""

    def call_llm(self, prompt: str):
        try:
            start_time = time.time_ns()

            response = ollama.chat(
                model=settings.MODEL_NAME,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            result = response["message"]["content"]

            end_time = time.time_ns()

            latency_ms = round(
                (end_time - start_time) / 1_000_000,
                2
            )

            input_tokens = response.get(
                "prompt_eval_count",
                0
            )

            output_tokens = response.get(
                "eval_count",
                0
            )

            return {
                "success": True,
                "data": {
                    "result": result,
                    "metrics": {
                        "latency_ms": latency_ms,
                        "input_tokens": input_tokens,
                        "output_tokens": output_tokens,
                        "total_tokens": (
                            input_tokens + output_tokens
                        )
                    }
                }
            }

        except Exception as e:
            return {
                "success": False,
                "error": {
                    "message": str(e)
                }
            }