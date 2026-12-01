from fastapi import FastAPI

from controllers.auth_route import router as auth_router
from config.database import Base, engine
from models.user import User

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "test"}