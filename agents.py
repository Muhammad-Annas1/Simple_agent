import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

class Agent:
    def __init__(self, name: str, instructions: str):
        self.name = name
        self.instructions = instructions


class Runner:
    @staticmethod
    def run_sync(agent, prompt: str):
        GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

        if not GEMINI_API_KEY:
            raise RuntimeError("GEMINI_API_KEY is not set in .env file")

        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)

        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=agent.instructions
        )

        response = model.generate_content(prompt)

        # Return object with .final_output
        return type("Result", (), {"final_output": response.text})
