# Import Libraries
import os
from openai import AzureOpenAI
from dotenv import load_dotenv
import base64

# Load environment variables from .env
load_dotenv()

# Fetch Azure OpenAI key from environment
subscription_key = os.getenv("AZURE_OPENAI_KEY")
if not subscription_key:
    raise ValueError("AZURE_OPENAI_KEY not found in environment variables.")

# Read and encode the image in base64
image_path = "NVIDIA-GB200-Grace-Blackwell-Superchip.jpg"
with open(image_path, "rb") as image_file:
    image_base64 = base64.b64encode(image_file.read()).decode("utf-8")

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://moham-mepj7nz6-swedencentral.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

# Create a chat completion request
response = client.chat.completions.create(
    messages = [
        {
            "role" : "system",
            "content" : "You are an assistant that describes images in detail."
        },
        {
            "role" : "user",
            "content" : [
                {"type" : "text", "text" : "Describe this image in detail."},
                {"type" : "image_url",
                 "image_url" : {"url" : f"data:image/jpeg;base64,{image_base64}"}}

            ]
        }
    ],
    model = 'gpt-4.1_anas',
    max_completion_tokens = 300,
    temperature = 0.7,
    top_p = 1.0,
)
print(response.choices[0].message.content)