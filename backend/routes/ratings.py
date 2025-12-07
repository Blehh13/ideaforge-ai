"""Ratings API - Multi-dimensional idea scoring"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, validator

from services.ai_service import ai_service
from logger import logger


router = APIRouter(prefix="/api/ratings")


class RatingRequest(BaseModel):
    idea_description: str = Field(..., min_length=10, max_length=2000)
    
    @validator('idea_description')
    def validate_description(cls, v):
        if len(v.strip().split()) < 5:
            raise ValueError("Description too short")
        return v.strip()


class RatingResponse(BaseModel):
    overall_score: int
    feasibility_score: int
    innovation_score: int
    market_score: int
    scalability_score: int
    impact_score: int
    verdict: str


@router.post("/", response_model=RatingResponse)
async def rate_idea(request: RatingRequest):
    logger.info(f"Rating idea ({len(request.idea_description)} chars)")
    
    prompt = f"""Rate this project idea on a 0-100 scale:

Idea: {request.idea_description}

Provide scores for:
- Feasibility: How realistic/achievable?
- Innovation: How novel/creative?
- Market Need: How strong is demand?
- Scalability: Growth potential?
- Impact: Potential positive effect?

Also provide:
- Overall Score (weighted average)
- Verdict (2-3 sentence assessment)

Format as JSON:
{{"overall_score": 75, "feasibility_score": 80, "innovation_score": 70, "market_score": 75, "scalability_score": 70, "impact_score": 80, "verdict": "..."}}

Return ONLY the JSON."""

    try:
        response_text = await ai_service.generate_content(prompt)
        rating_data = ai_service.extract_json(response_text)
        
        required = ['overall_score', 'feasibility_score', 'innovation_score', 
                   'market_score', 'scalability_score', 'impact_score', 'verdict']
        
        if not all(field in rating_data for field in required):
            raise HTTPException(status_code=400, detail="Invalid rating format")
        
        return rating_data
        
    except Exception as e:
        logger.error(f"Error rating idea: {e}")
        raise HTTPException(status_code=503, detail=str(e))
