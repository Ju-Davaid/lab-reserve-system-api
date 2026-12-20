"""全局异常处理器。"""

import logging
from typing import cast

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.types import ExceptionHandler

from app.enums import ResponseCode
from app.exception.exceptions import BusinessException
from app.schemas.response import ApiResponse

logger = logging.getLogger(__name__)


def _response(code: int, message: str, status_code: int | None = None) -> JSONResponse:
    """构造统一异常响应体。"""
    return JSONResponse(
        status_code=status_code if status_code is not None else code,
        content=ApiResponse(code=code, message=message, data=None).model_dump(),
    )


async def business_exception_handler(
    request: Request, exc: BusinessException
) -> JSONResponse:
    """处理业务异常。"""
    return _response(int(exc.code), exc.message, exc.status_code)


async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """处理请求参数校验异常。"""
    message = "; ".join(
        f"{'.'.join(str(loc) for loc in err.get('loc', []))}: {err.get('msg', '')}"
        for err in exc.errors()
    )
    return _response(int(ResponseCode.BAD_REQUEST), message or "请求参数校验失败")


async def http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    """处理框架级 HTTP 异常。"""
    return _response(exc.status_code, str(exc.detail))


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """兜底处理未捕获异常，避免堆栈细节泄露给调用方。"""
    logger.error("未处理异常: %s", exc, exc_info=exc)
    return _response(int(ResponseCode.INTERNAL_SERVER_ERROR), "服务器内部错误")


def register_exception_handlers(app: FastAPI) -> None:
    """注册全局异常处理器。"""
    app.add_exception_handler(
        BusinessException, cast(ExceptionHandler, business_exception_handler)
    )
    app.add_exception_handler(
        RequestValidationError, cast(ExceptionHandler, validation_exception_handler)
    )
    app.add_exception_handler(
        StarletteHTTPException, cast(ExceptionHandler, http_exception_handler)
    )
    app.add_exception_handler(Exception, unhandled_exception_handler)
