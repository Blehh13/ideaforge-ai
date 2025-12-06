// IdeaForge Frontend - Integrated with Backend API
let currentTone = 'soft';
let currentUser = null;

// Initialize app
document.addEventListener('DOMContentLoaded', async () => {
  updateDifficultyLabel();
  checkAuthentication();
  setupEventListeners();
});

// Check if user is authenticated
function checkAuthentication() {
  if (api.isAuthenticated()) {
    currentUser = api.getCurrentUser();
    updateUIForAuthenticatedUser();
  } else {
    updateUIForGuestUser();
  }
}

// Update UI for authenticated users
function updateUIForAuthenticatedUser() {
  const nav = document.querySelector('.nav');
  nav.innerHTML = `
    <a href="#" class="nav-link active" data-page="home" onclick="showPage('home')">Home</a>
    <a href="#" class="nav-link" data-page="generator" onclick="showPage('generator')">Generate</a>
    <a href="#" class="nav-link" data-page="rating" onclick="showPage('rating')">Rate</a>
    <a href="#" class="nav-link" data-page="critique" onclick="showPage('critique')">Critique</a>
    <a href="#" class="nav-link" data-page="dashboard" onclick="showPage('dashboard')">Dashboard</a>
    <button class="btn btn-ghost" onclick="handleLogout()">Logout</button>
  `;
}

// Update UI for guest users
function updateUIForGuestUser() {
  const nav = document.querySelector('.nav');
  nav.innerHTML = `
    <a href="#" class="nav-link active" data-page="home" onclick="showPage('home')">Home</a>
    <button class="btn btn-primary" onclick="showAuthModal('login')">Login</button>
    <button class="btn btn-secondary" onclick="showAuthModal('register')">Sign Up</button>
  `;
}

// Setup event listeners
function setupEventListeners() {
  // Close modal on outside click
  window.onclick = function (event) {
    const modal = document.getElementById('authModal');
    if (event.target === modal) {
      modal.style.display = 'none';
    }
  };
}

// Show authentication modal
function showAuthModal(mode) {
  const modalHTML = `
    <div id="authModal" style="display: flex; position: fixed; z-index: 1000; left: 0; top: 0; width: 100%; height: 100%; background-color: rgba(0,0,0,0.5); align-items: center; justify-content: center;">
      <div style="background: var(--color-surface); padding: var(--space-2xl); border-radius: var(--radius-xl); max-width: 400px; width: 90%;">
        <h2 style="margin-bottom: var(--space-lg);">${mode === 'login' ? 'Login' : 'Sign Up'}</h2>
        <form id="authForm" onsubmit="handleAuth(event, '${mode}')">
          ${mode === 'register' ? `
            <div class="form-group">
              <label class="form-label">Full Name</label>
              <input type="text" class="form-input" id="fullName" placeholder="John Doe">
            </div>
            <div class="form-group">
              <label class="form-label">Username</label>
              <input type="text" class="form-input" id="username" required placeholder="johndoe">
            </div>
          ` : ''}
          <div class="form-group">
            <label class="form-label">Email</label>
            <input type="email" class="form-input" id="email" required placeholder="you@example.com">
          </div>
          <div class="form-group">
            <label class="form-label">Password</label>
            <input type="password" class="form-input" id="password" required placeholder="••••••••" ${mode === 'register' ? 'minlength="8"' : ''}>
          </div>
          <div id="authError" style="color: var(--color-error); margin-bottom: var(--space-md); display: none;"></div>
          <button type="submit" class="btn btn-primary" style="width: 100%; margin-bottom: var(--space-sm);">
            ${mode === 'login' ? 'Login' : 'Create Account'}
          </button>
          <button type="button" class="btn btn-ghost" style="width: 100%;" onclick="closeAuthModal()">Cancel</button>
        </form>
        ${mode === 'login' ? `
          <p style="text-align: center; margin-top: var(--space-md); color: var(--color-text-secondary);">
            Don't have an account? <a href="#" onclick="showAuthModal('register')" style="color: var(--color-accent);">Sign up</a>
          </p>
        ` : `
          <p style="text-align: center; margin-top: var(--space-md); color: var(--color-text-secondary);">
            Already have an account? <a href="#" onclick="showAuthModal('login')" style="color: var(--color-accent);">Login</a>
          </p>
        `}
      </div>
    </div>
  `;

  // Remove existing modal if any
  const existingModal = document.getElementById('authModal');
  if (existingModal) {
    existingModal.remove();
  }

  document.body.insertAdjacentHTML('beforeend', modalHTML);
}

