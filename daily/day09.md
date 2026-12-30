# Day 09 – Document Chunking & Text Embeddings 🚀

## 🎯 Objective

Today, I explored how AI processes large documents by breaking them into smaller pieces and converting text into numerical representations called **embeddings**.

I also learned how to compare the meaning of different sentences using cosine similarity.

These concepts are important building blocks of **RAG (Retrieval-Augmented Generation)**.

## 📂 1. Loading Documents

Loaded PDF documents from the `daily/data` folder using the existing document loader.

- Total documents loaded: **3**
- Extracted text from PDF files.
- Stored document names and other source details as metadata.

## ✂️ 2. Splitting Documents into Chunks

Used LangChain's `RecursiveCharacterTextSplitter` to break large documents into smaller text sections called chunks.

I experimented with three different chunk sizes:

| Chunk Size | Total Chunks |
|---|---:|
| 300 | 7,683 |
| 1000 | 1,673 |
| 2000 | 786 |

### What I Observed

- **Small chunks:** Create more sections and capture information in greater detail.
- **Large chunks:** Create fewer sections and preserve more surrounding context.
- **Chunk size matters:** It affects the number of embeddings generated and how much information is available during retrieval.

## 🧠 3. Generating Text Embeddings

Used Google's Gemini embedding model:

`gemini-embedding-001`

I converted six sample sentences into numerical vectors to understand how AI represents text.

**Sentences used in the experiment:**

1. Machine learning helps computers learn from data.
2. AI enables machines to perform intelligent tasks.
3. Deep learning uses neural networks.
4. Python is a popular programming language.
5. Data science involves analyzing information.
6. Neural networks are inspired by the human brain.

Each sentence was converted into an embedding that captures its semantic meaning.

## 📊 4. Measuring Semantic Similarity

Used `cosine_similarity` from `sklearn.metrics.pairwise` to compare the generated sentence embeddings.

The experiment produced a **6 × 6 similarity matrix**.

### Key Observations

| Sentence Comparison | Similarity Score |
|---|---:|
| Deep Learning & Neural Networks | 0.923 |
| Machine Learning & AI | 0.896 |
| Machine Learning & Deep Learning | 0.892 |
| Python & Data Science | 0.813 |

### What Did I Learn?

- Higher cosine similarity means two sentences have more similar semantic representations.
- AI, Machine Learning, and Deep Learning sentences showed strong relationships.
- Embeddings help computers understand relationships between text beyond exact keyword matching.

## 🛠️ 5. Technologies Used

- Python
- LangChain
- Google Gemini Embeddings
- Scikit-learn
- Recursive Character Text Splitter
- PyPDF

## 📁 6. Project Files

| File | Description |
|---|---|
| `studybuddy/kb.py` | Handles document loading, text chunking, embedding generation, and cosine similarity. |
| `daily/day09.md` | Contains experiment details and observations. |

## 💡 7. Key Learnings

- Learned how to split large documents into smaller chunks.
- Understood how chunk size affects document processing.
- Explored how text is converted into numerical embeddings.
- Learned how cosine similarity compares the meaning of sentences.
- Understood how embeddings help in semantic search and information retrieval.

## 🏁 Conclusion

Successfully completed another important step in building **StudyBuddy – My AI-Powered Learning Assistant!**

Today, I learned how documents are split into manageable chunks, how text becomes numerical vectors, and how AI can identify similarities between different sentences.

These concepts will help me build a smarter document search system where users can find relevant information based on meaning rather than just matching keywords.

**One more step towards building a RAG-powered AI assistant! 🚀**