import os
import streamlit as st

from src.ingest import ingest_pdf
from src.rag import ask_citeguard

st.set_page_config(page_title="CiteGuard — Grounded PDF RAG", page_icon="🛡️", layout="centered")

st.title("🛡️ CiteGuard")
st.caption("Upload PDFs and ask questions — strictly grounded with exact [Page X] citations and refusal guardrails.")

# --- Sidebar: Upload PDF ---
with st.sidebar:
    st.header("📄 Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    if uploaded_file is not None:
        os.makedirs("data", exist_ok=True)
        save_path = os.path.join("data", uploaded_file.name)
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        if st.button("Ingest PDF into ChromaDB", use_container_width=True):
            with st.spinner("Chunking and indexing PDF..."):
                chunks = ingest_pdf(save_path)
            st.success(f"Indexed {chunks} chunks from {uploaded_file.name}!")

    st.divider()
    top_k = st.slider("Retrieved chunks (top_k)", min_value=1, max_value=6, value=3)
    st.caption("Default document already loaded: `apextech_policy.pdf`")

# --- Main Area: Ask a Question ---
question = st.text_input(
    "Ask a question about your documents:",
    placeholder="e.g., How many days of annual paid leave do employees get?",
)

if st.button("Ask CiteGuard", type="primary") and question.strip():
    with st.spinner("Searching documents and generating cited answer..."):
        result = ask_citeguard(question.strip(), top_k=top_k)

    st.subheader("Answer")
    if "not found in the provided documents" in result["answer"].lower():
        st.warning(result["answer"])
    else:
        st.info(result["answer"])

    with st.expander("🔍 View Retrieved Source Chunks"):
        for i, src in enumerate(result["sources"], start=1):
            st.markdown(f"**Chunk {i} — `{src['source']}` (Page {src['page']})**")
            st.code(src["text"], language=None)