from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.entity.user import User
from app.enums import ResponseCode
from app.enums.user_status import UserStatus
from app.exception import BusinessException
from app.schemas.auth import LoginRequest, UserResponse
from app.schemas.response import ApiResponse
from app.utils.jwt import create_jwt_token
from app.utils.password import verify_password

# 权限认证路由
router = APIRouter(prefix="/auth", tags=["权限认证"])


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)) -> ApiResponse:
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        raise BusinessException("用户名不存在或密码错误", ResponseCode.BAD_REQUEST)
    if UserStatus.is_disabled(user.status):
        raise BusinessException(
            "用户已禁用，请联系管理员启用", ResponseCode.BAD_REQUEST
        )
    return ApiResponse(
        code=ResponseCode.SUCCESS,
        message="登录成功",
        data={
            "token": create_jwt_token(str(user.id)),
            "user": UserResponse.model_validate(user),
        },
    )

@router.get("/current-user")
def current_user(
    current_user: User = Depends(get_current_user)
) -> ApiResponse[UserResponse]:
    """获取当前用户"""
    return ApiResponse(
        code=ResponseCode.SUCCESS,
        message="获取成功",
        data=UserResponse.model_validate(current_user),
    )
