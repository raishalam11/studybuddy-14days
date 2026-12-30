# Day 08 – Document Loading & AI-Powered Summarization 🚀

## 🎯 Objective

Today, I focused on teaching **StudyBuddy AI** how to read different types of content and turn lengthy documents into easy-to-understand summaries.

Using LangChain, I implemented document loaders and explored two summarization techniques: **Stuff and Map-Reduce**.

## 📂 1. Document Loading

Created `studybuddy/loaders.py` to support loading content from different sources.

**Supported formats:**
- PDF documents
- TXT files
- Web pages

**Key Features:**
- Extract text from PDF files.
- Read content from TXT files.
- Fetch and extract text from websites.
- Store document content with metadata.
- Load multiple documents from the data directory.

## 📝 2. Summarization Templates

Created reusable prompt templates in `studybuddy/templates.py`.

| Template | Purpose |
|---|---|
| `SUMMARIZE_TEMPLATE` | Generates a complete document summary. |
| `MAP_TEMPLATE` | Extracts key information from individual sections. |
| `REDUCE_TEMPLATE` | Combines smaller summaries into one final summary. |

## ⚡ 3. Stuff Summarization

The Stuff method sends the entire document content to the LLM in a single request.

**How it works:**
1. Takes the document text as input.
2. Uses `ChatPromptTemplate` to prepare the prompt.
3. Sends the content to the language model.
4. Generates a clear and organized summary.

**Function:** `summarize_stuff(text)`

## 🔄 4. Map-Reduce Summarization

The Map-Reduce method is useful when working with large documents that may exceed the model's context limit.

**How it works:**

1. Splits the document into smaller chunks.
2. Generates individual summaries using the Map chain.
3. Collects all the generated summaries.
4. Uses the Reduce chain to combine them.
5. Produces one organized final summary.

**Function:** `summarize_map_reduce(text)`

## ⚖️ 5. Stuff vs. Map-Reduce

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Processing | Entire document | Smaller chunks |
| LLM Calls | Single call | Multiple calls |
| Speed | Generally faster | Generally slower |
| Large Documents | Context limit applies | Better suited |
| Output | Direct summary | Combined summary |

**My takeaway:** Stuff is a good choice for smaller documents, while Map-Reduce provides a practical approach for handling larger documents.

## 🖥️ 6. Streamlit Integration

Integrated the summarization functionality into the existing StudyBuddy AI application.

**New Features Added:**
- Document selection.
- Summarization method selection.
- Stuff and Map-Reduce options.
- Summarize Document button.
- Loading indicator during processing.
- Display of generated summaries.

Existing **Chat, Explain, and Flashcards** features were also preserved.

## 🧪 7. Testing & Validation

Successfully tested the following:

- [x] Loading three PDF documents.
- [x] Importing summarization templates.
- [x] Stuff summarization.
- [x] Map-Reduce summarization.
- [x] Document selection in Streamlit.
- [x] Both summarization methods through the application interface.

## 🛠️ Technologies Used

- Python
- LangChain
- Streamlit
- Google Gemini LLM
- PyPDF
- Requests
- BeautifulSoup

## 💡 Key Learnings

- Learned how to load content from PDFs, text files, and websites.
- Understood how LangChain document loaders work.
- Explored different approaches to AI-powered summarization.
- Learned how Map-Reduce handles large documents.
- Integrated document summarization into a Streamlit application.

## 🏁 Final Thoughts

Another milestone completed in building **StudyBuddy AI – My AI-Powered Learning Assistant!**

Today, I successfully added the ability to load documents and generate meaningful summaries using two different LLM techniques.

The goal is to make learning easier by allowing students to upload their study materials and get useful information without reading every page manually.

**One step closer to building a smarter AI learning assistant! 🚀**
