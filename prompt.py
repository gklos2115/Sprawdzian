from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENAI_KEY")
assert api_key is not None, "Missing API key"

client = OpenAI(api_key=api_key)

user_prompt = input("Wpisz swoje pytanie lub polecenie: ")

response = client.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role": "system", "content": "Jesteś pomocnym asystentem."},
        {"role": "user", "content": user_prompt}
    ]
)

print(response.choices[0].message.content)
