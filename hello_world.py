import os
from openai import OpenAI

gpt_model = "gpt-4o"
# Replace with your actual OpenAI API key
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# Generate English text
response_english = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {
        "role": "user",
        "content": "Hello, World!"
        }
    ],
    max_tokens=10
)
english_text = response_english.choices[0].message.content.strip()
print(english_text)

# Translate English text to French
response_french = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {
        "role": "user",
        "content": "Translate the following English text to French: " + english_text
        }
    ],
    max_tokens=10
)


# This prints the translation to French
print(response_french.choices[0].message.content.strip())