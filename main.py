# This is a sample Python script.
from typing import Any
from fastapi import HTTPException
from pydantic import BaseModel
from fastapi import FastAPI
import uuid

from starlette.responses import HTMLResponse, RedirectResponse

app = FastAPI()
urls={}
class UrlCreate(BaseModel):
    original_url: str


# Response model for analytics
class UrlAnalytics(BaseModel):
    short_code: str
    original_url: str
    visit_count: int

@app.post("/generate_shorturl")
def generate_short_code(data : UrlCreate) -> dict[str, str]:
    short_code=uuid.uuid4().hex[:6]
    urls[short_code]={
        "original_url":data.original_url,
        "visit_count":0
    }
    return {
        "short_code": short_code,
        "short_url": f"http://localhost:8000/{short_code}"
    }

@app.get("/{short_code}")
def visit_short_code(short_code: str) -> RedirectResponse:
    if short_code not in urls:
        raise HTTPException(status_code=404, detail="Not Found")
    urls[short_code]["visit_count"]+=1
    return RedirectResponse(url=urls[short_code]["original_url"])

@app.get("/{short_code}/analytics", response_model=UrlAnalytics)
def get_analytics(short_code: str):
    if short_code not in urls:
        raise HTTPException(status_code=404, detail="Short URL not found")

    data = urls[short_code]

    return {
        "short_code": short_code,
        "original_url": data["original_url"],
        "visit_count": data["visit_count"]
    }



