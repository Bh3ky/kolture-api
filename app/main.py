from fastapi import FastAPI
from app.core.config import settings
from app.api.v1 import auth, hosts, health

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(health.router)
app.include_router(auth.router, prefix=settings.API_V1_STR, tags=["Auth"])
app.include_router(hosts.router, prefix=settings.API_V1_STR, tags=["Hosts"])