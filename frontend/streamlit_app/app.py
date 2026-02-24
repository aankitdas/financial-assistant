import os
from typing import Any, Dict

import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="AI Financial Advisor Assistant", layout="wide")
st.title("AI Financial Advisor Assistant (Secure RAG MVP)")
st.caption("Free/open-source local RAG flow: upload docs → ask advisor questions → generate report")


def post_file(file) -> Dict[str, Any]:
    resp = requests.post(f"{BACKEND_URL}/api/upload", files={"file": (file.name, file.getvalue())}, timeout=120)
    resp.raise_for_status()
    return resp.json()


def ask(question: str, top_k: int = 4) -> Dict[str, Any]:
    resp = requests.post(f"{BACKEND_URL}/api/ask", json={"question": question, "top_k": top_k}, timeout=180)
    resp.raise_for_status()
    return resp.json()


def get_report(client_name: str) -> Dict[str, Any]:
    resp = requests.get(f"{BACKEND_URL}/api/report", params={"client_name": client_name}, timeout=60)
    resp.raise_for_status()
    return resp.json()


with st.sidebar:
    st.subheader("System")
    st.write(f"Backend URL: `{BACKEND_URL}`")
    if st.button("Check Health"):
        try:
            health = requests.get(f"{BACKEND_URL}/api/health", timeout=20).json()
            st.success(f"{health['status']} | model={health['model']}")
        except Exception as exc:
            st.error(f"Backend unavailable: {exc}")

left, right = st.columns(2)

with left:
    st.subheader("1) Upload Client Documents")
    file = st.file_uploader("Upload txt/csv/md", type=["txt", "csv", "md"])
    if file and st.button("Index Document"):
        with st.spinner("Indexing..."):
            result = post_file(file)
        st.success(f"Indexed {result['chunks_indexed']} chunks from {result['filename']}")

    st.subheader("2) Advisor Q&A")
    q = st.text_area("Ask a client portfolio question", placeholder="What liquidity risks are present in this portfolio?")
    k = st.slider("Top-k retrieved chunks", min_value=1, max_value=8, value=4)
    if st.button("Generate Answer") and q.strip():
        with st.spinner("Generating answer..."):
            out = ask(q, top_k=k)
        st.markdown("### Answer")
        st.write(out["answer"])
        st.markdown("### Retrieved Sources")
        for source in out["sources"]:
            st.markdown(f"- **{source['filename']}** ({source['score']:.3f}): {source['text'][:300]}...")

with right:
    st.subheader("3) Draft Client Report")
    client_name = st.text_input("Client name", value="Jane Doe")
    if st.button("Generate Report"):
        rep = get_report(client_name)
        st.code(rep["report"])

st.divider()
st.caption("Compliance note: this demo is educational and does not provide investment advice.")
