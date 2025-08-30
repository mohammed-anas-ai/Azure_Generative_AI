import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables
load_dotenv()
subscription_key = os.getenv("AZURE_OPENAI_KEY")
if not subscription_key:
    raise ValueError("AZURE_OPENAI_KEY not found in environment variables.")

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://moham-mepj7nz6-swedencentral.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

code_path = "code.py"
with open(code_path, mode ='r',encoding = 'utf-8') as code_file:
    read_content = code_file.read()


# Ask the model to explain the code
response = client.chat.completions.create(
    model="gpt-4.1_anas",
    messages=[
        {"role": "system", "content": "You are a Python tutor who explains code in detail."},
        {"role": "user", "content": f"Please explain the following Python code step by step:\n{read_content}"}
    ],
    max_tokens=600,
    temperature=0.5,
)

# Print the explanation
print(response.choices[0].message.content)
