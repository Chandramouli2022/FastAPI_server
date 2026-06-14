from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
async def root():
    return {"pid": os.getpid()}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}