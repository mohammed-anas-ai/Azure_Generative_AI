import os
from dotenv import load_dotenv
from openai import AzureOpenAI
import requests

# Load environment variables from .env
load_dotenv()

# Fetch Azure OpenAI key from environment
subscription_key = os.getenv("AZURE_OPENAI_KEY")
if not subscription_key:
    raise ValueError("AZURE_OPENAI_KEY not found in environment variables.")

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://moham-mepj7nz6-swedencentral.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

prompt = "A picture nvidia EOS data center"
deployment_name = "dall-e-3"

response = client.images.generate(
    model = deployment_name,
    prompt = prompt,
    n=1,
    size = "1024x1024",
    style = "vivid",
    quality = "standard"
)
image_url = response.data[0].url 

image_data = requests.get(image_url).content
with open("nvidia_superpod.jpg",mode='wb') as f:
    f.write(image_data)


print("Finished generating the image as specified .")