"""异常模块。"""

from .exceptions import BusinessException
from .handlers import register_exception_handlers

__all__ = [
    "BusinessException",
    "register_exception_handlers",
]
