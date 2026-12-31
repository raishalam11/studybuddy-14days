🚀 **Day 11 | 14 Days of AI Agents Challenge**

Today, I took another step forward with **StudyBuddy v0.2** by building a **Retrieval-Augmented Generation (RAG) pipeline**.

The goal was simple: Let students ask questions from their own study notes and get answers with source references.

🛠️ **What I implemented:**
- Built a RAG chain using LangChain.
- Connected ChromaDB with the Gemini LLM.
- Retrieved relevant information from study documents.
- Generated answers based on retrieved context.
- Added source filenames and page numbers.
- Integrated an **Ask My Notes** feature into Streamlit.
- Added an expandable section to view answer sources.

🧪 **Testing Results:**
- 5 questions with answers available in the notes.
- 2 questions with answers not available.
- Relevant questions received context-based answers.
- Unavailable answers correctly returned "I don't know".

💡 **Key Learning:**

RAG helps LLMs answer questions using external knowledge instead of relying only on their pre-trained knowledge. Adding source references also makes answers easier to verify.

🎯 **Milestone:** Successfully built and tested **StudyBuddy v0.2 – Ask My Notes!**

🛠️ **Tech Stack:** Python | LangChain | ChromaDB | Gemini | Streamlit

🔗 **GitHub:** https://github.com/raishalam11/studybuddy-14days/

💬 **Question:** Have you tried building a RAG application using your own documents?