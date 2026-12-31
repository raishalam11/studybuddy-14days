
from typing import Any, Dict, List

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.kb import get_retriever
from llm import llm


# ============================================================
# 1. RAG PROMPT TEMPLATE
# ============================================================

RAG_PROMPT = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, an AI learning assistant.

    Your task is to answer the user's question using ONLY the
    information provided in the retrieved context.

    Follow these rules strictly:
    1. Do not use external knowledge or assumptions.
    2. If the answer cannot be found in the context, respond
       exactly with: I don't know
    3. Never fabricate information, facts, or sources.
    4. Provide clear, accurate, and student-friendly answers.
    5. Use the provided source information when explaining
       your answer.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
)


# ============================================================
# 2. INITIALIZE RAG CHAIN
# ============================================================

# Build the processing pipeline once and reuse it for every query.
# This avoids unnecessary chain initialization.

rag_chain_pipeline = RAG_PROMPT | llm | StrOutputParser()


# ============================================================
# 3. FORMAT RETRIEVED DOCUMENTS
# ============================================================

def format_documents(documents: List[Document]) -> str:
    """
    Convert retrieved documents into a structured context string.

    Each document includes:
        - Source information
        - Page number
        - Document content

    Args:
        documents: List of retrieved LangChain Document objects.

    Returns:
        A formatted string containing all document information.
    """

    context_parts = []

    for document in documents:

        # Extract source metadata with fallback values.
        source = document.metadata.get("source", "Unknown source")
        page = document.metadata.get("page", "Unknown page")

        # Format document content with its metadata.
        formatted_document = (
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}"
        )

        context_parts.append(formatted_document)

    # Combine all documents into a single context string.
    return "\n\n".join(context_parts)


# ============================================================
# 4. MAIN RAG FUNCTION
# ============================================================

def rag_chain(question: str, k: int = 4) -> Dict[str, Any]:
    """
    Retrieve relevant documents and generate an answer using an LLM.

    Workflow:
        1. Initialize the document retriever.
        2. Retrieve the most relevant documents.
        3. Format retrieved documents into context.
        4. Pass the context and question to the LLM.
        5. Return the generated answer and source documents.

    Args:
        question: User's input question.
        k: Number of relevant documents to retrieve.

    Returns:
        A dictionary containing:
            - answer: Generated response from the LLM.
            - sources: Retrieved source documents.

    Raises:
        ValueError: If the question is empty or k is invalid.
        Exception: Propagates retrieval or LLM execution errors.
    """

    # --------------------------------------------------------
    # Step 1: Validate user input
    # --------------------------------------------------------

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if k < 1:
        raise ValueError("The number of retrieved documents must be at least 1.")

    # --------------------------------------------------------
    # Step 2: Initialize the document retriever
    # --------------------------------------------------------

    retriever = get_retriever(
        search_type="similarity",
        k=k
    )

    # --------------------------------------------------------
    # Step 3: Retrieve relevant documents
    # --------------------------------------------------------

    documents = retriever.invoke(question)

    # Handle cases where no relevant documents are found.
    if not documents:
        return {
            "answer": "I don't know",
            "sources": []
        }

    # --------------------------------------------------------
    # Step 4: Prepare context from retrieved documents
    # --------------------------------------------------------

    context = format_documents(documents)

    # --------------------------------------------------------
    # Step 5: Generate an answer using the RAG pipeline
    # --------------------------------------------------------

    answer = rag_chain_pipeline.invoke(
        {
            "context": context,
            "question": question
        }
    )

    # --------------------------------------------------------
    # Step 6: Return the answer and source documents
    # --------------------------------------------------------

    return {
        "answer": answer,
        "sources": documents
    }
