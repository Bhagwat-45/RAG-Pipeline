from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=f"{os.getenv('AZURE_OPENAI_ENDPOINT')}openai/v1/",
)

# response = client.chat.completions.create(
#     model=os.getenv("OPENAI_DEPLOYMENT_NAME"),  # your deployment name
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "What is the capital of France?"},
#     ],
# )

# print(response.choices[0].message.content)

response = client.embeddings.create(
    input="Your test string goes here", model="text-embedding-3-small"
)

print(response)
print(len(response.data[0].embedding))