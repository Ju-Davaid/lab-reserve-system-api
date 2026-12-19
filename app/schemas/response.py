"""统一响应结构。"""

from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """接口统一返回体。"""

    code: int = 200
    message: str = "success"
    data: T | None = None
