from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import BaseTable


class User(BaseTable):
    """用户实体"""

    __tablename__ = "user"
    __table_args__ = {"comment": "用户表"}
    username: Mapped[str] = mapped_column(
        String(20), unique=True, comment="用户名", nullable=False
    )
    password: Mapped[str] = mapped_column(String(64), comment="密码", nullable=False)
    phone: Mapped[str] = mapped_column(String(20), comment="手机号", nullable=False)
    email: Mapped[str | None] = mapped_column(
        String(50), unique=True, comment="邮箱", nullable=True
    )
    avatar: Mapped[str | None] = mapped_column(
        String(200), comment="头像URL", nullable=True
    )
    status: Mapped[int] = mapped_column(
        Integer, comment="状态：0-禁用，1-正常", nullable=False
    )
    role: Mapped[int] = mapped_column(
        Integer, comment="角色：0-普通用户，1-管理员", nullable=False
    )
