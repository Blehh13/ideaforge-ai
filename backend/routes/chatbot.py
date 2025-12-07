"""Chatbot API - Conversational assistant"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, validator
from typing import List, Optional

from services.ai_service import ai_service
from logger import logger


router = APIRouter(prefix="/api/chat")


class Message(BaseModel):
    role: str = Field(..., pattern="^(user|assistant)$")
    content: str = Field(..., min_length=1, max_length=1000)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    history: Optional[List[Message]] = Field(default=[], max_items=10)
    
    @validator('message')
    def validate_message(cls, v):
        if not v.strip():
            raise ValueError("Message cannot be empty")
        return v.strip()


class ChatResponse(BaseModel):
    response: str


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    logger.info(f"Chat message: {len(request.message)} chars, history: {len(request.history)}")
    
    system = """You're an AI assistant for IdeaForge. Help users with:
- Generating and refining project ideas
- Technical guidance
- Implementation advice

Be helpful, concise, and professional."""

    # Build conversation
    conversation = [system]
    if request.history:
        conversation.append("\nPrevious:")
        for msg in request.history[-5:]:
            conversation.append(f"{msg.role}: {msg.content}")
    
    conversation.append(f"\nUser: {request.message}\nAssistant:")
    
    try:
        response_text = await ai_service.generate_content("\n".join(conversation))
        return {"response": response_text.strip()}
        
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=503, detail=str(e))
