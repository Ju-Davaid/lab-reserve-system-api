"""HTTP 响应码枚举。"""

from enum import IntEnum


class ResponseCode(IntEnum):
    """接口统一返回码，兼容 int 类型。"""

    SUCCESS = 200
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    INTERNAL_SERVER_ERROR = 500
