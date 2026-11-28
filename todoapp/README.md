# TodoApp (FastAPI + Postgres + Frontend) — Docker

## Ishga tushirish

0) (Ixtiyoriy) `.env` sozlash:

- `copy .env.example .env`

1) `d:\BRB\todoapp` ichida:

`docker compose up --build`

2) Brauzer:

- Frontend: `http://127.0.0.1:3000`
- Backend (Swagger): `http://127.0.0.1:8000/docs`

## To‘xtatish

- Containerlarni to‘xtatish: `docker compose down`
- DB volume bilan birga tozalash: `docker compose down -v`

## Qisqa izoh

- Frontend Nginx orqali serve qilinadi va `/api/*` so‘rovlarini backend’ga proxy qiladi (`todoapp/frontend/nginx.conf`).
- Backend Docker ichida DB’ga `DATABASE_URL` env var orqali ulanadi (`todoapp/app/database.py`).
