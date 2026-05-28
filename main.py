from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI 
import os 

app = FastAPI()

client = OpenAI(
    api_key=os.getenv("My_API_Key")
)

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "AI Chat API Running"}

@app.post("/chat")
def chat(request: ChatRequest):

    return {"response": f"AI response for:{request.prompt}"}

    return {
        "response": response.choices[0].message.content
    }