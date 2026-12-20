import datetime
from typing import Any

import jwt

from app.config import settings


def create_jwt_token(user_id: str) -> str:
    """创建JWT令牌


    Args:
        user_id (str): 用户ID，用于在JWT中标识用户

    Returns:
        JWT令牌
    """
    expiredAt = datetime.datetime.now() + datetime.timedelta(
        hours=settings.jwt_token_expire_hours
    )
    payload = {
        "user_id": user_id,
        "exp": expiredAt,
    }
    return jwt.encode(
        payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm
    )


def decode_jwt_token(token: str) -> dict[str,Any]:
    """解码JWT令牌
    Args:
        token (str): JWT令牌，用于验证用户身份

    Returns:
        包含用户信息的字典
    """
    payload = jwt.decode(
        token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm]
    )
    return payload
