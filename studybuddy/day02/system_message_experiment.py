import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

question = "Explain Artificial Intelligence with an example."

system_messages = [
    "You are a patient teacher. Explain concepts in very simple words.",
    "You are a strict examiner. Give a short, precise, exam-oriented answer.",
    "You are a cricket lover. Explain every concept using cricket examples."
]

for i, system_message in enumerate(system_messages, 1):

    print(f"\n{'='*50}")
    print(f"EXPERIMENT {i}")
    print(f"{'='*50}")

    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=question)
    ]

    response = llm.invoke(messages)

    if isinstance(response.content, list):
        for item in response.content:
            if item.get("type") == "text":
                print(item["text"])
    else:
        print(response.content)
