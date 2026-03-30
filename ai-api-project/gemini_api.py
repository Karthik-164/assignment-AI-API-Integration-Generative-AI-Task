import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

try:
    model = genai.GenerativeModel("gemini-1.5-flash")

    user_input = input("Enter your prompt: ")

    response = model.generate_content(user_input)

    print("\nResponse:")
    print(response.text)

except Exception as e:
    print("Error:", e)