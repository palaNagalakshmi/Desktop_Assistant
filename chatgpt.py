import os
from openai import OpenAI

# DO NOT put the key here
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_gpt(message):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a cute, friendly desktop assistant."
                },
                {
                    "role": "user",
                    "content": message
                }
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return "AI connection error."
