from fastapi import FastAPI
from pydantic import BaseModel

from agent import get_response

app = FastAPI()


class PromptRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {"message": "AI Software Agent Running"}


@app.post("/chat")
def chat(request: PromptRequest):

    response = get_response(
        request.prompt
    )

    return {
        "response": response
    }