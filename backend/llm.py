import os

from dotenv import load_dotenv
from google import genai


class GeminiLLM:
    """
    Wrapper around Google's Gemini API.

    Responsibilities:
    - Load API key
    - Initialize Gemini client
    - Generate responses
    """

    MODEL_NAME = "gemini-2.5-flash"

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY not found in .env"
            )

        self.client = genai.Client(api_key=api_key)

    # -----------------------------------------------------

    def generate(
        self,
        prompt: str,
    ) -> str:
        """
        Generate an answer from Gemini.
        """

        response = self.client.models.generate_content(
            model=self.MODEL_NAME,
            contents=prompt,
        )

        return response.text.strip()