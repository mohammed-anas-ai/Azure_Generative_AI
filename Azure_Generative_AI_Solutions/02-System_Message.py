# Import Libraries
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load the environment variable
load_dotenv()

# Fetch the subscription key
subscription_key = os.getenv("AZURE_OPENAI_KEY")

client = AzureOpenAI(
    api_version="2024-12-01-preview",  # keep consistent with your Azure deployment version
    azure_endpoint="https://moham-mepj7nz6-swedencentral.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

# chat completion request
response = client.chat.completions.create(
    model='gpt-4.1_anas',  # use your Azure deployment name (not raw model name)
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant, who teaches about large language models."
        },
        {
            "role": "user",
            "content": "Can you please explain what positional embeddings are?"
        }
    ],
    max_completion_tokens=310,
    temperature=0.5,
    top_p=1.0,
    n=2
)

print("****** Response token 1 ******")
print(response.choices[0].message.content)
print("****** Response token 2 ******")
print(response.choices[0].message.content)
