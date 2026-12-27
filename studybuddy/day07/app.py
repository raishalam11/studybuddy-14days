import streamlit as st

from studybuddy.chat import StudyBuddyChat
from studybuddy.chains import study_chain, make_flashcards


# Page Configuration
st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# Initialize Session State
if "chatbot" not in st.session_state:
    st.session_state.chatbot = StudyBuddyChat()

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


# Application Header
st.title("📚 StudyBuddy AI")
st.caption("Your personal AI-powered learning assistant")

st.divider()


# Sidebar
with st.sidebar:

    st.header("🎯 Learning Tools")

    topic = st.text_input(
        "Enter a topic",
        placeholder="e.g. Machine Learning"
    )

    level = st.selectbox(
        "Learning Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    explain_button = st.button(
        "🧠 Explain",
        use_container_width=True
    )

    flashcard_button = st.button(
        "📚 Flashcards",
        use_container_width=True
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.chatbot.clear_history()
        st.session_state.explanation = None
        st.session_state.flashcards = None

        st.rerun()


# Explain Feature
if explain_button:

    if not topic.strip():
        st.warning("Please enter a topic first.")

    else:
        with st.spinner("Preparing your explanation..."):

            try:
                result = study_chain.invoke({
                    "topic": topic,
                    "level": level
                })

                st.session_state.explanation = result

            except Exception as e:
                st.error(f"Error generating explanation: {e}")


# Flashcard Feature
if flashcard_button:

    if not topic.strip():
        st.warning("Please enter a topic first.")

    else:
        with st.spinner("Generating flashcards..."):

            try:
                result = make_flashcards(topic)

                st.session_state.flashcards = result.flashcards

            except Exception as e:
                st.error(f"Error generating flashcards: {e}")


# Main Chat Interface
st.subheader("💬 Chat with StudyBuddy")

# Display Chat History
for message in st.session_state.chatbot.get_history():

    if message.type == "system":
        continue

    role = "user" if message.type == "human" else "assistant"

    with st.chat_message(role):
        st.markdown(message.content)


# Chat Input
user_input = st.chat_input("Ask StudyBuddy anything...")

if user_input:

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = st.session_state.chatbot.chat(user_input)
                st.markdown(response)

            except Exception as e:
                st.error(f"Something went wrong: {e}")


# Display Explanation
if st.session_state.explanation:

    st.divider()

    st.subheader("🧠 Topic Explanation")

    st.markdown(st.session_state.explanation)


# Display Flashcards
if st.session_state.flashcards:

    st.divider()

    st.subheader("📚 Your Flashcards")

    for index, card in enumerate(
        st.session_state.flashcards, start=1
    ):

        with st.expander(f"Flashcard {index}: {card.question}"):

            st.markdown("**Answer:**")

            st.write(card.answer)


# Footer
st.divider()

st.caption("Built with ❤️ using Python, LangChain, Gemini and Streamlit")
