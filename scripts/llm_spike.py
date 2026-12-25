"""LA-003 spike: verify Gemini API access and response shape."""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("GEMINI_API_KEY not set.")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="In two sentences, explain what a lease security deposit is.",
    config=types.GenerateContentConfig(
        temperature=0.2,
        max_output_tokens=256,
    ),
)

print(response.text)
print("\n--- usage ---")
print(response.usage_metadata)
