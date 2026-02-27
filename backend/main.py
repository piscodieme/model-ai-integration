from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from google import genai
import os
from dotenv import load_dotenv
import markdown
import bleach

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str



def format_ai_response(text: str) -> str:
    html = markdown.markdown(text)

    clean_html = bleach.clean(
        html,
        tags=[
            "p", "br", "strong", "em",
            "ul", "ol", "li",
            "code", "pre",
            "h1", "h2", "h3"
        ],
        attributes={},
        strip=True
    )
    return clean_html

@app.post("/chat")
def chat(req: ChatRequest):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=req.message
    )
    reply = format_ai_response(response.text)

    return {
        "reply": reply
    }