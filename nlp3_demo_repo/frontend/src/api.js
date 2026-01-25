
/**
 * API client for backend communication.
 * Handles HTTP requests and error handling.
 */

class ApiClient {
    constructor(baseUrl) {
        this.baseUrl = baseUrl;
        this.authService = new AuthService(baseUrl);
    }
    
    /**
     * Make authenticated API request
     * @param {string} endpoint - API endpoint
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response data
     */
    async request(endpoint, options = {}) {
        const url = `${this.baseUrl}${endpoint}`;
        const headers = {
            'Content-Type': 'application/json',
            ...this.authService.getAuthHeaders(),
            ...options.headers
        };
        
        try {
            const response = await fetch(url, {
                ...options,
                headers
            });
            
            if (response.status === 401) {
                this.authService.logout();
                throw new Error('Session expired');
            }
            
            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error(`API request failed: ${endpoint}`, error);
            throw error;
        }
    }
    
    /**
     * Get user profile
     * @returns {Promise<Object>} User profile data
     */
    async getUserProfile() {
        return this.request('/user/profile');
    }
    
    /**
     * Update user profile
     * @param {Object} profileData - Profile data to update
     * @returns {Promise<Object>} Updated profile
     */
    async updateProfile(profileData) {
        return this.request('/user/profile', {
            method: 'PUT',
            body: JSON.stringify(profileData)
        });
    }
    
    /**
     * Search for users
     * @param {string} query - Search query
     * @returns {Promise<Array>} Search results
     */
    async searchUsers(query) {
        if (!query || query.trim().length < 2) {
            return [];
        }
        
        return this.request(`/users/search?q=${encodeURIComponent(query)}`);
    }
}

// Initialize global API client
const api = new ApiClient(process.env.API_BASE_URL || 'http://localhost:3000');
