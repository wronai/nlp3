
/**
 * Authentication module for frontend.
 * Handles login, logout, and session management.
 */

class AuthService {
    constructor(apiUrl) {
        this.apiUrl = apiUrl;
        this.token = localStorage.getItem('authToken');
    }
    
    /**
     * Authenticate user with credentials
     * @param {string} username - User username
     * @param {string} password - User password
     * @returns {Promise<Object>} Authentication result
     */
    async login(username, password) {
        try {
            const response = await fetch(`${this.apiUrl}/login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ username, password })
            });
            
            if (!response.ok) {
                throw new Error('Authentication failed');
            }
            
            const data = await response.json();
            this.token = data.token;
            localStorage.setItem('authToken', this.token);
            
            return { success: true, user: data.user };
        } catch (error) {
            console.error('Login error:', error);
            return { success: false, error: error.message };
        }
    }
    
    /**
     * Logout user and clear session
     */
    logout() {
        this.token = null;
        localStorage.removeItem('authToken');
        window.location.href = '/login';
    }
    
    /**
     * Check if user is authenticated
     * @returns {boolean} Authentication status
     */
    isAuthenticated() {
        return !!this.token;
    }
    
    /**
     * Get authorization headers for API requests
     * @returns {Object} Headers object
     */
    getAuthHeaders() {
        return this.token ? {
            'Authorization': `Bearer ${this.token}`
        } : {};
    }
    
    /**
     * Validate user input
     * @param {string} input - User input to validate
     * @returns {boolean} Validation result
     */
    validateInput(input) {
        if (!input || typeof input !== 'string') {
            return false;
        }
        
        // Remove potentially dangerous content
        const sanitized = input.replace(/<[^>]*>/g, '').trim();
        return sanitized.length > 0 && sanitized.length <= 1000;
    }
}

// Export for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = AuthService;
}
