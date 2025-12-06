// API Client for IdeaForge Backend
class APIClient {
    constructor() {
        // Use environment variable in production, localhost in development
        const isDevelopment = window.location.hostname === 'localhost' ||
            window.location.hostname === '127.0.0.1';

        this.baseURL = isDevelopment
            ? 'http://localhost:8000/api'
            : '/api'; // Vercel will proxy to Railway backend

        this.token = localStorage.getItem('access_token');
        this.refreshToken = localStorage.getItem('refresh_token');
    }

    // Set authentication token
    setToken(accessToken, refreshToken) {
        this.token = accessToken;
        this.refreshToken = refreshToken;
        localStorage.setItem('access_token', accessToken);
        localStorage.setItem('refresh_token', refreshToken);
    }

    // Clear authentication
    clearAuth() {
        this.token = null;
        this.refreshToken = null;
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
    }

    // Get current user
    getCurrentUser() {
        const userStr = localStorage.getItem('current_user');
        return userStr ? JSON.parse(userStr) : null;
    }

    // Set current user
    setCurrentUser(user) {
        localStorage.setItem('current_user', JSON.stringify(user));
    }

    // Make authenticated request
    async request(endpoint, options = {}) {
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers,
        };

        if (this.token) {
            headers['Authorization'] = `Bearer ${this.token}`;
        }

        const config = {
            ...options,
            headers,
        };

        try {
            const response = await fetch(`${this.baseURL}${endpoint}`, config);

            // Handle 401 Unauthorized
            if (response.status === 401) {
                this.clearAuth();
                window.location.hash = '#login';
                throw new Error('Authentication required');
            }

            // Handle rate limiting
            if (response.status === 429) {
                throw new Error('Too many requests. Please try again later.');
            }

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

    // Authentication endpoints
    async register(email, username, password, fullName) {
        const data = await this.request('/auth/register', {
            method: 'POST',
            body: JSON.stringify({
                email,
                username,
                password,
                full_name: fullName
            }),
        });
        return data;
    }

    async login(email, password) {
        const data = await this.request('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, password }),
        });

        this.setToken(data.access_token, data.refresh_token);

        // Get user profile
        const user = await this.getProfile();
        this.setCurrentUser(user);

        return user;
    }

    async logout() {
        try {
            await this.request('/auth/logout', { method: 'POST' });
        } finally {
            this.clearAuth();
        }
    }

    async getProfile() {
        return await this.request('/auth/me');
    }

    async updateProfile(updates) {
        const data = await this.request('/auth/profile', {
            method: 'PUT',
            body: JSON.stringify(updates),
        });
        this.setCurrentUser(data);
        return data;
    }

    // Idea endpoints
    async generateIdeas(domain, difficulty, constraints, count = 3) {
        return await this.request('/ideas/generate', {
            method: 'POST',
            body: JSON.stringify({ domain, difficulty, constraints, count }),
        });
    }

    async createIdea(ideaData) {
        return await this.request('/ideas/', {
            method: 'POST',
            body: JSON.stringify(ideaData),
        });
    }

    async listIdeas(params = {}) {
        const queryString = new URLSearchParams(params).toString();
        return await this.request(`/ideas/?${queryString}`);
    }

    async getIdea(ideaId) {
        return await this.request(`/ideas/${ideaId}`);
    }

    async updateIdea(ideaId, updates) {
        return await this.request(`/ideas/${ideaId}`, {
            method: 'PUT',
            body: JSON.stringify(updates),
        });
    }

    async deleteIdea(ideaId) {
        return await this.request(`/ideas/${ideaId}`, {
            method: 'DELETE',
        });
    }

    async getIdeaVersions(ideaId) {
        return await this.request(`/ideas/${ideaId}/versions`);
    }

    // Rating endpoints
    async rateIdea(ideaDescription, ideaId = null) {
        return await this.request('/ratings/', {
            method: 'POST',
            body: JSON.stringify({
                idea_description: ideaDescription,
                idea_id: ideaId,
            }),
        });
    }

    async getRating(ideaId) {
        return await this.request(`/ratings/${ideaId}`);
    }

    // Critique endpoints
    async critiqueIdea(ideaDescription, tone, ideaId = null) {
        return await this.request('/critiques/', {
            method: 'POST',
            body: JSON.stringify({
                idea_description: ideaDescription,
                tone,
                idea_id: ideaId,
            }),
        });
    }

    async getCritique(ideaId) {
        return await this.request(`/critiques/${ideaId}`);
    }

    // Check if user is authenticated
    isAuthenticated() {
        return !!this.token;
    }
}

// Export singleton instance
const api = new APIClient();
