"""Critiques API - Tone-aware feedback"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, validator
from typing import List
from enum import Enum

from services.ai_service import ai_service
from logger import logger


router = APIRouter(prefix="/api/critiques")


class Tone(str, Enum):
    SOFT = "soft"
    HONEST = "honest"
    ROAST = "roast"


class CritiqueRequest(BaseModel):
    idea_description: str = Field(..., min_length=10, max_length=2000)
    tone: Tone = Tone.HONEST
    
    @validator('idea_description')
    def validate_description(cls, v):
        if len(v.strip().split()) < 5:
            raise ValueError("Description too short")
        return v.strip()


class CritiqueResponse(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    risks: List[str]
    improvements: List[str]


@router.post("/", response_model=CritiqueResponse)
async def critique_idea(request: CritiqueRequest):
    logger.info(f"Generating {request.tone} critique")
    
    tone_guide = {
        Tone.SOFT: "Be encouraging and constructive",
        Tone.HONEST: "Be direct and balanced",
        Tone.ROAST: "Be brutally honest with humor"
    }
    
    prompt = f"""Critique this idea in a {request.tone} tone. {tone_guide[request.tone]}.

Idea: {request.idea_description}

Provide 4 points each for:
- Strengths: What's good?
- Weaknesses: What needs work?
- Risks: Potential problems?
- Improvements: Specific suggestions?

Format as JSON:
{{"strengths": ["...", "...", "...", "..."], "weaknesses": ["...", "...", "...", "..."], "risks": ["...", "...", "...", "..."], "improvements": ["...", "...", "...", "..."]}}

Return ONLY the JSON."""

    try:
        response_text = await ai_service.generate_content(prompt)
        critique_data = ai_service.extract_json(response_text)
        
        required = ['strengths', 'weaknesses', 'risks', 'improvements']
        if not all(field in critique_data and len(critique_data[field]) >= 3 for field in required):
            raise HTTPException(status_code=400, detail="Invalid critique format")
        
        return critique_data
        
    except Exception as e:
        logger.error(f"Error generating critique: {e}")
        raise HTTPException(status_code=503, detail=str(e))