// Close auth modal
function closeAuthModal() {
  const modal = document.getElementById('authModal');
  if (modal) {
    modal.remove();
  }
}

// Handle authentication
async function handleAuth(event, mode) {
  event.preventDefault();

  const email = document.getElementById('email').value;
  const password = document.getElementById('password').value;
  const errorDiv = document.getElementById('authError');

  try {
    if (mode === 'register') {
      const username = document.getElementById('username').value;
      const fullName = document.getElementById('fullName').value;

      await api.register(email, username, password, fullName);
      // Auto-login after registration
      currentUser = await api.login(email, password);
    } else {
      currentUser = await api.login(email, password);
    }

    closeAuthModal();
    updateUIForAuthenticatedUser();
    showPage('home');
  } catch (error) {
    errorDiv.textContent = error.message;
    errorDiv.style.display = 'block';
  }
}

// Handle logout
async function handleLogout() {
  await api.logout();
  currentUser = null;
  updateUIForGuestUser();
  showPage('home');
}

// Page Navigation
function showPage(pageId) {
  // Check authentication for protected pages
  const protectedPages = ['generator', 'rating', 'critique', 'dashboard'];
  if (protectedPages.includes(pageId) && !api.isAuthenticated()) {
    showAuthModal('login');
    return;
  }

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

  // Load page-specific data
  if (pageId === 'dashboard') {
    loadDashboard();
  }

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

// Generate Ideas (with real API)
async function generateIdeas(event) {
  event.preventDefault();

  const domain = document.getElementById('domain').value;
  const difficulty = parseInt(document.getElementById('difficulty').value);
  const constraints = document.getElementById('constraints').value;

  // Show loading state
  const resultsDiv = document.getElementById('generatorResults');
  const cardsDiv = document.getElementById('ideaCards');
  resultsDiv.style.display = 'block';
  cardsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating ideas with AI...</div>';

  try {
    const response = await api.generateIdeas(domain, difficulty, constraints, 3);
    displayIdeas(response.ideas);
  } catch (error) {
    cardsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error: ${error.message}. Please try again.
    </div>`;
  }
}

function displayIdeas(ideas) {
  const cardsDiv = document.getElementById('ideaCards');
  cardsDiv.innerHTML = ideas.map(idea => `
    <div class="card" style="cursor: default;">
      <h4 style="font-size: 1.25rem; margin-bottom: 0.5rem;">${idea.title}</h4>
      <p style="font-size: 0.875rem; color: var(--color-text-tertiary); font-style: italic; margin-bottom: 1rem;">
        ${idea.hook || 'Your next big project'}
      </p>
      <p style="color: var(--color-text-secondary); margin-bottom: 1rem;">
        ${idea.description}
      </p>
      ${idea.tech_stack && idea.tech_stack.length > 0 ? `
        <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
          ${idea.tech_stack.map(tech => `<span class="badge">${tech}</span>`).join('')}
        </div>
      ` : ''}
    </div>
  `).join('');
}

// Rate Idea (with real API)
async function rateIdea(event) {
  event.preventDefault();

  const description = document.getElementById('ideaDescription').value;

  // Show loading state
  const resultsDiv = document.getElementById('ratingResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Analyzing your idea with AI...</div>';

  try {
    const rating = await api.rateIdea(description);
    displayRating(rating);
  } catch (error) {
    resultsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error: ${error.message}. Please try again.
    </div>`;
  }
}

function displayRating(rating) {
  const resultsDiv = document.getElementById('ratingResults');

  // Restore the original HTML structure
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

  // Animate number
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

  // Animate circle
  circleElement.style.strokeDashoffset = offset;
}

function animateCategory(category, value) {
  const barElement = document.getElementById(`${category}Bar`);
  const scoreElement = document.getElementById(`${category}Score`);

  // Animate bar
  setTimeout(() => {
    barElement.style.width = `${value}%`;
  }, 100);

  // Animate number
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

// Critique Idea (with real API)
async function critiqueIdea(event) {
  event.preventDefault();

  const description = document.getElementById('critiqueDescription').value;

  // Show loading state
  const resultsDiv = document.getElementById('critiqueResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating critique with AI...</div>';

  try {
    const critique = await api.critiqueIdea(description, currentTone);
    displayCritique(critique);
  } catch (error) {
    resultsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error: ${error.message}. Please try again.
    </div>`;
  }
}

function displayCritique(critique) {
  const resultsDiv = document.getElementById('critiqueResults');

  // Restore the original HTML structure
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

  // Populate lists
  populateList('strengthsList', critique.strengths);
  populateList('weaknessesList', critique.weaknesses);
  populateList('risksList', critique.risks);
  populateList('improvementsList', critique.improvements);
}

function populateList(listId, items) {
  const list = document.getElementById(listId);
  list.innerHTML = items.map(item => `<li>${item}</li>`).join('');
}

// Dashboard functionality
async function loadDashboard() {
  const dashboardDiv = document.getElementById('dashboard');
  if (!dashboardDiv) return;

  dashboardDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Loading your ideas...</div>';

  try {
    const ideas = await api.listIdeas({ limit: 20 });
    displayDashboard(ideas);
  } catch (error) {
    dashboardDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error loading dashboard: ${error.message}
    </div>`;
  }
}

function displayDashboard(ideas) {
  const dashboardDiv = document.getElementById('dashboard');

  if (ideas.length === 0) {
    dashboardDiv.innerHTML = `
      <div style="text-align: center; padding: var(--space-3xl);">
        <h2>No ideas yet!</h2>
        <p class="text-muted">Start by generating some ideas or rating your own.</p>
        <button class="btn btn-primary" onclick="showPage('generator')" style="margin-top: var(--space-lg);">
          Generate Ideas
        </button>
      </div>
    `;
    return;
  }

  dashboardDiv.innerHTML = `
    <div class="container" style="padding: 3rem 0;">
      <h2 style="margin-bottom: 2rem;">Your Ideas</h2>
      <div class="grid grid-2">
        ${ideas.map(idea => `
          <div class="card" style="cursor: default;">
            <h4 style="font-size: 1.25rem; margin-bottom: 0.5rem;">${idea.title}</h4>
            ${idea.hook ? `
              <p style="font-size: 0.875rem; color: var(--color-text-tertiary); font-style: italic; margin-bottom: 1rem;">
                ${idea.hook}
              </p>
            ` : ''}
            <p style="color: var(--color-text-secondary); margin-bottom: 1rem;">
              ${idea.description.substring(0, 150)}${idea.description.length > 150 ? '...' : ''}
            </p>
            ${idea.tech_stack && idea.tech_stack.length > 0 ? `
              <div style="display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 1rem;">
                ${idea.tech_stack.slice(0, 4).map(tech => `<span class="badge">${tech}</span>`).join('')}
              </div>
            ` : ''}
            <div style="font-size: 0.75rem; color: var(--color-text-tertiary);">
              Created ${new Date(idea.created_at).toLocaleDateString()}
            </div>
          </div>
        `).join('')}
      </div>
    </div>
  `;
}
