import os
import shutil
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

from src.ingest import ingest_pdf
from src.rag import ask_citeguard

app = FastAPI(title="CiteGuard RAG API", version="1.0.0")


class QuestionRequest(BaseModel):
    question: str
    top_k: int = 3


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(payload: QuestionRequest):
    return ask_citeguard(payload.question, top_k=payload.top_k)


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    os.makedirs("data", exist_ok=True)
    save_path = os.path.join("data", file.filename)

    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    chunks_stored = ingest_pdf(save_path)
    return {
        "filename": file.filename,
        "chunks_stored": chunks_stored,
    }