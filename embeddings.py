import os
from openai import OpenAI
client = OpenAI(api_key='your-API-key')
                
def get_embedding(text):
    response = client.embeddings.create(
    model="text-embedding-ada-002",
    input=text)
    return response.data[0].embedding

embeddings = get_embedding("I have a white dog named Champ.")
print("Embedding Length:", len(embeddings))
print("Embedding:", embeddings[:5])


# client = OpenAI(api_key=’your-API-key’)
# response = client.completions.create(
# model="text-davinci-003",
# prompt="...",
# temperature=1,
# max_tokens=256,
# top_p=1,
# frequency_penalty=0,
# presence_penalty=0
)