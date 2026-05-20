import os
from dotenv import load_dotenv

load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY")
anthropic_key = os.getenv("ANTHROPIC_API_KEY")

print(f"OPENAI_API_KEY: {openai_key}")
print(f"ANTHROPIC_API_KEY: {anthropic_key}")
