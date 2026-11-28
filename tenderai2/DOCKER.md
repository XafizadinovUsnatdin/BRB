# Docker Setup

## 1. Prepare environment

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set at least:

```env
OPENROUTER_API_KEY=your_key_here
```

The default embedding model is:

```env
EMBEDDING_PROVIDER=local
LOCAL_EMBEDDING_MODEL=intfloat/multilingual-e5-base
EMBEDDING_DIM=768
EMBEDDING_VERSION=e5-base-v1
LOCAL_EMBEDDING_LOCAL_FILES_ONLY=true
```

## 2. Start PostgreSQL

```powershell
docker compose up -d db
```

## 3. Download embedding model

```powershell
docker compose --profile setup run --rm download-model
```

## 4. Backfill embeddings and build pgvector index

```powershell
docker compose --profile jobs run --rm reembed
```

This also refreshes `summary` text before embedding, so longer technical specifications are included.

## 5. Keep new rows embedded

```powershell
docker compose --profile worker up -d embedding-worker
```

## 6. Run the app

```powershell
docker compose --profile app run --rm app
```

## Optional: enable reranker

For a stronger but slower local reranker, edit `.env`:

```env
RERANKER_PROVIDER=local
RERANKER_MODEL=cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
RERANKER_LOCAL_FILES_ONLY=false
```

Download once:

```powershell
docker compose --profile setup run --rm download-model python -m embedding.download_model cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 --cross-encoder
```

Then set:

```env
RERANKER_LOCAL_FILES_ONLY=true
```

## Optional: move current database to another computer

On the old computer:

```powershell
docker exec tenderai-postgres pg_dump -U tenderai -d tenderai -Fc -f /tmp/tenderai.dump
docker cp tenderai-postgres:/tmp/tenderai.dump .\tenderai.dump
```

Move `tenderai.dump` to the new computer, then:

```powershell
docker compose up -d db
docker cp .\tenderai.dump tenderai-postgres:/tmp/tenderai.dump
docker exec tenderai-postgres pg_restore -U tenderai -d tenderai --clean --if-exists /tmp/tenderai.dump
```
