
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("OPENAI_API_KEY")

# Check API key
if not API_KEY:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Initialize OpenAI client
client = OpenAI(api_key=API_KEY)

# Select OpenAI model
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def ask_openai(question):
    """
    Send a question to OpenAI and return its response.
    """

    try:
        response = client.responses.create(
            model=MODEL_NAME,
            input=question
        )

        return response.output_text

    except Exception as e:
        return f"Error communicating with OpenAI: {e}"
