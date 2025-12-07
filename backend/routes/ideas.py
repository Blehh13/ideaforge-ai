from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
import google.generativeai as genai

router = APIRouter(prefix="/api/ideas", tags=["ideas"])

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')

class IdeaRequest(BaseModel):
    domain: str
    difficulty: int
    constraints: Optional[str] = None
    count: int = 3

class Idea(BaseModel):
    title: str
    hook: str
    description: str
    tech_stack: List[str]

class IdeaResponse(BaseModel):
    ideas: List[Idea]

@router.post("/generate", response_model=IdeaResponse)
async def generate_ideas(request: IdeaRequest):
    """Generate project ideas using Gemini AI."""
    
    difficulty_map = {
        1: 'beginner-friendly',
        2: 'easy',
        3: 'intermediate',
        4: 'advanced',
        5: 'expert-level'
    }
    
    prompt = f"""Generate {request.count} unique project ideas for {request.domain} development at {difficulty_map[request.difficulty]} difficulty level.
{f'Constraints: {request.constraints}' if request.constraints else ''}

For each idea, provide:
1. Title (creative and catchy)
2. Hook (one-line tagline)
3. Description (2-3 sentences explaining the project)
4. Tech Stack (3-5 technologies)

Format as JSON array:
[
  {{
    "title": "Project Title",
    "hook": "Catchy tagline",
    "description": "Detailed description",
    "tech_stack": ["Tech1", "Tech2", "Tech3"]
  }}
]

Return ONLY the JSON array, no additional text."""

    try:
        if not GEMINI_API_KEY:
            raise HTTPException(status_code=500, detail="Gemini API key not configured")
        
        response = model.generate_content(prompt)
        text = response.text
        
        # Extract JSON from response
        import json
        import re
        json_match = re.search(r'\[[\s\S]*\]', text)
        if json_match:
            ideas_data = json.loads(json_match.group())
            return {"ideas": ideas_data}
        else:
            raise HTTPException(status_code=500, detail="Invalid AI response format")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating ideas: {str(e)}")
