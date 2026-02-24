# Web Deployment Fallback (Render + HF Space UI)

## Backend on Render (free tier)
1. Create a new Web Service from this repo.
2. Root directory: `backend`
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add persistent disk mounted at `/opt/render/project/src/data` (optional but recommended).

## Streamlit on Hugging Face Space
1. Create Streamlit Space.
2. Upload `frontend/streamlit_app` files.
3. Set `BACKEND_URL` to Render backend URL.
4. Run end-to-end demo from browser.

## Security Next Steps
- Add auth for upload and query endpoints.
- Encrypt stored files and enforce client-level access controls.
- Add PII masking before logging payloads.
