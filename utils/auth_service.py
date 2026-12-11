from utils.config import settings
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

import bcrypt
from fastapi import HTTPException, status
from jose import JWTError, jwt


if not settings.SECRET_KEY:
    raise RuntimeError("SECRET_KEY não foi configurada.")


class AuthService:
    def __init__(self, database: Optional[Any] = None, dao_class: Optional[Any] = None):
        self.database = database
        self.dao_class = dao_class
        self.dao = dao_class(database) if (database is not None and dao_class is not None) else None

    @staticmethod
    def hash_password(password: str) -> str:
        password_bytes = password.encode("utf-8")
        hashed_bytes = bcrypt.hashpw(
            password_bytes,
            bcrypt.gensalt(rounds=12),
        )
        return hashed_bytes.decode("utf-8")

    @staticmethod
    def verify_password(password: str, stored_hash: str) -> bool:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            stored_hash.encode("utf-8"),
        )

    @staticmethod
    def create_token(
        user_id: int,
        token_duration: timedelta = timedelta(minutes=settings.TOKEN_EXPIRE_MINUTES),
        token_type: str = "access",
    ) -> str:
        now = datetime.now(timezone.utc)
        token_json = {
            "sub": str(user_id),
            "type": token_type,
            "exp": now + token_duration,
            "iat": now,
        }
        return jwt.encode(token_json, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    @staticmethod
    def decode_token_user_id(token: str, expected_type: str = "access") -> int:
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido, expirado ou utilizador inexistente.",
            headers={"WWW-Authenticate": "Bearer"},
        )
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
            if payload.get("type") != expected_type:
                raise credentials_exception

            sub = payload.get("sub")
            if sub is None:
                raise credentials_exception

            return int(str(sub))
        except (JWTError, TypeError, ValueError):
            raise credentials_exception

    def verify_token(self, token: str, expected_type: str = "access"):
        user_id = self.decode_token_user_id(token, expected_type=expected_type)

        if self.dao is None:
            raise RuntimeError("DAO não inicializado para consulta na base de dados.")

        user = self.dao.find_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token inválido, expirado ou utilizador inexistente.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Utilizador desactivado.",
            )

        return user
