from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"message": "External API Integration"}

@app.get("/users")
def get_users():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    return response.json()