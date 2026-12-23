import os
from pypdf import PdfReader
import chromadb

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "citeguard_docs"


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> list[str]:
    """Split text into overlapping chunks so sentences aren't cut in half."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def ingest_pdf(pdf_path: str) -> int:
    """Read a PDF page by page, chunk it, and store in ChromaDB."""
    reader = PdfReader(pdf_path)
    filename = os.path.basename(pdf_path)

    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    documents = []
    metadatas = []
    ids = []

    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):
            chunk_id = f"{filename}_p{page_num}_c{i}"
            documents.append(chunk)
            metadatas.append({"source": filename, "page": page_num})
            ids.append(chunk_id)

    if documents:
        # upsert = update if exists, insert if new (safe to re-run!)
        collection.upsert(documents=documents, metadatas=metadatas, ids=ids)

    return len(documents)


if __name__ == "__main__":
    total = ingest_pdf("data/apextech_policy.pdf")
    print(f"Done! Stored {total} chunks in ChromaDB ({CHROMA_PATH}/).")