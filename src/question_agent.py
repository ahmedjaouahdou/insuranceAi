from langchain_text_splitters import RecursiveCharacterTextSplitter
from rank_bm25 import BM25Okapi

from llm import get_main_llm

llm = get_main_llm()


# -----------------------------
# Load and split documents
# -----------------------------
def load_documents():
    files = [
        "documents/tariffs.txt",
        "documents/claims.txt",
        "documents/faq.txt",
    ]

    text = ""

    for f in files:
        with open(f, "r", encoding="utf8") as file:
            text += file.read() + "\n"

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=50,
    )

    return splitter.split_text(text)


chunks = load_documents()

# Tokenize chunks for BM25
tokenized = [chunk.lower().split() for chunk in chunks]

bm25 = BM25Okapi(tokenized)


# -----------------------------
# Answer user question using retrieval
# -----------------------------
def answer_question(question):
    # Retrieve top matching chunks
    docs = bm25.get_top_n(
        question.lower().split(),
        chunks,
        n=3,
    )

    context = "\n\n".join(docs)

    prompt = f"""
You are an insurance customer support assistant.
Use ONLY the information below.

Context:
{context}

Question:
{question}

Answer politely and clearly.
"""

    response = llm.invoke(prompt)
    return response.content