import bcrypt
from jose import jwt, ExpiredSignatureError, JWTError
from datetime import datetime, timedelta


class UserService:
    def hash_password(self, plain_password: str) -> str:
        hashed_password = bcrypt.hashpw(
            plain_password.encode("utf-8"), bcrypt.gensalt()
        )
        return hashed_password.decode("utf-8")

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"), hashed_password.encode("utf-8")
        )

    def create_jwt(self, username: str) -> str:
        payload = {
            "sub": username,
            "exp": datetime.utcnow() + timedelta(days=1),
        }
        return jwt.encode(payload, "secret-key", algorithm="HS256")
