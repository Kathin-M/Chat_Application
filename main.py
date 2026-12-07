from fastapi import FastAPI
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
from starlette.responses import FileResponse 
from typing import TypedDict, NotRequired
from pymongo import MongoClient
from pymongo.collection import Collection
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('main.html')


@app.get("/submit/{text}")
async def submit(text : str):
    # given_url = str(request['query_string'][str(request['query_string']).find("furl=")+3:])
    # original_url = urllib.parse.unquote(given_url[2:-1])
    return text
    
