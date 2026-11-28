# vaqt bilan ishlash uchun (token expire vaqtini hisoblash)
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import base64
import hashlib

import bcrypt
from jose import jwt


# ========================
# CONFIG (XAVFSIZLIK)
# ========================

# SECRET_KEY — tokenni shifrlash uchun maxfiy kalit
# ❗ productionda .env faylga chiqariladi
SECRET_KEY = "super-secret-key"

# JWT algoritmi (HS256 — eng keng ishlatiladigan)
ALGORITHM = "HS256"

# Token qancha vaqt amal qiladi (30 minut)
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# ========================
# PASSWORD HASH CONFIG
# ========================

_BCRYPT_ROUNDS = 12


def _bcrypt_input(password: str) -> bytes:
    """
    bcrypt 5.0.0+ da 72 baytdan uzun input uchun `ValueError` qaytaradi.

    Shuni oldini olish uchun bcryptning o'z hujjatlaridagi tavsiya bo'yicha
    passwordni `SHA256 -> base64` qilib bcryptga beramiz (doim < 72 bytes).
    """
    password_bytes = password.encode("utf-8")
    digest = hashlib.sha256(password_bytes).digest()
    return base64.b64encode(digest)


def hash_password(password: str) -> str:
    """
    Oddiy passwordni hash qilib beradi.
    """
    salt = bcrypt.gensalt(rounds=_BCRYPT_ROUNDS)
    hashed = bcrypt.hashpw(_bcrypt_input(password), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Login paytida passwordni tekshiradi.

    Eslatma: eski DBda passlib orqali raw password bilan yaratilgan hashlar
    bo'lishi mumkin. Shuning uchun avval yangi (pre-hash) usulni, keyin
    fallback sifatida raw password tekshiruvini ham sinab ko'ramiz.
    """
    hashed_bytes = hashed_password.encode("utf-8")

    try:
        if bcrypt.checkpw(_bcrypt_input(plain_password), hashed_bytes):
            return True
    except ValueError:
        return False

    # legacy fallback (passlib/bcrypt eski hashlar uchun)
    try:
        raw = plain_password.encode("utf-8")
        if len(raw) > 72:
            raw = raw[:72]
        return bcrypt.checkpw(raw, hashed_bytes)
    except ValueError:
        return False


# ========================
# JWT TOKEN YARATISH
# ========================

def create_access_token(data: dict) -> str:
    """
    JWT token yaratadi.
    """
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
