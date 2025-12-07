from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import google.generativeai as genai

router = APIRouter(prefix="/api/ratings", tags=["ratings"])

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')

class RatingRequest(BaseModel):
    idea_description: str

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
    """Rate an idea using Gemini AI."""
    
    prompt = f"""Rate this project idea across 5 dimensions (0-100 scale):

Idea: {request.idea_description}

Provide scores for:
1. Feasibility (how realistic/achievable)
2. Innovation (how novel/creative)
3. Market Need (demand/problem-solving)
4. Scalability (growth potential)
5. Impact (potential effect/value)

Also provide:
- Overall score (weighted average)
- Verdict (2-3 sentence assessment)

Format as JSON:
{{
  "overall_score": 75,
  "feasibility_score": 80,
  "innovation_score": 70,
  "market_score": 75,
  "scalability_score": 70,
  "impact_score": 80,
  "verdict": "Your assessment here"
}}

Return ONLY the JSON object, no additional text."""

    try:
        if not GEMINI_API_KEY:
            raise HTTPException(status_code=500, detail="Gemini API key not configured")
        
        response = model.generate_content(prompt)
        text = response.text
        
        # Extract JSON from response
        import json
        import re
        json_match = re.search(r'\{[\s\S]*\}', text)
        if json_match:
            rating_data = json.loads(json_match.group())
            return rating_data
        else:
            raise HTTPException(status_code=500, detail="Invalid AI response format")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error rating idea: {str(e)}")
