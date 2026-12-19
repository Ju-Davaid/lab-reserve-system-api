import uvicorn
from fastapi import FastAPI

from app.config import settings
from app.routers import root

app = FastAPI(title=settings.app_name)

app.include_router(root.router)


def main() -> None:
    uvicorn.run(app, host=settings.host, port=settings.port)


if __name__ == "__main__":
    main()
