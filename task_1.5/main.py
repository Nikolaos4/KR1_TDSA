from fastapi import FastAPI
from pydantic import BaseModel

def user_age(age):
    if (age >= 18):
        return True
    else:
        return False

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.get("/")
async def root():
    return {"message: Main page"}

@app.post("/user")
async def current_user(user: User):
    is_adult = user_age(user.age)
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }