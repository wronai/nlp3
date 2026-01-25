"""
Demo script showcasing NLP3 optimized search capabilities.
"""

import os
import tempfile
import shutil
from pathlib import Path

# Demo repository creation
def create_demo_repo():
    """Create a demo repository with multi-language code examples"""
    
    demo_dir = Path("nlp3_demo_repo")
    if demo_dir.exists():
        shutil.rmtree(demo_dir)
    
    demo_dir.mkdir()
    
    # Python examples
    python_dir = demo_dir / "src" / "auth"
    python_dir.mkdir(parents=True)
    
    (python_dir / "authenticator.py").write_text("""
\"\"\"
Authentication module for user management.
Handles user validation and session management.
\"\"\"

import hashlib
import jwt
from datetime import datetime, timedelta
from typing import Optional, Dict

class UserAuthenticator:
    \"\"\"Handles user authentication and validation.\"\"\"
    
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.sessions = {}
    
    def validate_user(self, username: str, password: str) -> bool:
        \"\"\"Validate user credentials against database.\"\"\"
        # Hash password for comparison
        hashed_password = self._hash_password(password)
        
        # Check against user database (simplified)
        user_data = self._get_user_data(username)
        if not user_data:
            return False
        
        return hashed_password == user_data['password_hash']
    
    def create_session(self, username: str) -> str:
        \"\"\"Create JWT session token for authenticated user.\"\"\"
        payload = {
            'username': username,
            'exp': datetime.utcnow() + timedelta(hours=24),
            'iat': datetime.utcnow()
        }
        token = jwt.encode(payload, self.secret_key, algorithm='HS256')
        self.sessions[token] = username
        return token
    
    def validate_token(self, token: str) -> Optional[str]:
        \"\"\"Validate JWT token and return username.\"\"\"
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            username = payload.get('username')
            
            if username in self.sessions.values():
                return username
            return None
        except jwt.InvalidTokenError:
            return None
    
    def _hash_password(self, password: str) -> str:
        \"\"\"Hash password using SHA-256.\"\"\"
        return hashlib.sha256(password.encode()).hexdigest()
    
    def _get_user_data(self, username: str) -> Optional[Dict]:
        \"\"\"Retrieve user data from database (mock).\"\"\"
        # Mock database
        users = {
            'admin': {'password_hash': hashlib.sha256('admin123'.encode()).hexdigest()},
            'user1': {'password_hash': hashlib.sha256('password1'.encode()).hexdigest()}
        }
        return users.get(username)

def authenticate_request(request_headers: Dict[str, str]) -> Optional[str]:
    \"\"\"Authenticate HTTP request and extract username.\"\"\"
    auth_header = request_headers.get('Authorization')
    if not auth_header:
        return None
    
    try:
        token = auth_header.split(' ')[1]  # Bearer <token>
        auth = UserAuthenticator("secret_key")
        return auth.validate_token(token)
    except (IndexError, AttributeError):
        return None
""")
    
    (python_dir / "validators.py").write_text("""
\"\"\"
Input validation utilities.
\"\"\"

import re
from typing import Any, List, Optional

class InputValidator:
    \"\"\"Validates various input types.\"\"\"
    
    @staticmethod
    def validate_email(email: str) -> bool:
        \"\"\"Validate email format.\"\"\"
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> tuple[bool, List[str]]:
        \"\"\"Validate password strength.\"\"\"
        errors = []
        
        if len(password) < 8:
            errors.append("Password must be at least 8 characters")
        
        if not re.search(r'[A-Z]', password):
            errors.append("Password must contain uppercase letter")
        
        if not re.search(r'[a-z]', password):
            errors.append("Password must contain lowercase letter")
        
        if not re.search(r'\d', password):
            errors.append("Password must contain digit")
        
        return len(errors) == 0, errors
    
    @staticmethod
    def sanitize_input(user_input: str) -> str:
        \"\"\"Sanitize user input to prevent XSS.\"\"\"
        # Remove potentially dangerous characters
        dangerous = ['<', '>', '&', '"', "'", 'javascript:', 'data:']
        sanitized = user_input
        
        for char in dangerous:
            sanitized = sanitized.replace(char, '')
        
        return sanitized.strip()

def validate_api_request(data: Dict[str, Any]) -> tuple[bool, List[str]]:
    \"\"\"Validate API request data.\"\"\"
    errors = []
    
    if not isinstance(data, dict):
        errors.append("Request data must be JSON object")
        return False, errors
    
    required_fields = ['username', 'email', 'password']
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
    
    if 'email' in data and not InputValidator.validate_email(data['email']):
        errors.append("Invalid email format")
    
    if 'password' in data:
        is_valid, pwd_errors = InputValidator.validate_password(data['password'])
        if not is_valid:
            errors.extend(pwd_errors)
    
    return len(errors) == 0, errors
""")
    
    # JavaScript examples
    js_dir = demo_dir / "frontend" / "src"
    js_dir.mkdir(parents=True)
    
    (js_dir / "auth.js").write_text("""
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
""")
    
    (js_dir / "api.js").write_text("""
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
""")
    
    # Go examples
    go_dir = demo_dir / "services" / "auth"
    go_dir.mkdir(parents=True)
    
    (go_dir / "main.go").write_text("""
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"time"
	
	"github.com/dgrijalva/jwt-go"
	"golang.org/x/crypto/bcrypt"
)

// AuthService handles authentication operations
type AuthService struct {
	secretKey []byte
	users     map[string]User
	sessions  map[string]Session
}

// User represents a user account
type User struct {
	Username     string `json:"username"`
	Email        string `json:"email"`
	PasswordHash string `json:"-"`
	CreatedAt    time.Time `json:"created_at"`
}

// Session represents an active user session
type Session struct {
	Username  string    `json:"username"`
	Token     string    `json:"token"`
	ExpiresAt time.Time `json:"expires_at"`
}

// LoginRequest represents login request payload
type LoginRequest struct {
	Username string `json:"username"`
	Password string `json:"password"`
}

// LoginResponse represents login response
type LoginResponse struct {
	Token string      `json:"token"`
	User  interface{} `json:"user"`
}

// NewAuthService creates a new authentication service
func NewAuthService(secretKey string) *AuthService {
	return &AuthService{
		secretKey: []byte(secretKey),
		users:     make(map[string]User),
		sessions:  make(map[string]Session),
	}
}

// ValidateUser validates user credentials
func (s *AuthService) ValidateUser(username, password string) (*User, error) {
	user, exists := s.users[username]
	if !exists {
		return nil, fmt.Errorf("user not found")
	}
	
	err := bcrypt.CompareHashAndPassword([]byte(user.PasswordHash), []byte(password))
	if err != nil {
		return nil, fmt.Errorf("invalid password")
	}
	
	return &user, nil
}

// CreateSession creates a JWT token for authenticated user
func (s *AuthService) CreateSession(username string) (string, error) {
	token := jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.MapClaims{
		"username": username,
		"exp":      time.Now().Add(time.Hour * 24).Unix(),
		"iat":      time.Now().Unix(),
	})
	
	tokenString, err := token.SignedString(s.secretKey)
	if err != nil {
		return "", fmt.Errorf("failed to create token: %w", err)
	}
	
	session := Session{
		Username:  username,
		Token:     tokenString,
		ExpiresAt: time.Now().Add(time.Hour * 24),
	}
	
	s.sessions[tokenString] = session
	return tokenString, nil
}

// ValidateToken validates JWT token and returns username
func (s *AuthService) ValidateToken(tokenString string) (string, error) {
	token, err := jwt.Parse(tokenString, func(token *jwt.Token) (interface{}, error) {
		if _, ok := token.Method.(*jwt.SigningMethodHMAC); !ok {
			return nil, fmt.Errorf("unexpected signing method")
		}
		return s.secretKey, nil
	})
	
	if err != nil {
		return "", fmt.Errorf("invalid token: %w", err)
	}
	
	claims, ok := token.Claims.(jwt.MapClaims)
	if !ok || !token.Valid {
		return "", fmt.Errorf("invalid token claims")
	}
	
	username, ok := claims["username"].(string)
	if !ok {
		return "", fmt.Errorf("username not found in token")
	}
	
	// Check if session exists
	session, exists := s.sessions[tokenString]
	if !exists || time.Now().After(session.ExpiresAt) {
		return "", fmt.Errorf("session expired")
	}
	
	return username, nil
}

// HashPassword hashes password using bcrypt
func (s *AuthService) HashPassword(password string) (string, error) {
	hash, err := bcrypt.GenerateFromPassword([]byte(password), bcrypt.DefaultCost)
	if err != nil {
		return "", fmt.Errorf("failed to hash password: %w", err)
	}
	return string(hash), nil
}

// CreateUser creates a new user account
func (s *AuthService) CreateUser(username, email, password string) error {
	if _, exists := s.users[username]; exists {
		return fmt.Errorf("user already exists")
	}
	
	hashedPassword, err := s.HashPassword(password)
	if err != nil {
		return fmt.Errorf("failed to hash password: %w", err)
	}
	
	user := User{
		Username:     username,
		Email:        email,
		PasswordHash: hashedPassword,
		CreatedAt:    time.Now(),
	}
	
	s.users[username] = user
	return nil
}

// LoginHandler handles login requests
func (s *AuthService) LoginHandler(w http.ResponseWriter, r *http.Request) {
	var req LoginRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "Invalid request body", http.StatusBadRequest)
		return
	}
	
	user, err := s.ValidateUser(req.Username, req.Password)
	if err != nil {
		http.Error(w, "Invalid credentials", http.StatusUnauthorized)
		return
	}
	
	token, err := s.CreateSession(user.Username)
	if err != nil {
		http.Error(w, "Failed to create session", http.StatusInternalServerError)
		return
	}
	
	response := LoginResponse{
		Token: token,
		User:  user,
	}
	
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(response)
}

// AuthMiddleware validates JWT token for protected routes
func (s *AuthService) AuthMiddleware(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		authHeader := r.Header.Get("Authorization")
		if authHeader == "" {
			http.Error(w, "Authorization header required", http.StatusUnauthorized)
			return
		}
		
		tokenString := authHeader[len("Bearer "):]
		username, err := s.ValidateToken(tokenString)
		if err != nil {
			http.Error(w, "Invalid token", http.StatusUnauthorized)
			return
		}
		
		// Add username to context
		ctx := context.WithValue(r.Context(), "username", username)
		next.ServeHTTP(w, r.WithContext(ctx))
	})
}

func main() {
	authService := NewAuthService("your-secret-key")
	
	// Create demo users
	authService.CreateUser("admin", "admin@example.com", "admin123")
	authService.CreateUser("user1", "user1@example.com", "password1")
	
	// Setup routes
	mux := http.NewServeMux()
	mux.HandleFunc("/login", authService.LoginHandler)
	
	// Protected routes
	protected := mux.PathPrefix("/api/").Subrouter()
	protected.Use(authService.AuthMiddleware)
	protected.HandleFunc("/profile", func(w http.ResponseWriter, r *http.Request) {
		username := r.Context().Value("username").(string)
		user := authService.users[username]
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(user)
	})
	
	log.Println("Auth service starting on :8080")
	log.Fatal(http.ListenAndServe(":8080", mux))
}
""")
    
    # README for demo repo
    (demo_dir / "README.md").write_text("""
# NLP3 Demo Repository

Multi-language codebase demonstrating authentication and validation systems.

## Structure

- `src/auth/` - Python authentication module
  - `authenticator.py` - User authentication and session management
  - `validators.py` - Input validation utilities

- `frontend/src/` - JavaScript frontend code
  - `auth.js` - Client-side authentication
  - `api.js` - API client with error handling

- `services/auth/` - Go backend service
  - `main.go` - HTTP API with JWT authentication

## Features Demonstrated

- User authentication and validation
- Session management with JWT
- Input sanitization and validation
- Multi-language implementations
- Error handling patterns
- API design patterns

## Search Examples

Try searching for:
- "authentication" - Find auth-related code
- "validate" - Find validation functions  
- "token" - Find token handling code
- "user input" - Semantic search for input handling
- "session management" - Find session code
""")
    
    return demo_dir


