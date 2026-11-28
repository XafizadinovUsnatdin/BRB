from __future__ import annotations

import json
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import StreamingResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import get_session
from app.services.chat import build_prompt, rerank_chunks, retrieve_chunks
from app.services.direct_answer import maybe_direct_answer
from app.services.extractive_answer import extractive_answer
from app.services.groundedness import is_grounded_answer
from app.services.llm import generate_response
from app.services.vectorize import generate_embedding

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
router = APIRouter()

_sessions: dict[str, list[dict]] = {}


class ChatMessage(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


@router.get("/chat")
def chat_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="chat.html",
        context={"request": request},
    )


@router.post("/api/chat")
def chat_send(
    body: ChatMessage,
    request: Request,
    session: Session = Depends(get_session),
):
    question = body.message.strip()

    embedding = generate_embedding(question, task="query")
    if embedding is None:
        raise HTTPException(status_code=503, detail="Embedding service unavailable")
    chunks = retrieve_chunks(session, question, embedding)

    direct = maybe_direct_answer(question, chunks)
    if direct:
        sid = request.session.get("chat_id", str(uuid.uuid4()))
        request.session["chat_id"] = sid
        history = _sessions.get(sid, [])

        def event_stream():
            full_response: list[str] = []
            for part in [direct[i : i + 4] for i in range(0, len(direct), 4)]:
                full_response.append(part)
                yield f"data: {json.dumps({'token': part}, ensure_ascii=False)}\n\n"

            answer = "".join(full_response)
            history.append({"role": "user", "content": question})
            history.append({"role": "assistant", "content": answer})
            _sessions[sid] = history[-20:]

            sources = [
                {"title": c.get("title") or "", "url": c.get("url") or "", "similarity": round(float(c.get("similarity") or 0.0), 4)}
                for c in chunks
            ]
            yield f"data: {json.dumps({'done': True, 'sources': sources}, ensure_ascii=False)}\n\n"

        return StreamingResponse(event_stream(), media_type="text/event-stream")

    if not chunks:
        not_found = (
            "Информация не найдена в базе знаний."
            if any("\u0400" <= ch <= "\u04FF" for ch in question)
            else "Ma'lumot bazada topilmadi."
        )

        def event_stream():
            for part in [not_found[i : i + 4] for i in range(0, len(not_found), 4)]:
                yield f"data: {json.dumps({'token': part}, ensure_ascii=False)}\n\n"
            yield f"data: {json.dumps({'done': True, 'sources': []}, ensure_ascii=False)}\n\n"

        return StreamingResponse(event_stream(), media_type="text/event-stream")

    chunks = rerank_chunks(chunks, question)

    sid = request.session.get("chat_id", str(uuid.uuid4()))
    request.session["chat_id"] = sid
    history = _sessions.get(sid, [])

    messages = build_prompt(chunks, question, history)

    settings = get_settings()
    not_found = (
        "Информация не найдена в базе знаний."
        if any("\u0400" <= ch <= "\u04FF" for ch in question)
        else "Ma'lumot bazada topilmadi."
    )

    generation_mode = (settings.RAG_GENERATION_MODE or "auto").lower().strip()
    use_llm = generation_mode == "llm" or (generation_mode == "auto" and bool(settings.OPENROUTER_API_KEY))
    if use_llm:
        try:
            answer_text = generate_response(messages, temperature=settings.RAG_TEMPERATURE)
            if not is_grounded_answer(answer_text, chunks):
                answer_text = extractive_answer(question, chunks) or answer_text
        except Exception:
            answer_text = extractive_answer(question, chunks) or not_found
    else:
        answer_text = extractive_answer(question, chunks) or not_found

    def event_stream():
        for part in [answer_text[i : i + 4] for i in range(0, len(answer_text), 4)]:
            yield f"data: {json.dumps({'token': part}, ensure_ascii=False)}\n\n"

        history.append({"role": "user", "content": question})
        history.append({"role": "assistant", "content": answer_text})
        _sessions[sid] = history[-20:]

        sources = [
            {"title": c.get("title") or "", "url": c.get("url") or "", "similarity": round(c["similarity"], 4)}
            for c in chunks
        ]
        yield f"data: {json.dumps({'done': True, 'sources': sources}, ensure_ascii=False)}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


@router.post("/api/chat/clear")
def chat_clear(request: Request):
    sid = request.session.get("chat_id")
    if sid:
        _sessions.pop(sid, None)
    return {"status": "ok"}
