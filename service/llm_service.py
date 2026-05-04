import time
import ollama

from core.config import settings
from service.model_router_service import route


class LLMService:
    def generate_reply(self, message: str):
        routing_result = route(message)

        prompt = self.build_prompt(message)

        return self.call_llm(
            prompt=prompt,
            model_name=routing_result["model"],
            routing_result=routing_result
        )

    def build_prompt(self, message: str):
        return f"""You are a helpful AI tutor.
Answer clearly and in simple words.

User Question: {message}
"""

    def call_llm(
        self,
        prompt: str,
        model_name: str,
        routing_result: dict
    ):
        try:
            start_time = time.time_ns()

            selected_model = (
                settings.SLM_MODEL_NAME
                if model_name == "slm"
                else settings.LLM_MODEL_NAME
            )

            response = ollama.chat(
                model=selected_model,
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
                        "model_used": selected_model,
                        "routing_reason": routing_result["reason"],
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