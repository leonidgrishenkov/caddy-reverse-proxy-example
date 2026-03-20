from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Demo API", version="1.0.0")


class EchoRequest(BaseModel):
    message: str


# GET /
@app.get("/")
def root():
    return {"message": "Hello, World!"}


# GET /hello/{name}
@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello, {name}!"}


# GET /time
@app.get("/time")
def current_time():
    return {"time": datetime.now().isoformat()}


# POST /echo
@app.post("/echo")
def echo(body: EchoRequest):
    return {"you_said": body.message}
