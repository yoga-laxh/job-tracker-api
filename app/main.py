from fastapi import FastAPI
from . import models, db
from .auth import router as auth_router
from .applications import router as app_router

models.Base.metadata.create_all(bind=db.engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(app_router)
