import streamlit as st
from studybuddy.rag import rag_chain
from studybuddy.chat import StudyBuddyChat
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarize_stuff,
    summarize_map_reduce
)
from studybuddy.loaders import load_all


# Page Configuration
st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# Load Documents
@st.cache_data
def get_documents():
    return load_all()


# Initialize Session State
if "chatbot" not in st.session_state:
    st.session_state.chatbot = StudyBuddyChat()

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "summary" not in st.session_state:
    st.session_state.summary = None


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
        st.session_state.summary = None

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


# Document Summarizer
st.divider()
st.header("📄 Document Summarizer")

try:
    documents = get_documents()

    if documents:

        document_names = [
            doc.get("source", doc.get("filename", f"Document {i + 1}"))
            for i, doc in enumerate(documents)
        ]

        selected_name = st.selectbox(
            "Choose a document",
            document_names
        )

        selected_index = document_names.index(selected_name)
        selected_document = documents[selected_index]

        method = st.radio(
            "Summarization Method",
            ["Stuff", "Map-Reduce"],
            horizontal=True
        )

        if st.button("✨ Summarize Document"):

            with st.spinner("Analyzing document and generating summary..."):

                try:
                    content = selected_document["content"]

                    if method == "Stuff":
                        result = summarize_stuff(content)
                    else:
                        result = summarize_map_reduce(content)

                    st.session_state.summary = result

                except Exception as e:
                    st.error(f"Summarization failed: {e}")

        if st.session_state.summary:
            st.subheader("📝 Document Summary")
            st.markdown(st.session_state.summary)

    else:
        st.info("No documents found in daily/data.")

except Exception as e:
    st.error(f"Could not load documents: {e}")

# Ask My Notes - RAG Feature
st.divider()
st.header("📖 Ask My Notes")

st.caption(
    "Ask questions based on your uploaded study materials."
)

notes_question = st.text_input(
    "What would you like to know?",
    key="notes_question",
    placeholder="e.g. What is reinforcement learning?"
)

if st.button("🔍 Search My Notes"):

    if not notes_question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Searching your notes..."):

            try:
                result = rag_chain(notes_question)

                st.subheader("Answer")
                st.write(result["answer"])

                with st.expander("📚 View Sources"):

                    for doc in result["sources"]:

                        st.write(
                            f"**Source:** "
                            f"{doc.metadata.get('source', 'Unknown')} "
                        )

                        st.write(
                            f"**Page:** "
                            f"{doc.metadata.get('page', 'Unknown')}"
                        )

                        st.write("---")

            except Exception as e:
                st.error(f"RAG error: {e}")

# Main Chat Interface
st.divider()
st.subheader("💬 Chat with StudyBuddy")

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