import os
import logging
import uvicorn

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.middlewares.http_access_exception import http_access_exception_middleware

from app.api.routes import router
from app.utils.misc import set_env

set_env()

logger = logging.getLogger("app")
host = os.getenv("HOST", "127.0.0.1")
port = int(os.getenv("PORT", 8000))
env_name = os.getenv("ENV", "DEV")
autoReload = env_name == "DEV"

@asynccontextmanager
async def lifespan(_app: FastAPI):
    # App startup logic
    logger.info(f"✅ Server started at http://{host}:{port}")
    yield
    # Perform shutdown logic if needed

app = FastAPI(lifespan=lifespan)
app.middleware("http")(http_access_exception_middleware)
app.include_router(router)

if __name__ == "__main__":
    log_config_path = os.path.join(os.path.dirname(__file__), "log_config.json")
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=autoReload,
        log_config=log_config_path,
        access_log=False
    )