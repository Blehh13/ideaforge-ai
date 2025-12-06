import google.generativeai as genai
import openai
import os
import json
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

# Configure APIs
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

class IdeaGenerator:
    """ML-powered idea generation service."""
    
    def __init__(self):
        self.use_gemini = bool(GEMINI_API_KEY)
        self.use_openai = bool(OPENAI_API_KEY)
        
        if self.use_gemini:
            self.model = genai.GenerativeModel('gemini-pro')
    
    async def generate_ideas(
        self,
        domain: str,
        difficulty: int,
        constraints: Optional[str] = None,
        count: int = 3
    ) -> List[Dict]:
        """Generate project ideas based on parameters."""
        
        # Map difficulty to text
        difficulty_map = {
            1: "Beginner - Simple concepts, minimal complexity",
            2: "Easy - Basic features, straightforward implementation",
            3: "Intermediate - Moderate complexity, multiple features",
            4: "Advanced - Complex architecture, advanced features",
            5: "Expert - Cutting-edge technology, research-level complexity"
        }
        
        difficulty_text = difficulty_map.get(difficulty, "Intermediate")
        
        # Build prompt
        prompt = f"""Generate {count} innovative project ideas for the {domain} domain.

Difficulty Level: {difficulty_text}
{f'Constraints: {constraints}' if constraints else ''}

For each idea, provide:
1. Title: A catchy, descriptive name
2. Hook: A one-line tagline (max 10 words, playful but professional)
3. Description: 2-3 sentences explaining the concept, problem solved, and approach
4. Tech Stack: 4-6 specific technologies that would be used
5. Target Audience: Who would use this
6. Key Features: 3-5 main features

Format the response as a JSON array with objects containing: title, hook, description, tech_stack (array), target_audience, features (array).

Make the ideas:
- Practical and buildable
- Innovative but not overly ambitious
- Relevant to current tech trends
- Appropriate for the difficulty level
- Unique and creative"""

        try:
            if self.use_gemini:
                return await self._generate_with_gemini(prompt)
            elif self.use_openai:
                return await self._generate_with_openai(prompt)
            else:
                # Fallback to mock data
                return self._generate_mock_ideas(domain, difficulty, count)
                
        except Exception as e:
            print(f"Error generating ideas: {e}")
            return self._generate_mock_ideas(domain, difficulty, count)
    
    async def _generate_with_gemini(self, prompt: str) -> List[Dict]:
        """Generate ideas using Gemini API."""
        response = self.model.generate_content(prompt)
        
        # Extract JSON from response
        text = response.text
        
        # Try to parse JSON
        try:
            # Remove markdown code blocks if present
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            ideas = json.loads(text.strip())
            return ideas if isinstance(ideas, list) else [ideas]
        except json.JSONDecodeError:
            # If JSON parsing fails, return mock data
            return self._generate_mock_ideas("Web Development", 3, 3)
    
    async def _generate_with_openai(self, prompt: str) -> List[Dict]:
        """Generate ideas using OpenAI API."""
        response = await openai.ChatCompletion.acreate(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a creative project idea generator. Always respond with valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
        )
        
        text = response.choices[0].message.content
        
        try:
            ideas = json.loads(text.strip())
            return ideas if isinstance(ideas, list) else [ideas]
        except json.JSONDecodeError:
            return self._generate_mock_ideas("Web Development", 3, 3)
    
    def _generate_mock_ideas(self, domain: str, difficulty: int, count: int) -> List[Dict]:
        """Generate mock ideas as fallback."""
        domain_names = {
            'web': 'Web Development',
            'mobile': 'Mobile Apps',
            'ai-ml': 'AI & ML',
            'blockchain': 'Blockchain',
            'iot': 'IoT',
            'game': 'Game Dev',
            'data': 'Data Science',
            'devtools': 'Dev Tools',
            'social': 'Social Impact',
            'creative': 'Creative'
        }
        
        domain_name = domain_names.get(domain, domain)
        
        ideas = [
            {
                "title": f"Smart {domain_name} Platform",
                "hook": "Solving real problems with elegant solutions",
                "description": f"A modern platform that leverages {domain_name} to create meaningful impact. Features intelligent automation, beautiful UX, and scalable architecture designed for the future.",
                "tech_stack": ["React", "Node.js", "PostgreSQL", "Docker", "Redis", "AWS"],
                "target_audience": "Developers and tech enthusiasts",
                "features": [
                    "Real-time collaboration",
                    "AI-powered recommendations",
                    "Advanced analytics dashboard",
                    "Seamless third-party integrations",
                    "Mobile-responsive design"
                ]
            },
            {
                "title": f"Collaborative {domain_name} Tool",
                "hook": "Where teams build better, together",
                "description": f"An innovative tool designed for seamless collaboration in {domain_name}. Real-time updates, intuitive interface, and powerful integrations make teamwork effortless.",
                "tech_stack": ["Vue.js", "Firebase", "WebSockets", "Tailwind", "TypeScript", "Vercel"],
                "target_audience": "Remote teams and startups",
                "features": [
                    "Live collaborative editing",
                    "Version control and history",
                    "Team workspaces",
                    "Custom workflows",
                    "Integration marketplace"
                ]
            },
            {
                "title": f"{domain_name} Analytics Dashboard",
                "hook": "Data-driven insights, beautifully presented",
                "description": f"Transform complex data into actionable insights with this comprehensive analytics platform. Custom visualizations, automated reports, and predictive analytics powered by ML.",
                "tech_stack": ["Python", "FastAPI", "D3.js", "MongoDB", "Pandas", "Scikit-learn"],
                "target_audience": "Data analysts and business teams",
                "features": [
                    "Custom data visualizations",
                    "Automated report generation",
                    "Predictive analytics",
                    "Real-time data streaming",
                    "Export and sharing tools"
                ]
            }
        ]
        
        return ideas[:count]

# Singleton instance
idea_generator = IdeaGenerator()
