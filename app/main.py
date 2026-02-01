from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager
from app.api.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code can be added here
    yield


app = FastAPI(title="Python Service", lifespan=lifespan)
# app.add_middleware(AuthMiddleware)
app.include_router(router)
