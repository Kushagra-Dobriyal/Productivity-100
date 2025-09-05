import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found. Check your .env file.")

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",   # or "gemini-1.5-pro"
    google_api_key=api_key,
    # max_tokens=10
)

# Test the API with a simple query
response = llm.invoke(" Full Name of naruto mother and make a funnny short poem on hers")
print("✅ Gemini Response:\n", response.content)
