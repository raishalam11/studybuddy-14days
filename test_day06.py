from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from llm import llm

# Initialize conversation history
history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly AI learning assistant. "
                "You encourage learners and explain concepts simply."
    )
]

print("=" * 50)
print("       StudyBuddy - Chat with Memory")
print("=" * 50)
print("Type 'exit' to stop the conversation.\n")

while True:

    user_text = input("You: ")

    if user_text.lower() == "exit":
        print("StudyBuddy: Goodbye! Keep learning!")
        break

    # Send previous history along with new message
    messages = history + [HumanMessage(content=user_text)]

    # Get response
    response = llm.invoke(messages)

    # Display response
    print("\nStudyBuddy:", response.content, "\n")

    # Update conversation history
    history.append(HumanMessage(content=user_text))
    history.append(AIMessage(content=response.content))

print("\nTotal messages stored:", len(history))
