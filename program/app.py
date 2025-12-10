import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

client=OpenAI(base_url="https://openrouter.ai/api/v1",api_key=os.getenv("OPENROUTER_API_KEY"))

print("Sending requst to API...")

try:
    response= client.chat.completions.create(
        model="mistralai/devstral-2512:free",
        messages=[{"role":"user","content":"who is smarter you or chatgpt?"}]
    )

    content = response.choices[0].message.content
    finish_reason = response.choices[0].finish_reason

    if not content:
        print(f"API return empty response, reason it stopped: {finish_reason}")
    else:
        print(f"AI response: {content}")

except Exception as e:
    print(f"Connection error: {e}")
