import google.generativeai as genai
import openai
import os
import json
from typing import Dict
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

class IdeaRater:
    """ML-powered idea rating service."""
    
    def __init__(self):
        self.use_gemini = bool(GEMINI_API_KEY)
        self.use_openai = bool(OPENAI_API_KEY)
        
        if self.use_gemini:
            self.model = genai.GenerativeModel('gemini-pro')
    
    async def rate_idea(self, idea_description: str) -> Dict:
        """Rate an idea across multiple dimensions."""
        
        prompt = f"""Analyze and rate the following project idea across 5 dimensions. Provide scores from 0-100 and a verdict.

Project Idea:
{idea_description}

Rate the idea on these dimensions:
1. Feasibility (0-100): How realistic is it to build with current technology and resources?
2. Innovation (0-100): How novel and creative is the concept?
3. Market Need (0-100): How much demand exists for this solution?
4. Scalability (0-100): How well can this grow and handle increased usage?
5. Impact (0-100): How much positive change could this create?

Also provide:
- Overall Score (0-100): Weighted average emphasizing feasibility and market need
- Verdict: A single sentence (max 15 words) that's insightful and slightly cheeky but professional
- Confidence (0.0-1.0): How confident are you in this assessment?

Format as JSON:
{{
  "overall_score": 75,
  "feasibility_score": 80,
  "innovation_score": 70,
  "market_score": 75,
  "scalability_score": 85,
  "impact_score": 65,
  "verdict": "Solid foundation. With refinement, this could really shine.",
  "confidence": 0.85
}}"""

        try:
            if self.use_gemini:
                return await self._rate_with_gemini(prompt)
            elif self.use_openai:
                return await self._rate_with_openai(prompt)
            else:
                return self._generate_mock_rating(idea_description)
                
        except Exception as e:
            print(f"Error rating idea: {e}")
            return self._generate_mock_rating(idea_description)
    
    async def _rate_with_gemini(self, prompt: str) -> Dict:
        """Rate idea using Gemini API."""
        response = self.model.generate_content(prompt)
        text = response.text
        
        try:
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            rating = json.loads(text.strip())
            return rating
        except json.JSONDecodeError:
            return self._generate_mock_rating("")
    
    async def _rate_with_openai(self, prompt: str) -> Dict:
        """Rate idea using OpenAI API."""
        response = await openai.ChatCompletion.acreate(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert project evaluator. Always respond with valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
        )
        
        text = response.choices[0].message.content
        
        try:
            rating = json.loads(text.strip())
            return rating
        except json.JSONDecodeError:
            return self._generate_mock_rating("")
    
    def _generate_mock_rating(self, description: str) -> Dict:
        """Generate mock rating as fallback."""
        import random
        
        base_score = 60 + random.randint(0, 30)
        
        scores = {
            "overall_score": base_score,
            "feasibility_score": min(100, base_score + random.randint(-10, 20)),
            "innovation_score": min(100, base_score + random.randint(-10, 20)),
            "market_score": min(100, base_score + random.randint(-10, 20)),
            "scalability_score": min(100, base_score + random.randint(-10, 20)),
            "impact_score": min(100, base_score + random.randint(-10, 20)),
            "confidence": round(0.7 + random.random() * 0.2, 2)
        }
        
        # Generate verdict based on score
        if scores["overall_score"] >= 85:
            scores["verdict"] = "Outstanding potential. This idea has the ingredients for something special."
        elif scores["overall_score"] >= 70:
            scores["verdict"] = "Solid foundation. With some refinement, this could really shine."
        elif scores["overall_score"] >= 55:
            scores["verdict"] = "Interesting concept. Needs work, but there's something here worth exploring."
        else:
            scores["verdict"] = "Ambitious idea. Consider pivoting or narrowing the scope for better traction."
        
        return scores

# Singleton instance
idea_rater = IdeaRater()
