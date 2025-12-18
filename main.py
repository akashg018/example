from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class InputPayload(BaseModel):
    text: str

@app.post("/process")
def process_text(payload: InputPayload):
    return {
        "response": f"My Name is : {payload.text}"
    }

@app.get("/")
def health():
    return {"status": "OK"}
