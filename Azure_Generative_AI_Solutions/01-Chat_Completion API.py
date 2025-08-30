# Import Libraries
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load the environement variable
load_dotenv()

# Fetch Azure OpenAI key from .env
subscription_key = os.getenv("AZURE_OPENAI_KEY")


client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://moham-mepj7nz6-swedencentral.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

response = client.chat.completions.create(
    messages = [
        {
            "role" : "user",
            "content" : "Could you please explain about the transfomers archicture ?"
        }
    ],
    max_completion_tokens = 200,
    temperature = 1.0,
    top_p = 1.0,
    model = 'gpt-4.1_anas'
)

print(response.choices[0].message.content)