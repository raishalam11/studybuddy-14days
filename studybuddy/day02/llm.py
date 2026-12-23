import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0
)

messages = [
    SystemMessage(content="You are StudyBuddy, a helpful AI learning assistant."),
    HumanMessage(content="Explain Machine Learning in simple words.")
]

print("Sending request to Gemini...")

response = llm.invoke(messages)

print("\nStudyBuddy Response:")
if isinstance(response.content, list):
    for item in response.content:
        if item.get("type") == "text":
            print(item["text"])
else:
    print(response.content)
