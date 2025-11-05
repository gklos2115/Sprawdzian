# Wczytanie klucza
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.environ.get("OPENAI_KEY")
assert api_key is not None, "Missing API key"

# Stworzenie klienta
from openai import OpenAI
client = OpenAI(api_key=api_key)



response = client.chat.completions.create(
     model="gpt-5-mini",
    messages=[
         {"role": "system", "content": "Jesteś pomocnym asystentem."},
         {"role": "user", "content": "Ile to 2 + 2?"}
     ]
 )

print(response.choices[0].message.content)