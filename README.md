# AI Financial Advisor Assistant with Secure RAG

A from-scratch, free/open-source project demonstrating a **GenAI + RAG workflow** for financial advisors:
- Upload client documents
- Retrieve relevant facts safely
- Generate advisor answers, risk notes, and report drafts
- Log prompts/results for audit

## Stack
- **Backend**: FastAPI (Python)
- **RAG**: local chunking + TF-IDF retrieval + open-source generation (`flan-t5-small`)
- **Frontend**: Streamlit (fast MVP + Hugging Face friendly)
- **Infra**: Docker Compose + Postgres/pgvector container scaffold

## Architecture (MVP)
1. User uploads file via Streamlit.
2. Streamlit calls FastAPI `/api/upload`.
3. Backend chunks and indexes text into local vector matrix.
4. Advisor asks question via `/api/ask`.
5. Backend retrieves top chunks and uses open-source model to generate answer.
6. Backend appends audit events to `data/audit_log.jsonl`.

## Local Run (Docker)
```bash
./scripts/run_local.sh
```

- Streamlit: http://localhost:8501
- FastAPI docs: http://localhost:8000/docs

## Local Run (without Docker)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

# in another terminal
cd frontend/streamlit_app
pip install -r requirements.txt
BACKEND_URL=http://localhost:8000 streamlit run app.py
```

## Tests
```bash
cd backend
PYTHONPATH=. pytest -q
```

## Hugging Face Space
See `docs/deployment-hf-space.md` for the preferred demo route.

## Compliance Note
This project is for demonstration purposes only and does not provide investment advice.
