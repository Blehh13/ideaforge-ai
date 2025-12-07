// IdeaForge Frontend - With Backend API and Chatbot
let currentTone = 'soft';
let chatHistory = [];
let chatOpen = false;

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
  updateDifficultyLabel();
  updateNavigation();
  createChatbot();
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

// Create Chatbot UI
function createChatbot() {
  const chatHTML = `
    <div id="chatbot" class="chatbot ${chatOpen ? 'open' : ''}">
      <div class="chat-header" onclick="toggleChat()">
        <span>💬 AI Assistant</span>
        <span class="chat-toggle">${chatOpen ? '−' : '+'}</span>
      </div>
      <div class="chat-messages" id="chatMessages"></div>
      <div class="chat-input-container">
        <input type="text" id="chatInput" placeholder="Ask me anything..." onkeypress="if(event.key==='Enter') sendMessage()">
        <button onclick="sendMessage()">Send</button>
      </div>
    </div>
    <button class="chat-fab" onclick="toggleChat()">💬</button>
  `;

  document.body.insertAdjacentHTML('beforeend', chatHTML);
}

// Toggle chatbot
function toggleChat() {
  chatOpen = !chatOpen;
  const chatbot = document.getElementById('chatbot');
  chatbot.classList.toggle('open');
}

// Send chat message
async function sendMessage() {
  const input = document.getElementById('chatInput');
  const message = input.value.trim();

  if (!message) return;

  // Add user message to UI
  addMessageToUI('user', message);
  input.value = '';

  // Add to history
  chatHistory.push({ role: 'user', content: message });

  // Show typing indicator
  addMessageToUI('assistant', '...', true);

  try {
    const response = await api.chat(message, chatHistory);

    // Remove typing indicator
    const messages = document.getElementById('chatMessages');
    messages.removeChild(messages.lastChild);

    // Add assistant response
    addMessageToUI('assistant', response.response);
    chatHistory.push({ role: 'assistant', content: response.response });

  } catch (error) {
    const messages = document.getElementById('chatMessages');
    messages.removeChild(messages.lastChild);
    addMessageToUI('assistant', 'Sorry, I encountered an error. Please try again.');
  }
}

// Add message to UI
function addMessageToUI(role, content, isTyping = false) {
  const messages = document.getElementById('chatMessages');
  const messageDiv = document.createElement('div');
  messageDiv.className = `chat-message ${role}${isTyping ? ' typing' : ''}`;
  messageDiv.textContent = content;
  messages.appendChild(messageDiv);
  messages.scrollTop = messages.scrollHeight;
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

// Generate Ideas (using backend)
async function generateIdeas(event) {
  event.preventDefault();

  const domain = document.getElementById('domain').value;
  const difficulty = parseInt(document.getElementById('difficulty').value);
  const constraints = document.getElementById('constraints').value;

  const resultsDiv = document.getElementById('generatorResults');
  const cardsDiv = document.getElementById('ideaCards');
  resultsDiv.style.display = 'block';
  cardsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating ideas with AI...</div>';

  try {
    const response = await api.generateIdeas(domain, difficulty, constraints, 3);
    displayIdeas(response.ideas);
  } catch (error) {
    cardsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error: ${error.message}. Make sure the backend is running.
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

// Rate Idea (using backend)
async function rateIdea(event) {
  event.preventDefault();

  const description = document.getElementById('ideaDescription').value;

  const resultsDiv = document.getElementById('ratingResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Analyzing your idea with AI...</div>';

  try {
    const rating = await api.rateIdea(description);
    displayRating(rating);
  } catch (error) {
    resultsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error: ${error.message}. Make sure the backend is running.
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

// Critique Idea (using backend)
async function critiqueIdea(event) {
  event.preventDefault();

  const description = document.getElementById('critiqueDescription').value;

  const resultsDiv = document.getElementById('critiqueResults');
  resultsDiv.style.display = 'block';
  resultsDiv.innerHTML = '<div class="loading"><div class="spinner"></div> Generating critique with AI...</div>';

  try {
    const critique = await api.critiqueIdea(description, currentTone);
    displayCritique(critique);
  } catch (error) {
    resultsDiv.innerHTML = `<div style="color: var(--color-error); padding: var(--space-lg);">
      Error: ${error.message}. Make sure the backend is running.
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
