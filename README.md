# COGNITIVE-X
Advanced document intelligence and GenAI assistant.

## Requirements
- Python 3.10+ recommended
- Gemini API key
- OCR (optional): Tesseract installed and configured; scanned-PDF OCR also requires `pdf2image` and Poppler. Install these optional dependencies if needed.

## Setup
1. Create a virtual environment.
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your Gemini API key.
4. Backend: `uvicorn backend.main:app --reload`
5. Frontend in another terminal: `streamlit run frontend/app.py`
6. Upload documents in the UI.

## API
- `/` and `/health`
- `/upload`
- `/documents`
- `DELETE /documents/{filename}`
- `/chat`

## Notes
- Retrieval uses dense vectors, BM25, RRF and Cross-Encoder reranking.
- HyDE and query expansion are LLM-assisted and may increase latency and API cost.
- The context compression function is extractive-by-prompt and may lose information; evaluate before relying on it.
- The arithmetic tool uses a restricted AST evaluator, not `eval`.
- OCR is optional and needs separately installed system software.
- Evaluation metrics are provided; fill the dataset with labeled relevant source pages to use them.
- This starter implementation is a portfolio prototype, not a production security or compliance system. Add authentication, authorization, rate limiting, file limits, tenant isolation and robust observability before public deployment.
