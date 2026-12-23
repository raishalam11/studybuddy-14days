import os
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

# Select model provider from .env
PROVIDER = os.getenv("LLM_PROVIDER", "gemini").lower()

# Initialize selected model
if PROVIDER == "gemini":
    from langchain_google_genai import ChatGoogleGenerativeAI

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env")

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0
    )

elif PROVIDER == "groq":
    from langchain_groq import ChatGroq

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        groq_api_key=api_key,
        temperature=0
    )

elif PROVIDER == "ollama":
    from langchain_ollama import ChatOllama

    llm = ChatOllama(
        model="llama3.2",
        temperature=0
    )

else:
    raise ValueError("Invalid LLM_PROVIDER. Choose gemini, groq, or ollama.")

# Define messages
messages = [
    SystemMessage(
        content="You are StudyBuddy, a helpful AI learning assistant."
    ),
    HumanMessage(
        content="Explain Machine Learning in simple words with a real-world example."
    )
]

# Make LLM call
print(f"Sending request to {PROVIDER.upper()}...")

response = llm.invoke(messages)

# Display response
print("\nStudyBuddy Response:")

if isinstance(response.content, list):
    for item in response.content:
        if isinstance(item, dict) and item.get("type") == "text":
            print(item["text"])
else:
    print(response.content)