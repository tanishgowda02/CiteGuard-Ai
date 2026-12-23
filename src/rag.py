import os
from dotenv import load_dotenv
from google import genai
import chromadb

load_dotenv()

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "citeguard_docs"
MODEL_NAME = "gemini-3.5-flash-lite"

def _get_api_key() -> str | None:
    key = os.getenv("GEMINI_API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets.get("GEMINI_API_KEY")
    except Exception:
        return None


client = genai.Client(api_key=_get_api_key())
chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)


def retrieve_chunks(question: str, top_k: int = 3) -> list[dict]:
    """Find the top_k most relevant chunks from ChromaDB."""
    collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)
    results = collection.query(query_texts=[question], n_results=top_k)

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]

    chunks = []
    for doc, meta in zip(docs, metas):
        chunks.append({
            "text": doc,
            "source": meta.get("source", "unknown"),
            "page": meta.get("page", "?"),
        })
    return chunks


def ask_citeguard(question: str, top_k: int = 3) -> dict:
    """Retrieve matching chunks and generate a strictly cited answer."""
    chunks = retrieve_chunks(question, top_k=top_k)

    if not chunks:
        return {
            "answer": "Not found in the provided documents.",
            "sources": [],
        }

    context = "\n\n".join(
        f"[Source: {c['source']}, Page {c['page']}]\n{c['text']}"
        for c in chunks
    )

    prompt = f"""You are CiteGuard, a strict document QA assistant.
Answer the question using ONLY the context provided below.
Rules:
1. Cite the exact page number inline like [Page X] after every factual claim.
2. If the answer is not directly supported by the context, reply EXACTLY with:
   Not found in the provided documents.
3. Do not guess or use outside knowledge.

Context:
{context}

Question: {question}
Answer:"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    return {
        "answer": (response.text or "").strip(),
        "sources": chunks,
    }


if __name__ == "__main__":
    test_q = "How many days of annual paid leave do employees get?"
    result = ask_citeguard(test_q)
    print(f"Q: {test_q}\n")
    print(f"A: {result['answer']}\n")
    print("Retrieved Pages:", [s["page"] for s in result["sources"]])