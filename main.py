from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# -------- Request Schema --------
class InputPayload(BaseModel):
    text: str


# -------- API Endpoint --------
@app.post("/process")
def process_text(payload: InputPayload):
    """
    Receives input text from Google AI Studio
    and returns it with a fixed prefix.
    """
    user_input = payload.text.strip()

    response_text = f"My Name is : {user_input}"

    return {
        "response": response_text
    }
