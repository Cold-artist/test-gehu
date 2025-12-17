import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost:5000",
    "X-Title": "GEHU AI Chatbot"
}

data = {
    "model": "openai/gpt-3.5-turbo",
    "messages": [
        {"role": "user", "content": "Hello, are you working?"}
    ],
    "max_tokens": 100
}

response = requests.post(url, headers=headers, json=data, timeout=60)

print(response.status_code)
print(response.json()["choices"][0]["message"]["content"])
