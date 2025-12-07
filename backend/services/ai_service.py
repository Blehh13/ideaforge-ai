"""AI service wrapper with retry logic."""
import google.generativeai as genai
import json
import re
from tenacity import retry, stop_after_attempt, wait_exponential

from config import settings
from exceptions import AIServiceException
from logger import logger


class AIService:
    def __init__(self):
        if not settings.gemini_api_key:
            raise ValueError("Gemini API key not configured")
        
        genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel(settings.ai_model)
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    async def generate_content(self, prompt: str) -> str:
        try:
            response = self.model.generate_content(prompt)
            if not response or not response.text:
                raise AIServiceException("Empty response from AI")
            return response.text
        except Exception as e:
            logger.error(f"AI generation failed: {e}")
            raise AIServiceException(f"Failed to generate content: {e}")
    
    def extract_json(self, text: str, expected_type: str = "object"):
        """Extract JSON from AI response text."""
        try:
            pattern = r'\[[\s\S]*\]' if expected_type == "array" else r'\{[\s\S]*\}'
            json_match = re.search(pattern, text)
            
            if not json_match:
                raise AIServiceException("No JSON found in response")
            
            return json.loads(json_match.group())
        except json.JSONDecodeError as e:
            raise AIServiceException(f"Failed to parse JSON: {e}")


ai_service = AIService()
