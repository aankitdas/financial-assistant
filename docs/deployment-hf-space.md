# Hugging Face Space Deployment (Preferred)

## Recommended Space Type
- **SDK**: Streamlit
- **Hardware**: CPU Basic (free)
- **Python**: 3.10+

## Files Needed in Space
Copy these paths into your Space repository:
- `frontend/streamlit_app/app.py`
- `frontend/streamlit_app/requirements.txt`

For full backend features, also include backend and run two-process architecture via Docker Space. For simpler free demo, run API separately (Render/local) and set `BACKEND_URL` in Space variables.

## Environment Variables
- `BACKEND_URL` = public URL of FastAPI backend (example: `https://<your-backend>.onrender.com`)

## Startup Command (Streamlit SDK)
Hugging Face will auto-run:
```bash
streamlit run app.py --server.port 7860 --server.address 0.0.0.0
```

## Demo Script for Interview
1. Upload `demo_data/sample_client_portfolio.txt`.
2. Ask: "Summarize concentration and liquidity risk."
3. Ask: "Draft a short client update email."
4. Generate report and discuss audit logging in backend.

## Cost Notes
- All components can be run with free/open-source models.
- CPU latency is higher; keep prompts concise for faster demos.
