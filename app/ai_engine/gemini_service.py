import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


class GeminiService:

    def __init__(self):
        self.client = genai.Client(api_key=API_KEY)

    def generate_response(self, prompt):
        print(">>> USING MODEL:gemini-flash-latest <<<")

        response = self.client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )

        return response.text