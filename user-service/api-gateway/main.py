from fastapi import FastAPI
import requests

app = FastAPI()

USER_SERVICE = "http://localhost:8001"

@app.get("/users")
def get_users():
    return requests.get(f"{USER_SERVICE}/users").json()