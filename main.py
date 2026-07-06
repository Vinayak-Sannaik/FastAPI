from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

users = []

@app.get("/")
def greet():
    return {"message": "Hi"}

@app.post("/api/users")
def create_user(user: User):
    users.append(user)
    message = f"User {user.name} created successfully"
    return message

@app.get("/api/users")
def list_users():
    return users


         