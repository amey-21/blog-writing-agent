from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create client with API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# Generate content
response = client.chat.completions.create(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    messages=[
        {"role": "user", "content": "what is meaning of life?"}
    ]
)

print(response.choices[0].message.content)