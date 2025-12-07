"""Ideas API - AI-powered project idea generation"""
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, validator
from typing import List, Optional

from services.ai_service import ai_service
from logger import logger


router = APIRouter(prefix="/api/ideas")


class IdeaRequest(BaseModel):
    domain: str = Field(..., min_length=2, max_length=50)
    difficulty: int = Field(..., ge=1, le=5)
    constraints: Optional[str] = Field(None, max_length=500)
    count: int = Field(3, ge=1, le=5)
    
    @validator('domain')
    def validate_domain(cls, v):
        allowed = ['web', 'mobile', 'ai-ml', 'blockchain', 'iot', 'game', 'desktop']
        if v.lower() not in allowed:
            raise ValueError(f"Domain must be one of: {', '.join(allowed)}")
        return v.lower()


class Idea(BaseModel):
    title: str
    hook: str
    description: str
    tech_stack: List[str]


class IdeaResponse(BaseModel):
    ideas: List[Idea]


@router.post("/generate", response_model=IdeaResponse)
async def generate_ideas(request: IdeaRequest):
    logger.info(f"Generating {request.count} ideas for {request.domain}")
    
    difficulty_map = {1: 'beginner', 2: 'easy', 3: 'intermediate', 4: 'advanced', 5: 'expert'}
    
    prompt = f"""Generate {request.count} unique project ideas for {request.domain} development at {difficulty_map[request.difficulty]} level.
{f'Constraints: {request.constraints}' if request.constraints else ''}

For each idea provide:
- Title (creative, 3-6 words)
- Hook (one-line tagline)
- Description (2-3 sentences)
- Tech Stack (3-5 technologies)

Format as JSON array:
[{{"title": "...", "hook": "...", "description": "...", "tech_stack": ["...", "..."]}}]

Return ONLY the JSON array."""

    try:
        response_text = await ai_service.generate_content(prompt)
        ideas_data = ai_service.extract_json(response_text, expected_type="array")
        
        if not ideas_data or len(ideas_data) == 0:
            raise HTTPException(status_code=400, detail="Failed to generate ideas")
        
        return {"ideas": ideas_data}
        
    except Exception as e:
        logger.error(f"Error generating ideas: {e}")
        raise HTTPException(status_code=503, detail=str(e))
