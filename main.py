'''from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return {"message": "working"}

@app.get("/test")
def test():
    return {
        "status": "success",
        "data": "FastAPI test endpoint working"
    }'''

from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq

app = FastAPI()

client = Groq(api_key="key_goes_here")

class RequestBody(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {"message": "Groq FastAPI running"}

@app.post("/chat")
def chat(req: RequestBody):

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "user", "content": req.prompt}
        ]
    )

    return {
        "response": response.choices[0].message.content
    }