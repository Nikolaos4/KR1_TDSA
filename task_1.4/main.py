from fastapi import FastAPI
from models import User

app = FastAPI()

current_user: User = User(name = "Nick Anikanov", id = 1)

@app.get("/")
async def root():
    return {"message: Main page"}

@app.get("/users")
async def user():
    return current_user