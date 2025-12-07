from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
import google.generativeai as genai

router = APIRouter(prefix="/api/chat", tags=["chatbot"])

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')

class Message(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Message]] = []

class ChatResponse(BaseModel):
    response: str

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with AI assistant about project ideas and development."""
    
    # Build context from history
    context = "You are an AI assistant for IdeaForge, a platform that helps developers brainstorm and evaluate project ideas. "
    context += "Help users with: generating ideas, evaluating feasibility, suggesting technologies, and answering development questions. "
    context += "Be helpful, concise, and encouraging.\n\n"
    
    if request.history:
        context += "Previous conversation:\n"
        for msg in request.history[-5:]:  # Last 5 messages for context
            context += f"{msg.role}: {msg.content}\n"
    
    context += f"\nUser: {request.message}\nAssistant:"
    
    try:
        if not GEMINI_API_KEY:
            raise HTTPException(status_code=500, detail="Gemini API key not configured")
        
        response = model.generate_content(context)
        return {"response": response.text}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error in chat: {str(e)}")
