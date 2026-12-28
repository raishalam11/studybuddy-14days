# pip install langchain-community pypdf beautifulsoup4
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

pdf_pages = PyPDFLoader("data/my_notes.pdf").load()   # one Document per page
web_docs = WebBaseLoader("https://en.wikipedia.org/wiki/Large_language_model").load()
print(len(pdf_pages), pdf_pages[0].metadata)

prompt = ChatPromptTemplate.from_template("Summarise for a beginner in 5 bullets:\n\n{text}")
summarise = prompt | get_llm() | StrOutputParser()

# Stuff: everything in one prompt (short text only)
print(summarise.invoke({"text": web_docs[0].page_content[:8000]}))

# Map-reduce: summarise each page, then summarise the summaries
page_summaries = summarise.batch([{"text": p.page_content} for p in pdf_pages])
print(summarise.invoke({"text": "\n\n".join(page_summaries)}))