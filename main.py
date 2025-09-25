import logging
from fastapi import FastAPI
import uvicorn
from src.modules import all_routers

from src.utils.log_formatter import CustomFormatter
from src.utils.exception_handler import register_exception_handlers


app = FastAPI()
register_exception_handlers(app)

for router in all_routers:
    app.include_router(router)

handler = logging.StreamHandler()
handler.setFormatter(CustomFormatter())

logging.basicConfig(
    encoding="utf-8",
    level=logging.INFO,
    handlers=[handler],
)
logger = logging.getLogger(__name__)


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000)
