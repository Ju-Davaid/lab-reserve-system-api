"""公共依赖项（FastAPI Depends）。"""

from collections.abc import Iterator

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session as DBSession

from app.config import Settings, settings
from app.database import SessionLocal
from app.entity.user import User
from app.enums.response_code import ResponseCode
from app.enums.user_status import UserStatus
from app.exception.exceptions import BusinessException
from app.utils.jwt import decode_jwt_token


def get_settings() -> Iterator[Settings]:
    """注入应用配置。"""
    yield settings


def get_db() -> Iterator[DBSession]:
    """注入数据库会话。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")
def get_current_user(token: str = Depends(oauth2_scheme),db: DBSession = Depends(get_db)) -> User:
    """获取当前用户"""  

    payload = decode_jwt_token(token)
    user_id = payload["user_id"]
    user = db.query(User).filter(User.id == user_id).first()
    if not user:    
        raise BusinessException("用户不存在")
    if UserStatus.is_disabled(user.status):
        raise BusinessException("用户已被禁用")
    return user
   
