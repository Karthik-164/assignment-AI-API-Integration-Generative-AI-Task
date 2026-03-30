import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://router.huggingface.co/hf-inference/models/google/flan-t5-base"

headers = {
    "Authorization": "Bearer {os.getenv('HUGGINGFACE_API_KEY')}",
    "Content-Type": "application/json"
}

try:
    user_input = input("Enter your prompt: ")

    response = requests.post(
        API_URL,
        headers=headers,
        json={"inputs": user_input}
    )

    print("Status Code:", response.status_code)

    if response.status_code != 200:
        print("Error Response:", response.text)
    else:
        data = response.json()

        print("\nResponse:")
        if isinstance(data, list):
            print(data[0]["generated_text"])
        else:
            print(data)

except Exception as e:
    print("Error:", e)