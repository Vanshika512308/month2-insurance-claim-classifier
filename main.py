import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

response = completion(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
    messages=[
        {"role": "user", "content": "Say hello"}
    ]
)

print(response["choices"][0]["message"]["content"])