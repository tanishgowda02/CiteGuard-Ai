# 🛡️ CiteGuard — Grounded PDF RAG & Citation Assistant

A Retrieval-Augmented Generation (RAG) system that ingests PDFs, stores overlapping page-tagged chunks in **ChromaDB**, and answers questions using **Google Gemini** strictly with inline **`[Page X]` citations** and a **refusal guardrail** when answers aren't present in the document.

## ✨ Features
- **PDF Ingestion & Chunking (`src/ingest.py`):** Extracts text page-by-page using `pypdf`, splits into overlapping chunks (`500` chars / `100` overlap), and tags each chunk with source filename & page metadata.
- **Vector Search & Grounded Generation (`src/rag.py`):** Queries **ChromaDB** for top-k chunks and prompts `gemini-3.5-flash-lite` to cite `[Page X]` after every claim or reply `Not found in the provided documents.`
- **FastAPI REST Backend (`src/api.py`):** Exposes `/health`, `/ask`, and `/upload` endpoints with Pydantic validation and auto-generated Swagger docs at `/docs`.
- **Streamlit Web UI (`streamlit_app.py`):** Upload PDFs, tune `top_k`, ask questions, and inspect exact retrieved source chunks.
- **Automated Evaluation (`evals/run_eval.py`):** 8-question benchmark testing factual accuracy, page citations, and out-of-scope refusal guardrails.

## 📊 Evaluation Results
Ran `python evals/run_eval.py` on `data/apextech_policy.pdf`:
- **Final Score:** **8/8 (100%)**
  - 6/6 in-document questions answered accurately with exact `[Page X]` citations
  - 2/2 out-of-scope trick questions cleanly refused (`Not found in the provided documents.`)

## 🛠️ Tech Stack
- **Language:** Python 3.12
- **LLM:** Google Gemini API (`google-genai`)
- **Vector DB:** ChromaDB
- **PDF Parsing:** `pypdf`
- **API:** FastAPI + Uvicorn + Pydantic v2
- **UI:** Streamlit

## 🚀 Run Locally
1. `python3 -m venv .venv`
2. `source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. Add `GEMINI_API_KEY=your_key_here` to `.env`
5. `python src/ingest.py`
6. `python -m streamlit run streamlit_app.py`

## Run with Docker (FastAPI Backend)

You can run the CiteGuard FastAPI backend inside a container without installing Python dependencies locally.

### 1. Build the image
```bash
docker build -t citeguard-api .
```

### 2. Run the container
Make sure your `.env` file contains `GEMINI_API_KEY=...`, then run:
```bash
docker run --rm -p 8000:8000 --env-file .env citeguard-api
```

### 3. Verify endpoints
- Health check: `http://127.0.0.1:8000/health`
- Interactive Swagger docs: `http://127.0.0.1:8000/docs` (`GET /health`, `POST /ask`, `POST /upload`)

> **Note:** `.dockerignore` excludes `.env`, `.venv/`, and local `chroma_db/` so secrets and local files are never baked into the image.