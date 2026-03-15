from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.api.endpoints import router
from app.db.session import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Deribit Price Tracker", lifespan=lifespan)
app.include_router(router)