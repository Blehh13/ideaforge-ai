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

class CritiqueEngine:
    """ML-powered critique generation with tone adaptation."""
    
    def __init__(self):
        self.use_gemini = bool(GEMINI_API_KEY)
        self.use_openai = bool(OPENAI_API_KEY)
        
        if self.use_gemini:
            self.model = genai.GenerativeModel('gemini-pro')
    
    async def critique_idea(self, idea_description: str, tone: str = "honest") -> Dict:
        """Generate critique with specified tone."""
        
        tone_instructions = {
            "soft": """Be encouraging and supportive. Focus on potential and opportunities. 
                      Frame weaknesses as areas for growth. Be gentle but still honest.""",
            
            "honest": """Be direct and straightforward. Provide balanced feedback without sugar-coating. 
                        Be professional and constructive. Focus on actionable insights.""",
            
            "roast": """Be brutally honest with a touch of humor. Point out obvious flaws directly. 
                       Use wit and sarcasm, but keep it clever not mean. Still provide value."""
        }
        
        instruction = tone_instructions.get(tone, tone_instructions["honest"])
        
        prompt = f"""Provide a comprehensive critique of this project idea. Tone: {tone.upper()}

{instruction}

Project Idea:
{idea_description}

Categorize your feedback into 4 sections, with 4 points each:

1. Strengths: What's good about this idea?
2. Weaknesses: What needs improvement?
3. Risks: What could go wrong?
4. Improvements: Specific actionable recommendations

Also provide:
- Market Analysis: Brief analysis of market opportunity (2-3 sentences)
- Competitor Notes: Mention potential competitors or similar solutions (2-3 sentences)

Format as JSON:
{{
  "strengths": ["point 1", "point 2", "point 3", "point 4"],
  "weaknesses": ["point 1", "point 2", "point 3", "point 4"],
  "risks": ["point 1", "point 2", "point 3", "point 4"],
  "improvements": ["point 1", "point 2", "point 3", "point 4"],
  "market_analysis": "Market analysis text here",
  "competitor_notes": "Competitor notes text here"
}}

Remember to match the {tone} tone throughout!"""

        try:
            if self.use_gemini:
                return await self._critique_with_gemini(prompt, tone)
            elif self.use_openai:
                return await self._critique_with_openai(prompt, tone)
            else:
                return self._generate_mock_critique(tone)
                
        except Exception as e:
            print(f"Error generating critique: {e}")
            return self._generate_mock_critique(tone)
    
    async def _critique_with_gemini(self, prompt: str, tone: str) -> Dict:
        """Generate critique using Gemini API."""
        response = self.model.generate_content(prompt)
        text = response.text
        
        try:
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            critique = json.loads(text.strip())
            return critique
        except json.JSONDecodeError:
            return self._generate_mock_critique(tone)
    
    async def _critique_with_openai(self, prompt: str, tone: str) -> Dict:
        """Generate critique using OpenAI API."""
        response = await openai.ChatCompletion.acreate(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": f"You are an expert project critic with a {tone} tone. Always respond with valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
        )
        
        text = response.choices[0].message.content
        
        try:
            critique = json.loads(text.strip())
            return critique
        except json.JSONDecodeError:
            return self._generate_mock_critique(tone)
    
    def _generate_mock_critique(self, tone: str) -> Dict:
        """Generate mock critique as fallback."""
        
        critiques = {
            "soft": {
                "strengths": [
                    "Shows genuine understanding of user needs",
                    "Clear value proposition that resonates",
                    "Thoughtful approach to solving the problem",
                    "Good foundation for iteration and growth"
                ],
                "weaknesses": [
                    "Could benefit from more specific target audience definition",
                    "Implementation timeline might need adjustment",
                    "Consider exploring alternative monetization strategies",
                    "User acquisition strategy could use more detail"
                ],
                "risks": [
                    "Market timing could be challenging",
                    "Competition in this space is growing",
                    "Technical complexity might increase development time",
                    "User adoption may require significant marketing effort"
                ],
                "improvements": [
                    "Start with a focused MVP to validate core assumptions",
                    "Conduct user interviews to refine the value proposition",
                    "Build a landing page to gauge interest early",
                    "Consider partnering with complementary services"
                ],
                "market_analysis": "The market shows promising signs with growing demand in this sector. Early movers have demonstrated viability, suggesting there's room for innovative approaches.",
                "competitor_notes": "Several established players exist, but they tend to focus on enterprise customers. There's opportunity in serving underserved segments with a more accessible solution."
            },
            "honest": {
                "strengths": [
                    "Addresses a real pain point in the market",
                    "Technically feasible with current technology",
                    "Has potential for network effects",
                    "Scalable business model if executed well"
                ],
                "weaknesses": [
                    "Differentiation from existing solutions is unclear",
                    "Go-to-market strategy needs significant work",
                    "Revenue model assumptions may be optimistic",
                    "Team gaps in key areas need to be addressed"
                ],
                "risks": [
                    "Incumbents could easily replicate core features",
                    "Customer acquisition costs might be prohibitive",
                    "Regulatory landscape is uncertain",
                    "Dependency on third-party platforms is concerning"
                ],
                "improvements": [
                    "Identify and double down on unique competitive advantage",
                    "Build strategic partnerships before launch",
                    "Develop a clear 12-month roadmap with milestones",
                    "Validate pricing model with target customers"
                ],
                "market_analysis": "The market is competitive but growing. Success will depend on execution speed and finding a defensible niche. Current solutions leave gaps that a well-executed product could fill.",
                "competitor_notes": "Main competitors include established platforms with significant resources. However, they're often slow to innovate and have legacy technical debt that creates opportunities for nimble newcomers."
            },
            "roast": {
                "strengths": [
                    "At least you're thinking about solving problems",
                    "The ambition is... certainly there",
                    "You managed to write it down, that's something",
                    "Could work in an alternate universe, maybe"
                ],
                "weaknesses": [
                    "This has been tried 47 times already, Google it",
                    "Your 'unique' feature is literally a checkbox",
                    "The market size you're imagining doesn't exist",
                    "Execution plan is 'step 1: idea, step 2: ???, step 3: profit'"
                ],
                "risks": [
                    "Running out of savings before getting first user",
                    "Realizing this should've stayed a shower thought",
                    "Competitors laughing while they ship faster",
                    "Your mom being your only active user"
                ],
                "improvements": [
                    "Start by actually talking to potential users",
                    "Learn what makes your idea different (spoiler: find something)",
                    "Build something people want, not what you think is cool",
                    "Maybe consider a pivot before you even start"
                ],
                "market_analysis": "The market is saturated with similar attempts that failed for good reasons. Unless you have a secret sauce you haven't mentioned, this is going to be an uphill battle against well-funded competitors.",
                "competitor_notes": "Every major player in this space has more resources, better teams, and years of head start. They're not losing sleep over this idea, and neither should you waste yours building it without a clear differentiator."
            }
        }
        
        return critiques.get(tone, critiques["honest"])

# Singleton instance
critique_engine = CritiqueEngine()
