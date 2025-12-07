// IdeaForge Frontend - Simplified Version (No Auth)
let currentTone = 'soft';

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
  updateDifficultyLabel();
  updateNavigation();
});

// Update navigation for no-auth version
function updateNavigation() {
  const nav = document.querySelector('.nav');
  nav.innerHTML = `
    <a href="#" class="nav-link active" data-page="home" onclick="showPage('home')">Home</a>
    <a href="#" class="nav-link" data-page="generator" onclick="showPage('generator')">Generate</a>
    <a href="#" class="nav-link" data-page="rating" onclick="showPage('rating')">Rate</a>
    <a href="#" class="nav-link" data-page="critique" onclick="showPage('critique')">Critique</a>
  `;
}

// Page Navigation
function showPage(pageId) {
  // Hide all pages
  document.querySelectorAll('.page').forEach(page => {
    page.classList.remove('active');
  });

  // Show selected page
  const page = document.getElementById(pageId);
  if (page) {
    page.classList.add('active');
  }

  // Update nav links
  document.querySelectorAll('.nav-link').forEach(link => {
    link.classList.remove('active');
    if (link.dataset.page === pageId) {
      link.classList.add('active');
    }
  });

  // Scroll to top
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

// Generate Ideas (Mock Data)
async function generateIdeas(event) {
  event.preventDefault();

  const domain = document.getElementById('domain').value;
  const difficulty = parseInt(document.getElementById('difficulty').value);
  const constraints = document.getElementById('constraints').value;

  // Show loading state
  const resultsDiv = document.getElementById('generatorResults');
  const cardsDiv = document.getElementById('ideaCards');
  resultsDiv.style.display = 'block';
  cardsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating ideas...</div>';

  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 1500));

  // Generate mock ideas
  const ideas = generateMockIdeas(domain, difficulty, constraints);
  displayIdeas(ideas);
}

function generateMockIdeas(domain, difficulty, constraints) {
  const domainIdeas = {
    'web': [
      { title: 'Real-time Collaboration Tool', hook: 'Work together, seamlessly', tech: ['React', 'WebSocket', 'Node.js'] },
      { title: 'AI-Powered Content Generator', hook: 'Create content at lightning speed', tech: ['Next.js', 'OpenAI', 'TailwindCSS'] },
      { title: 'Interactive Learning Platform', hook: 'Learn by doing', tech: ['Vue.js', 'Firebase', 'D3.js'] }
    ],
    'mobile': [
      { title: 'Fitness Tracking App', hook: 'Your personal health companion', tech: ['React Native', 'HealthKit', 'Firebase'] },
      { title: 'Local Community Marketplace', hook: 'Buy and sell locally', tech: ['Flutter', 'Google Maps', 'Stripe'] },
      { title: 'Language Learning Game', hook: 'Learn while you play', tech: ['Swift', 'CoreML', 'ARKit'] }
    ],
    'ai-ml': [
      { title: 'Smart Document Analyzer', hook: 'Extract insights from any document', tech: ['Python', 'TensorFlow', 'FastAPI'] },
      { title: 'Personalized News Curator', hook: 'News that matters to you', tech: ['PyTorch', 'NLP', 'Redis'] },
      { title: 'AI Code Reviewer', hook: 'Improve code quality automatically', tech: ['GPT-4', 'AST Parser', 'Docker'] }
    ]
  };

  const ideas = domainIdeas[domain] || domainIdeas['web'];

  return ideas.map(idea => ({
    title: idea.title,
    hook: idea.hook,
    description: `A ${difficulty === 1 ? 'beginner-friendly' : difficulty === 5 ? 'advanced' : 'intermediate'} project that ${constraints || 'solves real-world problems'}. Perfect for building your portfolio and learning new technologies.`,
    tech_stack: idea.tech
  }));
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

// Rate Idea (Mock Data)
async function rateIdea(event) {
  event.preventDefault();

  const description = document.getElementById('ideaDescription').value;

  // Show loading state
  const resultsDiv = document.getElementById('ratingResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Analyzing your idea...</div>';

  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 2000));

  // Generate mock rating
  const rating = generateMockRating(description);
  displayRating(rating);
}

function generateMockRating(description) {
  const baseScore = 60 + Math.floor(Math.random() * 30);
  return {
    overall_score: baseScore,
    feasibility_score: baseScore + Math.floor(Math.random() * 20) - 10,
    innovation_score: baseScore + Math.floor(Math.random() * 20) - 10,
    market_score: baseScore + Math.floor(Math.random() * 20) - 10,
    scalability_score: baseScore + Math.floor(Math.random() * 20) - 10,
    impact_score: baseScore + Math.floor(Math.random() * 20) - 10,
    verdict: baseScore > 75 ? "Strong idea with solid potential! Focus on execution." :
      baseScore > 60 ? "Good foundation. Refine your unique value proposition." :
        "Interesting concept. Consider pivoting or adding differentiation."
  };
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

  // Animate scores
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

// Critique Idea (Mock Data)
async function critiqueIdea(event) {
  event.preventDefault();

  const description = document.getElementById('critiqueDescription').value;

  // Show loading state
  const resultsDiv = document.getElementById('critiqueResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating critique...</div>';

  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 2000));

  // Generate mock critique
  const critique = generateMockCritique(description, currentTone);
  displayCritique(critique);
}

function generateMockCritique(description, tone) {
  const critiques = {
    soft: {
      strengths: [
        "Shows promise and creative thinking",
        "Addresses a real user need",
        "Good foundation to build upon",
        "Demonstrates understanding of the problem space"
      ],
      weaknesses: [
        "Could benefit from more specific details",
        "Market research would strengthen the proposal",
        "Consider exploring alternative approaches",
        "Technical implementation needs more clarity"
      ],
      risks: [
        "Competition might be stronger than expected",
        "User adoption could take time",
        "Resource requirements might increase",
        "Market timing needs careful consideration"
      ],
      improvements: [
        "Add concrete metrics for success",
        "Define your unique value proposition",
        "Create a minimum viable product plan",
        "Research your target audience more deeply"
      ]
    },
    honest: {
      strengths: [
        "Solid core concept with potential",
        "Addresses a genuine pain point",
        "Feasible with current technology",
        "Clear target market identified"
      ],
      weaknesses: [
        "Lacks differentiation from existing solutions",
        "Execution plan is too vague",
        "Missing key technical details",
        "Revenue model needs work"
      ],
      risks: [
        "Market is crowded with competitors",
        "Scaling could be challenging",
        "User acquisition costs might be high",
        "Technology dependencies are risky"
      ],
      improvements: [
        "Focus on one killer feature first",
        "Build a working prototype quickly",
        "Talk to 50 potential users",
        "Define clear success metrics"
      ]
    },
    roast: {
      strengths: [
        "At least you're trying something",
        "The problem exists, I'll give you that",
        "You managed to write it down",
        "Shows basic understanding of the space"
      ],
      weaknesses: [
        "This has been done 100 times already",
        "Your 'unique' idea isn't that unique",
        "Execution plan? What execution plan?",
        "Missing literally every important detail"
      ],
      risks: [
        "Nobody will use this",
        "You'll run out of money before launch",
        "Competitors will crush you instantly",
        "This will end up in the startup graveyard"
      ],
      improvements: [
        "Actually talk to real users (not your mom)",
        "Build something people want, not what you think they want",
        "Stop overthinking and start building",
        "Find ONE thing you can do better than everyone else"
      ]
    }
  };

  return critiques[tone] || critiques.soft;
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
