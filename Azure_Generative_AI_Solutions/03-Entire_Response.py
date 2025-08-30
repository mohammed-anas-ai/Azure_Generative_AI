# Import Libraries
import os
from openai import AzureOpenAI
from dotenv import load_dotenv
import json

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
    model = 'gpt-4.1_anas',
    messages = [
        {
            "role" : "system",
            "content" : "You are a helpful assistant, who teaches about large language models."
        },
        {
            "role" : "user",
            "content" : "what is softmax and what it does ?"
        }
    ],
    max_completion_tokens = 1090,
    temperature = 1.0
)

response_dump = response.model_dump()

print(json.dumps(response_dump, indent = 2))