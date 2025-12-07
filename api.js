// API Client for IdeaForge Backend
class APIClient {
    constructor() {
        this.baseURL = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
            ? 'http://localhost:8000'
            : 'https://your-backend-url.com';
    }

    async request(endpoint, options = {}) {
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers,
        };

        const config = {
            ...options,
            headers,
        };

        try {
            const response = await fetch(`${this.baseURL}${endpoint}`, config);

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Request failed');
            }

            return await response.json();
        } catch (error) {
            console.error('API request failed:', error);
            throw error;
        }
    }

    // Idea endpoints
    async generateIdeas(domain, difficulty, constraints, count = 3) {
        return await this.request('/api/ideas/generate', {
            method: 'POST',
            body: JSON.stringify({ domain, difficulty, constraints, count }),
        });
    }

    // Rating endpoints
    async rateIdea(ideaDescription) {
        return await this.request('/api/ratings/', {
            method: 'POST',
            body: JSON.stringify({ idea_description: ideaDescription }),
        });
    }

    // Critique endpoints
    async critiqueIdea(ideaDescription, tone) {
        return await this.request('/api/critiques/', {
            method: 'POST',
            body: JSON.stringify({ idea_description: ideaDescription, tone }),
        });
    }

    // Chatbot endpoints
    async chat(message, history = []) {
        return await this.request('/api/chat/', {
            method: 'POST',
            body: JSON.stringify({ message, history }),
        });
    }
}

// Export singleton instance
const api = new APIClient();
