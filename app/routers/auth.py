from fastapi import APIRouter,Depends
from app.schemas.auth import LoginRequest
from app.schemas.response import ApiResponse
from app.enums import ResponseCode
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.entity.user import User

router = APIRouter(prefix="/auth",tags=["权限认证"])


@router.post("/login")
def login(data:LoginRequest,db:Session = Depends(get_db))  -> ApiResponse:
   user= db.query(User).filter(User.username == data.username).first()
   if not user:
       return ApiResponse(code=ResponseCode.BAD_REQUEST, message="用户名不存在")
   if user.password != data.password:
       return ApiResponse(code=ResponseCode.BAD_REQUEST, message="密码错误")
   return ApiResponse(code=ResponseCode.SUCCESS, message="登录成功")
