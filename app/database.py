from sqlalchemy import create_engine, DateTime
from sqlalchemy.orm import sessionmaker, DeclarativeBase, mapped_column, Mapped
from app.config import settings
from datetime import datetime

# 创建数据库引擎
engine = create_engine(settings.database_url)
# 创建数据库会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class BaseTable(DeclarativeBase):
    id:Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True, comment="主键ID")
    create_time:Mapped[datetime] = mapped_column(DateTime, default=datetime.now, comment="创建时间")
    update_time:Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
