from openai import OpenAI
client = OpenAI()
response = client.completions.create(
model="gpt-3.5-turbo-instruct",
prompt="Write a few bullets on why pets are so awesome ",
max_tokens=100,
temperature=0.8
)
print(response.choices[0].text.strip())