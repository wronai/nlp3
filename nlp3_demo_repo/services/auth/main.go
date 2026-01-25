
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
