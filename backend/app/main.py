from fastapi import FastAPI

from backend.app.api.routes.assistant import router as assistant_router
from backend.app.core.database import Base, engine


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Flor de Maria Assistant API", version="0.1.0")
app.include_router(assistant_router)


@app.get("/")
def root() -> dict:
    return {"message": "Flor de Maria backend online"}
