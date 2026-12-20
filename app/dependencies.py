"""公共依赖项（FastAPI Depends）。"""

from collections.abc import Iterator

from sqlalchemy.orm import Session as DBSession

from app.config import Settings, settings
from app.database import SessionLocal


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
