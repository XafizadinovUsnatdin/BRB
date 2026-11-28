# Backend (FastAPI) uchun Docker image.
# Maqsad: backend kodga tegmasdan konteynerda ishga tushirish.
FROM python:3.13-slim

# Image ichidagi ishchi papka
WORKDIR /app

# Python runtime sozlamalari:
# - `.pyc` yozmasin
# - stdout/stderr buffer qilmasin (loglar darhol chiqsin)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Avval dependency'larni copy/install qilamiz (Docker layer cache uchun)
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Backend source kod
COPY app /app/app

# Uvicorn porti (compose/ports uchun)
EXPOSE 8000

# Uvicorn 0.0.0.0 da listen qiladi, shunda container porti hostga publish bo'ladi
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
