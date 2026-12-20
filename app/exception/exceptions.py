"""自定义业务异常。"""

from app.enums import ResponseCode


class BusinessException(Exception):
    """业务异常，统一携带返回码与提示信息。

    在业务代码中主动抛出，由全局异常处理器捕获并转换为统一响应体。
    """

    def __init__(
        self,
        message: str,
        code: ResponseCode | int = ResponseCode.BAD_REQUEST,
        status_code: int | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code if status_code is not None else int(code)
