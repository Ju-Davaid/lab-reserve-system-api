"""公共依赖项（FastAPI Depends）。"""

from collections.abc import Iterator

from app.config import Settings, settings


def get_settings() -> Iterator[Settings]:
    """注入应用配置。"""
    yield settings
