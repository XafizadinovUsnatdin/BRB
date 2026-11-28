from __future__ import annotations

from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.config import get_settings
from app.routes.chat import router as chat_router

app = FastAPI(title="RAG Chatbot")
app.add_middleware(SessionMiddleware, secret_key=get_settings().SECRET_KEY)
app.include_router(chat_router)

