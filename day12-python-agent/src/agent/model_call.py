
import os
from dotenv import load_dotenv
from google import genai

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

load_dotenv(os.path.join(PROJECT_ROOT, ".env"))


def call_model(prompt: str) -> str:

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise ValueError("Gemini API key missing")

    if not model:
        raise ValueError("Gemini model missing")

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty")

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Empty model response")

        return response.text

    except Exception as error:
        print("LLM API Error:", type(error).__name__)
        raise


if __name__ == "__main__":

    result = call_model(
        "Explain SAP AI agents in five sentences."
    )

    print("\nLLM RESPONSE:\n")
    print(result)
