from fastapi import FastAPI, Query, HTTPException, status
from pydantic import BaseModel, HttpUrl, ValidationError, Field
from typing import Annotated, Literal

app = FastAPI()

Base62 = Annotated[str, Field(pattern=r"^[0-9A-Za-z]{7}$")]

class Website(BaseModel):
    url: HttpUrl

class ShortUrl(BaseModel):
    code: Base62

@app.get("/shorten")
def read_item(website: Annotated[Website, Query()]):
    return {"url": website.url}

@app.get("/{shortUrl}")
def redirect(short_url: ShortUrl):
    return {"redirect": short_url}

def get_short_url():
    ...

def main() -> None:
    import uvicorn
    uvicorn.run(app)

# TODO:
    # validations
    # err handling
    # logging
    # typing for funtions
    # async?
