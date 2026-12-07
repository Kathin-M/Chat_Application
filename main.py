from fastapi import FastAPI
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
from starlette.responses import FileResponse 
from typing import TypedDict, NotRequired
from pymongo import MongoClient
from pymongo.collection import Collection
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
from fastapi import Body, Response

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

root = os.path.dirname(os.path.abspath(__file__))

class Data(BaseModel):
    data: str

@app.get("/")
async def read_index():
    with open(os.path.join(root, "static/main.html")) as fh:
        data = fh.read()
    return Response(content=data, media_type="text/html")


@app.post("/submit/")
async def submit(data: dict = Body(...)):
    # given_url = str(request['query_string'][str(request['query_string']).find("furl=")+3:])
    # original_url = urllib.parse.unquote(given_url[2:-1])
    print(data["msg"])
    return (data["msg"])