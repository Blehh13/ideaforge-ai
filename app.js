// IdeaForge Frontend - With Real Gemini AI Integration
let currentTone = 'soft';
const GEMINI_API_KEY = 'AIzaSyBu0gLaYh8iY1yzNa6RpNskRa8Nat3fBdY';
const GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent';

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
  updateDifficultyLabel();
  updateNavigation();
});

// Update navigation
function updateNavigation() {
  const nav = document.querySelector('.nav');
  nav.innerHTML = `
    <a href="#" class="nav-link active" data-page="home" onclick="showPage('home')">Home</a>
    <a href="#" class="nav-link" data-page="generator" onclick="showPage('generator')">Generate</a>
    <a href="#" class="nav-link" data-page="rating" onclick="showPage('rating')">Rate</a>
    <a href="#" class="nav-link" data-page="critique" onclick="showPage('critique')">Critique</a>
  `;
}

// Call Gemini API
async function callGeminiAPI(prompt) {
  try {
    const response = await fetch(`${GEMINI_API_URL}?key=${GEMINI_API_KEY}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        contents: [{
          parts: [{
            text: prompt
          }]
        }]
      })
    });

    if (!response.ok) {
      throw new Error('API request failed');
    }

    const data = await response.json();
    return data.candidates[0].content.parts[0].text;
  } catch (error) {
    console.error('Gemini API Error:', error);
    throw error;
  }
}

// Page Navigation
function showPage(pageId) {
  document.querySelectorAll('.page').forEach(page => {
    page.classList.remove('active');
  });

  const page = document.getElementById(pageId);
  if (page) {
    page.classList.add('active');
  }

  document.querySelectorAll('.nav-link').forEach(link => {
    link.classList.remove('active');
    if (link.dataset.page === pageId) {
      link.classList.add('active');
    }
  });

  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Difficulty Slider
function updateDifficultyLabel() {
  const slider = document.getElementById('difficulty');
  if (!slider) return;

  const label = document.getElementById('difficultyValue');
  const levels = ['Beginner', 'Easy', 'Intermediate', 'Advanced', 'Expert'];
  label.textContent = levels[slider.value - 1];
}

// Tone Selector
function selectTone(tone) {
  currentTone = tone;
  document.querySelectorAll('.tab').forEach(tab => {
    tab.classList.remove('active');
    if (tab.dataset.tone === tone) {
      tab.classList.add('active');
    }
  });
}

// Generate Ideas with Real AI
async function generateIdeas(event) {
  event.preventDefault();

  const domain = document.getElementById('domain').value;
  const difficulty = parseInt(document.getElementById('difficulty').value);
  const constraints = document.getElementById('constraints').value;

  const resultsDiv = document.getElementById('generatorResults');
  const cardsDiv = document.getElementById('ideaCards');
  resultsDiv.style.display = 'block';
  cardsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating ideas with AI...</div>';

  const difficultyMap = {
    1: 'beginner-friendly',
    2: 'easy',
    3: 'intermediate',
    4: 'advanced',
    5: 'expert-level'
  };

  const prompt = `Generate 3 unique project ideas for ${domain} development at ${difficultyMap[difficulty]} difficulty level.
${constraints ? `Constraints: ${constraints}` : ''}

For each idea, provide:
1. Title (creative and catchy)
2. Hook (one-line tagline)
3. Description (2-3 sentences explaining the project)
4. Tech Stack (3-5 technologies)

Format as JSON array:
[
  {
    "title": "Project Title",
    "hook": "Catchy tagline",
    "description": "Detailed description",
    "tech_stack": ["Tech1", "Tech2", "Tech3"]
  }
]

Return ONLY the JSON array, no additional text.`;

  try {
    const response = await callGeminiAPI(prompt);
    const jsonMatch = response.match(/\[[\s\S]*\]/);
    if (jsonMatch) {
      const ideas = JSON.parse(jsonMatch[0]);
      displayIdeas(ideas);
    } else {
      throw new Error('Invalid response format');
    }
  } catch (error) {
    cardsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error generating ideas. Please try again.
    </div>`;
  }
}

function displayIdeas(ideas) {
  const cardsDiv = document.getElementById('ideaCards');
  cardsDiv.innerHTML = ideas.map(idea => `
    <div class="card" style="cursor: default;">
      <h4 style="font-size: 1.25rem; margin-bottom: 0.5rem;">${idea.title}</h4>
      <p style="font-size: 0.875rem; color: var(--color-text-tertiary); font-style: italic; margin-bottom: 1rem;">
        ${idea.hook}
      </p>
      <p style="color: var(--color-text-secondary); margin-bottom: 1rem;">
        ${idea.description}
      </p>
      <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
        ${idea.tech_stack.map(tech => `<span class="badge">${tech}</span>`).join('')}
      </div>
    </div>
  `).join('');
}

// Rate Idea with Real AI
async function rateIdea(event) {
  event.preventDefault();

  const description = document.getElementById('ideaDescription').value;

  const resultsDiv = document.getElementById('ratingResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Analyzing your idea with AI...</div>';

  const prompt = `Rate this project idea across 5 dimensions (0-100 scale):

Idea: ${description}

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
{
  "overall_score": 75,
  "feasibility_score": 80,
  "innovation_score": 70,
  "market_score": 75,
  "scalability_score": 70,
  "impact_score": 80,
  "verdict": "Your assessment here"
}

Return ONLY the JSON object, no additional text.`;

  try {
    const response = await callGeminiAPI(prompt);
    const jsonMatch = response.match(/\{[\s\S]*\}/);
    if (jsonMatch) {
      const rating = JSON.parse(jsonMatch[0]);
      displayRating(rating);
    } else {
      throw new Error('Invalid response format');
    }
  } catch (error) {
    resultsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error rating idea. Please try again.
    </div>`;
  }
}

function displayRating(rating) {
  const resultsDiv = document.getElementById('ratingResults');

  resultsDiv.innerHTML = `
    <div class="grid grid-2">
      <div>
        <div class="score-container">
          <div class="score-circle">
            <svg width="200" height="200" style="transform: rotate(-90deg);">
              <circle cx="100" cy="100" r="90" fill="none" stroke="#f0f0f0" stroke-width="12"/>
              <circle id="scoreCircle" cx="100" cy="100" r="90" fill="none" stroke="#7c3aed" stroke-width="12" 
                      stroke-dasharray="565.48" stroke-dashoffset="565.48" stroke-linecap="round"
                      style="transition: stroke-dashoffset 1s ease-in-out;"/>
            </svg>
            <div class="score-value" id="overallScore">0</div>
            <div class="score-label">Overall</div>
          </div>
        </div>
      </div>
      <div>
        <h3 style="margin-bottom: 1.5rem;">Breakdown</h3>
        <div class="category-scores">
          <div class="category-item">
            <span class="category-name">Feasibility</span>
            <div class="category-bar">
              <div class="category-fill" id="feasibilityBar" style="width: 0%"></div>
            </div>
            <span class="category-score" id="feasibilityScore">0</span>
          </div>
          <div class="category-item">
            <span class="category-name">Innovation</span>
            <div class="category-bar">
              <div class="category-fill" id="innovationBar" style="width: 0%"></div>
            </div>
            <span class="category-score" id="innovationScore">0</span>
          </div>
          <div class="category-item">
            <span class="category-name">Market Need</span>
            <div class="category-bar">
              <div class="category-fill" id="marketBar" style="width: 0%"></div>
            </div>
            <span class="category-score" id="marketScore">0</span>
          </div>
          <div class="category-item">
            <span class="category-name">Scalability</span>
            <div class="category-bar">
              <div class="category-fill" id="scalabilityBar" style="width: 0%"></div>
            </div>
            <span class="category-score" id="scalabilityScore">0</span>
          </div>
          <div class="category-item">
            <span class="category-name">Impact</span>
            <div class="category-bar">
              <div class="category-fill" id="impactBar" style="width: 0%"></div>
            </div>
            <span class="category-score" id="impactScore">0</span>
          </div>
        </div>
      </div>
    </div>
    <div class="verdict">
      <p class="verdict-text" id="verdictText"></p>
    </div>
  `;

  setTimeout(() => {
    animateScore('overallScore', 'scoreCircle', rating.overall_score);
    animateCategory('feasibility', rating.feasibility_score);
    animateCategory('innovation', rating.innovation_score);
    animateCategory('market', rating.market_score);
    animateCategory('scalability', rating.scalability_score);
    animateCategory('impact', rating.impact_score);

    document.getElementById('verdictText').textContent = rating.verdict;
  }, 100);
}

function animateScore(scoreId, circleId, value) {
  const scoreElement = document.getElementById(scoreId);
  const circleElement = document.getElementById(circleId);
  const circumference = 565.48;
  const offset = circumference - (value / 100) * circumference;

  let current = 0;
  const increment = value / 50;
  const timer = setInterval(() => {
    current += increment;
    if (current >= value) {
      current = value;
      clearInterval(timer);
    }
    scoreElement.textContent = Math.round(current);
  }, 20);

  circleElement.style.strokeDashoffset = offset;
}

function animateCategory(category, value) {
  const barElement = document.getElementById(`${category}Bar`);
  const scoreElement = document.getElementById(`${category}Score`);

  setTimeout(() => {
    barElement.style.width = `${value}%`;
  }, 100);

  let current = 0;
  const increment = value / 50;
  const timer = setInterval(() => {
    current += increment;
    if (current >= value) {
      current = value;
      clearInterval(timer);
    }
    scoreElement.textContent = Math.round(current);
  }, 20);
}

// Critique Idea with Real AI
async function critiqueIdea(event) {
  event.preventDefault();

  const description = document.getElementById('critiqueDescription').value;

  const resultsDiv = document.getElementById('critiqueResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating critique with AI...</div>';

  const toneInstructions = {
    soft: 'Be encouraging and constructive. Focus on positives while gently pointing out areas for improvement.',
    honest: 'Be direct and balanced. Provide honest, straightforward feedback without sugar-coating.',
    roast: 'Be brutally honest with humor. Point out flaws directly but keep it entertaining and ultimately helpful.'
  };

  const prompt = `Critique this project idea in a ${currentTone} tone. ${toneInstructions[currentTone]}

Idea: ${description}

Provide feedback in these categories (4 points each):
1. Strengths - What's good about this idea
2. Weaknesses - What needs improvement
3. Risks - Potential problems or challenges
4. Improvements - Specific actionable suggestions

Format as JSON:
{
  "strengths": ["point 1", "point 2", "point 3", "point 4"],
  "weaknesses": ["point 1", "point 2", "point 3", "point 4"],
  "risks": ["point 1", "point 2", "point 3", "point 4"],
  "improvements": ["point 1", "point 2", "point 3", "point 4"]
}

Return ONLY the JSON object, no additional text.`;

  try {
    const response = await callGeminiAPI(prompt);
    const jsonMatch = response.match(/\{[\s\S]*\}/);
    if (jsonMatch) {
      const critique = JSON.parse(jsonMatch[0]);
      displayCritique(critique);
    } else {
      throw new Error('Invalid response format');
    }
  } catch (error) {
    resultsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error generating critique. Please try again.
    </div>`;
  }
}

function displayCritique(critique) {
  const resultsDiv = document.getElementById('critiqueResults');

  resultsDiv.innerHTML = `
    <div class="grid grid-2">
      <div class="output-panel">
        <h3>✅ Strengths</h3>
        <ul id="strengthsList"></ul>
      </div>
      <div class="output-panel">
        <h3>⚠️ Weaknesses</h3>
        <ul id="weaknessesList"></ul>
      </div>
      <div class="output-panel">
        <h3>🚨 Risks</h3>
        <ul id="risksList"></ul>
      </div>
      <div class="output-panel">
        <h3>🎯 Improvements</h3>
        <ul id="improvementsList"></ul>
      </div>
    </div>
  `;

  populateList('strengthsList', critique.strengths);
  populateList('weaknessesList', critique.weaknesses);
  populateList('risksList', critique.risks);
  populateList('improvementsList', critique.improvements);
}

function populateList(listId, items) {
  const list = document.getElementById(listId);
  list.innerHTML = items.map(item => `<li>${item}</li>`).join('');
}
