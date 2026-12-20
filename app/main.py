import uvicorn
from fastapi import FastAPI

from app import routers
from app.config import settings
from app.database import BaseTable, engine
from app.exception import register_exception_handlers

# 创建数据库表
BaseTable.metadata.create_all(engine)

app = FastAPI(title=settings.app_name)

register_exception_handlers(app)

app.include_router(routers.auth_router)


def main() -> None:
    uvicorn.run(
        app, host=settings.host, port=settings.port, root_path=settings.root_path
    )


if __name__ == "__main__":
    main()
