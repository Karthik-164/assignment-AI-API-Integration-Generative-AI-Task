import os
import cohere
from dotenv import load_dotenv

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

try:
    user_input = input("Enter your prompt: ")

    response = co.chat(
        model="command-a-03-2025",   # ✅ new model
        message=user_input
    )

    print("\nResponse:")
    print(response.text)

except Exception as e:
    print("Error:", e)