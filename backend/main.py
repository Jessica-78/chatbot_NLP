from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from chatbot_logic import get_response

app = FastAPI(title="Hybrid NLP Rule-Based Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "message": "Server is running properly"
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    reply = get_response(request.message)
    return {"reply": reply}

@app.get("/")
def root():
    return {"message": "Chatbot backend is running"}
