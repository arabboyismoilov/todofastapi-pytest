from jose import jwt
from datetime import datetime, timezone, timedelta
from app.core.config import settings
from passlib.hash import pbkdf2_sha256


def create_access_token(user_id: int, time_delta_minutes=30):
    to_encode = {
        "user_id": user_id,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=time_delta_minutes)
    }

    return jwt.encode(to_encode, settings.JWT_SECRET_KEY, settings.JWT_ALGO)


def hash_password(plain_text):
    return pbkdf2_sha256.hash(plain_text)


def verify_password(plaint_text, hashed_password):
    return pbkdf2_sha256.verify(plaint_text, hashed_password)