
import os
import json
import hashlib
import time

from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

from sklearn.metrics.pairwise import cosine_similarity

from studybuddy.loaders import load_all


# Configuration
PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "studybuddy_knowledge_20000"

EMBEDDING_MODEL = "gemini-embedding-001"

CHUNK_SIZE = 8000
CHUNK_OVERLAP = 300
BATCH_SIZE = 2
BATCH_DELAY = 15


# 1. Load Documents
def load_documents():
    return load_all()


# 2. Split Documents into Chunks
def split_docs(docs, chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    all_chunks = []

    for doc in docs:

        chunks = splitter.split_text(doc["content"])

        for chunk in chunks:
            all_chunks.append({
                "content": chunk,
                "metadata": doc["metadata"]
            })

    return all_chunks


# 3. Initialize Embeddings
def get_embeddings():

    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env file")

    return GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
        google_api_key=api_key
    )


# 4. Generate Embeddings
def generate_embeddings(texts):

    embeddings = get_embeddings()

    return embeddings.embed_documents(texts)


# 5. Calculate Similarity
def calculate_similarity(embeddings):

    return cosine_similarity(embeddings)


# 6. Generate Unique Chunk IDs
def generate_chunk_id(chunk):

    unique_data = json.dumps(
        {
            "content": chunk["content"],
            "metadata": chunk["metadata"]
        },
        sort_keys=True,
        default=str
    )

    return hashlib.sha256(
        unique_data.encode("utf-8")
    ).hexdigest()


# 7. Build ChromaDB Index
def build_index():

    print("\nInitializing ChromaDB...")

    embeddings = get_embeddings()

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )

    # Load documents
    docs = load_documents()

    print(f"Documents loaded: {len(docs)}")

    # Split documents
    chunks = split_docs(docs)

    print(f"Total chunks generated: {len(chunks)}")

    # Check existing chunk IDs
    existing_ids = set(vectorstore.get()["ids"])

    # Find chunks that are not indexed
    new_chunks = []
    new_ids = []

    for chunk in chunks:

        chunk_id = generate_chunk_id(chunk)

        if chunk_id not in existing_ids:

            new_chunks.append(
                Document(
                    page_content=chunk["content"],
                    metadata=chunk["metadata"]
                )
            )

            new_ids.append(chunk_id)

    print(f"Already indexed: {len(existing_ids)}")
    print(f"New chunks to index: {len(new_chunks)}")

    # Index in small batches
    for i in range(0, len(new_chunks), BATCH_SIZE):

        batch_docs = new_chunks[i:i + BATCH_SIZE]
        batch_ids = new_ids[i:i + BATCH_SIZE]

        vectorstore.add_documents(
            documents=batch_docs,
            ids=batch_ids
        )

        completed = min(i + BATCH_SIZE, len(new_chunks))

        print(
            f"Indexed {completed}/{len(new_chunks)} new chunks"
        )

        # Wait between requests
        if completed < len(new_chunks):
            time.sleep(BATCH_DELAY)

    print("\nIndexing completed!")

    print(
        "Total chunks stored:",
        vectorstore._collection.count()
    )

    return vectorstore


# 8. Get Retriever
def get_retriever(search_type="similarity", k=4):

    vectorstore = build_index()

    if search_type == "similarity":

        return vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )

    elif search_type == "mmr":

        return vectorstore.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": k,
                "fetch_k": max(k * 4, 20)
            }
        )

    else:

        raise ValueError(
            "search_type must be 'similarity' or 'mmr'"
        )


# 9. Main Experiment
if __name__ == "__main__":

    print("Starting StudyBuddy Knowledge Base...")

    db = build_index()

    print("\nChromaDB indexing completed!")

    print(
        "Total stored chunks:",
        db._collection.count()
    )