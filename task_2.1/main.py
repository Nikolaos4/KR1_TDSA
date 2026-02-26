from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Feedback(BaseModel):
    name: str
    message: str

fake_db = [{"name": "Nick", "message": "Nice!!!"}, {"name": "Vlad", "message": "Badly"}]

@app.get("/")
async def root():
    return {"message": "Main page"}


@app.get("/feedbacks")
async def root():
    return fake_db


@app.post('/feedback', response_model=Feedback)
async def create_feedback(feedback: Feedback):
    fake_db.append({"name": feedback.name, "message": feedback.message})
    return feedback