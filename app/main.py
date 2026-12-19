import uvicorn
from fastapi import FastAPI

from app.config import settings
import app.routers as routers
from app.entity.user import User
from app.database import BaseTable,engine

# 创建数据库表
BaseTable.metadata.create_all(engine)

app = FastAPI(title=settings.app_name,root_path="/api")

app.include_router(routers.auth_router)

def main() -> None:
    uvicorn.run(app, host=settings.host, port=settings.port)


if __name__ == "__main__":
    main()
