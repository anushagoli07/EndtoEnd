from fastapi import FastAPI,Request
from pydantic import BaseModel

from groq import Groq
from google import genai

from api.core.config import config

import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s -%(levelname)sc - %(message)s"
)
logger=logging.getLogger(__name__)

def run_llm(provider,model_name,messages,max_tokens=500):

    if provider=="Groq":
        client=Groq(api_key=config.GROQ_API_KEY)
    else:
        client=genai.client(api_key=config.GOOGLE_API_KEY)
        
    if provider =="Google":
        return client.models.generate_content(
            model=model_name,
            contents=[message["content"] for message in messages]
        ).text
    else:
        return client.chat.completions.create(
            model=model_name,
            messages=messages,
            max_completion_tokens=max_tokens
        ).choices[0].message.content

class ChatRequest(BaseModel):
    provider:str
    model_name:str
    messages:list[dict]

class ChatResponse(BaseModel):
    message:str

app=FastAPI()

@app.post("/chat")
def chat(
    request:Request,
    payload:ChatRequest
)->ChatResponse:

    result=run_llm(payload.provider,payload.models_name,payload.messages)

    return ChatResponse(message=result)