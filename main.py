from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from pathlib import Path

app = FastAPI(title="Two Number Addition API", version="1.0.0")

# For a public production API, replace ["*"] with the exact website origins
# that are allowed to call this service.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

class AddRequest(BaseModel):
    a: float = Field(..., description="First number")
    b: float = Field(..., description="Second number")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/add")
def add_numbers(payload: AddRequest):
    return {"a": payload.a, "b": payload.b, "sum": payload.a + payload.b}

@app.get("/")
def homepage():
    return FileResponse(Path(__file__).parent / "static" / "index.html")

app.mount("/static", StaticFiles(directory="static"), name="static")
