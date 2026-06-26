from fastapi import FastAPI
from app.api.v1.endpoints import router

app = FastAPI(title="azz", version="1.0.0")

app.include_router(router, prefix='/api/v1')
