# RAG Chatbot (FastAPI + Postgres)

Minimal end-to-end RAG demo:

1) Scrape web pages → normalize → chunk → embed → store in PostgreSQL
2) User question → embed → hybrid search (dense + lexical) → (optional rerank) → LLM answer (Ollama or OpenRouter)

## Quick start (Windows PowerShell)

1) Install deps into the local venv:

```powershell
.\venv\Scripts\python -m pip install -r requirements.txt
```

2) Create database (run in `psql`):

```sql
CREATE DATABASE rag_chatbot;
\c rag_chatbot
CREATE SCHEMA IF NOT EXISTS wde;
```

3) Create tables:

```powershell
.\venv\Scripts\python create_tables.py
```

4) Configure `.env` (copy `.env.example` → `.env` and edit).

5) Run the app:

```powershell
.\venv\Scripts\python -m uvicorn app.main:app --reload --port 8000
```

Open `http://127.0.0.1:8000/chat`.

Notes:
- By default (`RAG_GENERATION_MODE=auto`) the app returns extractive answers unless `OPENROUTER_API_KEY` is set.
- Set `RAG_GENERATION_MODE=llm` to force LLM generation (requires a capable `CHAT_MODEL`).

## Ollama troubleshooting

- If `/api/embed` or `/api/chat` returns `model failed to load`, restart Ollama (Windows PowerShell): `Get-Process ollama -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Process -WindowStyle Hidden ollama -ArgumentList 'serve'`
- First request can be slow while the model loads; the next requests are fast.

## Ingest pages

Add pages to the DB and ingest them:

```powershell
.\venv\Scripts\python scripts/add_site_and_pages.py --site-name "My Site" --base-url "https://example.com" --page "Home|/|"
.\venv\Scripts\python scripts/ingest_pages.py
```

Notes:
- `--page` format: `PageName|RelativeUrl|OptionalCssSelector`
- `ingest_pages.py` stores extracted text, chunks, and embeddings.

## BRB Bank (seed + ingest)

Seed target pages from BRB's public site map and ingest them (safe to re-run; already ingested pages are skipped):

```powershell
.\venv\Scripts\python scripts/seed_brb_pages.py
.\venv\Scripts\python scripts/ingest_pages.py
```
