# Day 10 – Vector Database & Semantic Search 🚀

## 🎯 Objective

Today, I learned how to store document embeddings in a vector database and retrieve relevant information using semantic search.

As part of **StudyBuddy**, I implemented ChromaDB with Google Gemini Embeddings to make document-based question answering more effective.

## 🛠️ What I Implemented

- **ChromaDB:** Stored document embeddings in a vector database.
- **Gemini Embeddings:** Used `gemini-embedding-001` to convert text chunks into numerical vectors.
- **Persistent Storage:** Saved the vector database locally in the `chroma_db` directory.
- **Duplicate Prevention:** Generated unique chunk IDs using SHA-256 hashing to avoid indexing the same content multiple times.
- **Metadata Tracking:** Stored source document names and page numbers for easy reference.
- **Semantic Retrieval:** Implemented similarity search and Maximum Marginal Relevance (MMR) to find relevant content.

## 🔍 Testing Semantic Search

I tested the retrieval system with five questions across AI, Machine Learning, and Deep Learning documents.

| # | Question | Source | Page |
|---|---|---|---:|
| 1 | What is an intelligent agent in AI? | Introduction to AI.pdf | 3 |
| 2 | What are the characteristics of a rational agent? | Introduction to AI.pdf | 3 |
| 3 | What is supervised learning? | Introduction to ML.pdf | 117 |
| 4 | How does unsupervised learning work? | Introduction to ML.pdf | 141 |
| 5 | What is deep learning and how are neural networks used? | Introduction to DL.pdf | 2 |

**Result:** All five questions returned relevant information with the correct source and page references.

## 📊 Retrieval Evaluation

I manually verified the results of all five test questions.

- Total questions tested: 5
- Relevant results: 5
- Verification rate: **100%**

## ⚖️ Similarity Search vs. MMR

To understand the difference between both retrieval methods, I tested them using the question:

**"What is supervised learning?"**

| Search Method | Top K | Retrieved Pages |
|---|---:|---|
| Similarity | 2 | 117, 134 |
| Similarity | 6 | 117, 134, 123, 118, 153, 124 |
| MMR | 2 | 117, 139 |
| MMR | 6 | 117, 134, 123, 149, 131, 139 |

### Key Observations

**1. Similarity Search**
- Finds chunks that are most closely related to the query.
- Prioritizes relevance based on similarity scores.
- Increasing the number of results provides more supporting information.

**2. Maximum Marginal Relevance (MMR)**
- Balances relevance with content diversity.
- Reduces repetitive results.
- Helps retrieve different but useful perspectives from the documents.

## 💡 Key Learnings

- Understood how vector databases store and retrieve document embeddings.
- Learned how semantic search finds information based on meaning rather than exact keywords.
- Explored persistent vector storage using ChromaDB.
- Understood the importance of metadata for tracking document sources.
- Compared similarity search with MMR and learned when each approach is useful.

## 🏁 Conclusion

Successfully built a persistent vector database using **ChromaDB and Google Gemini Embeddings**.

The retrieval system identified relevant information from multiple documents and returned source references with page numbers.

This is another important step towards building **StudyBuddy – an AI-powered learning assistant** that can answer questions directly from uploaded study materials.

**Next Step:** Continue improving StudyBuddy by connecting document retrieval with an LLM to generate context-aware answers.