def run_demo():
    """Run the demo showcasing search capabilities"""
    
    print("🚀 NLP3 Optimized Search Demo")
    print("=" * 50)
    
    # Create demo repository
    print("📁 Creating demo repository...")
    demo_repo = create_demo_repo()
    print(f"✅ Demo repo created at: {demo_repo}")
    
    # Initialize search engine
    print("\n🔍 Initializing search engine...")
    from nlp3.search import OptimizedSearchEngine, SearchQuery, SearchType
    
    engine = OptimizedSearchEngine(str(demo_repo))
    
    # Index repository
    print("📚 Indexing repository...")
    stats = engine.index_repository()
    print(f"✅ Indexed {stats['total_files']} files, {stats['total_nodes']} nodes")
    print(f"⏱️  Time: {stats['total_time']:.2f}s")
    print(f"🌐 Languages: {', '.join(stats['languages'].keys())}")
    
    # Demo searches
    print("\n🎯 Demo Searches:")
    print("-" * 30)
    
    searches = [
        ("authentication", SearchType.HYBRID),
        ("validate input", SearchType.SEMANTIC),
        ("token", SearchType.SYNTACTIC),
        ("user session", SearchType.HYBRID),
        ("password hashing", SearchType.SEMANTIC),
        ("API request", SearchType.SYNTACTIC),
    ]
    
    for query_text, search_type in searches:
        print(f"\n🔍 Searching: '{query_text}' ({search_type.value})")
        
        query = SearchQuery(
            text=query_text,
            search_type=search_type,
            limit=5
        )
        
        results = engine.search(query)
        
        if results:
            for i, result in enumerate(results, 1):
                node = result.node
                print(f"  {i}. [{result.score:.3f}] {node.display_name}")
                print(f"     📄 {node.file_path}:{node.range.start.line if node.range else '?'}")
                print(f"     🏷️  {node.node_type.value} | {node.language.value}")
                if result.explanation:
                    print(f"     💡 {result.explanation}")
        else:
            print("  No results found")
    
    # Show statistics
    print("\n📊 Search Engine Statistics:")
    print("-" * 30)
    engine_stats = engine.get_statistics()
    
    repo_stats = engine_stats['repository']
    print(f"📁 Repository: {repo_stats['total_files']} files, {repo_stats['total_nodes']} nodes")
    
    index_stats = engine_stats['indexing']
    print(f"🔍 Text Index: {index_stats['text_index_size']['total_nodes']} nodes")
    print(f"🧠 Vector Index: {index_stats['vector_index_size']['total_nodes']} nodes")
    print(f"💾 AST Cache: {index_stats['ast_cache_size']['active_entries']} entries")
    print(f"⚡ Query Cache: {index_stats['query_cache_size']['active_entries']} entries")
    
    perf_stats = engine_stats['performance']
    if perf_stats['cache_hit_rate'] > 0:
        print(f"🎯 Cache Hit Rate: {perf_stats['cache_hit_rate']:.2%}")
    
    print(f"\n✨ Demo completed! Repository at: {demo_repo}")
    print(f"💡 Try: nlp3-search search 'authentication' {demo_repo}")
    
    return demo_repo


if __name__ == "__main__":
    demo_repo = run_demo()
