package main

import (
	"context"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
	"time"
	
	"github.com/gorilla/mux"
	"github.com/joho/godotenv"
	"golang.org/x/crypto/bcrypt"
	"gorm.io/driver/postgres"
	"gorm.io/gorm"
)

// User model with authentication
type User struct {
	ID        uint      `json:"id" gorm:"primaryKey"`
	Username  string    `json:"username" gorm:"unique;not null"`
	Email     string    `json:"email" gorm:"unique;not null"`
	Password  string    `json:"-" gorm:"not null"`
	CreatedAt time.Time `json:"created_at"`
	UpdatedAt time.Time `json:"updated_at"`
	DeletedAt gorm.DeletedAt `json:"-" gorm:"index"`
}

// AuthService handles user authentication
type AuthService struct {
	db *gorm.DB
}

// NewAuthService creates a new authentication service
func NewAuthService(db *gorm.DB) *AuthService {
	return &AuthService{db: db}
}

// HashPassword hashes password using bcrypt
func (s *AuthService) HashPassword(password string) (string, error) {
	hash, err := bcrypt.GenerateFromPassword([]byte(password), bcrypt.DefaultCost)
	if err != nil {
		return "", fmt.Errorf("failed to hash password: %w", err)
	}
	return string(hash), nil
}

// ValidateUser validates user credentials
func (s *AuthService) ValidateUser(username, password string) (*User, error) {
	var user User
	if err := s.db.Where("username = ?", username).First(&user).Error; err != nil {
		return nil, fmt.Errorf("user not found: %w", err)
	}
	
	if err := bcrypt.CompareHashAndPassword([]byte(user.Password), []byte(password)); err != nil {
		return nil, fmt.Errorf("invalid password: %w", err)
	}
	
	return &user, nil
}

// CreateUser creates a new user account
func (s *AuthService) CreateUser(username, email, password string) error {
	hashedPassword, err := s.HashPassword(password)
	if err != nil {
		return fmt.Errorf("failed to hash password: %w", err)
	}
	
	user := User{
		Username: username,
		Email:    email,
		Password: hashedPassword,
	}
	
	if err := s.db.Create(&user).Error; err != nil {
		return fmt.Errorf("failed to create user: %w", err)
	}
	
	return nil
}

// ML Model service
type MLModelService struct {
	db *gorm.DB
}

type Model struct {
	ID          uint      `json:"id" gorm:"primaryKey"`
	Name        string    `json:"name" gorm:"not null"`
	Type        string    `json:"type" gorm:"not null"`
	Version     string    `json:"version" gorm:"not null"`
	FilePath    string    `json:"file_path" gorm:"not null"`
	Metadata    string    `json:"metadata" gorm:"type:text"`
	IsActive    bool      `json:"is_active" gorm:"default:true"`
	CreatedAt   time.Time `json:"created_at"`
	UpdatedAt   time.Time `json:"updated_at"`
}

type PredictionRequest struct {
	ModelID uint     `json:"model_id"`
	Data    []float64 `json:"data"`
}

type PredictionResponse struct {
	Prediction float64   `json:"prediction"`
	Confidence float64   `json:"confidence"`
	Metadata   string    `json:"metadata"`
	ProcessTime time.Duration `json:"process_time"`
}

func NewMLModelService(db *gorm.DB) *MLModelService {
	return &MLModelService{db: db}
}

// TrainModel starts model training
func (s *MLModelService) TrainModel(modelName string, config map[string]interface{}) (*Model, error) {
	model := Model{
		Name:     modelName,
		Type:     "neural_network",
		Version:  "1.0.0",
		FilePath: fmt.Sprintf("/models/%s_v1.0.0.pkl", modelName),
		Metadata: serializeConfig(config),
	}
	
	if err := s.db.Create(&model).Error; err != nil {
		return nil, fmt.Errorf("failed to create model: %w", err)
	}
	
	// Simulate training process
	go func() {
		s.simulateTraining(model.ID)
	}()
	
	return &model, nil
}

// Predict makes predictions using the model
func (s *MLModelService) Predict(req PredictionRequest) (*PredictionResponse, error) {
	start := time.Now()
	
	var model Model
	if err := s.db.First(&model, req.ModelID).Error; err != nil {
		return nil, fmt.Errorf("model not found: %w", err)
	}
	
	if !model.IsActive {
		return nil, fmt.Errorf("model is not active")
	}
	
	// Simulate prediction
	prediction := s.simulatePrediction(req.Data)
	confidence := 0.85 + (float64(len(req.Data)) % 10) / 100.0
	
	return &PredictionResponse{
		Prediction:  prediction,
		Confidence: confidence,
		Metadata:    model.Metadata,
		ProcessTime: time.Since(start),
	}, nil
}

func (s *MLModelService) simulateTraining(modelID uint) {
	time.Sleep(5 * time.Second) // Simulate training time
	
	s.db.Model(&Model{}).Where("id = ?", modelID).Update("is_active", true)
	log.Printf("Model %d training completed", modelID)
}

func (s *MLModelService) simulatePrediction(data []float64) float64 {
	if len(data) == 0 {
		return 0.0
	}
	
	sum := 0.0
	for _, val := range data {
		sum += val
	}
	
	return sum / float64(len(data))
}

func serializeConfig(config map[string]interface{}) string {
	data, _ := json.Marshal(config)
	return string(data)
}

// HTTP Handlers
type Server struct {
	authService *AuthService
	mlService   *MLModelService
}

func NewServer(db *gorm.DB) *Server {
	return &Server{
		authService: NewAuthService(db),
		mlService:   NewMLModelService(db),
	}
}

// Register user handler
func (s *Server) RegisterUser(w http.ResponseWriter, r *http.Request) {
	var req struct {
		Username string `json:"username"`
		Email    string `json:"email"`
		Password string `json:"password"`
	}
	
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "Invalid request", http.StatusBadRequest)
		return
	}
	
	if err := s.authService.CreateUser(req.Username, req.Email, req.Password); err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}
	
	w.WriteHeader(http.StatusCreated)
	json.NewEncoder(w).Encode(map[string]string{"message": "User created successfully"})
}

// Login handler
func (s *Server) Login(w http.ResponseWriter, r *http.Request) {
	var req struct {
		Username string `json:"username"`
		Password string `json:"password"`
	}
	
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "Invalid request", http.StatusBadRequest)
		return
	}
	
	user, err := s.authService.ValidateUser(req.Username, req.Password)
	if err != nil {
		http.Error(w, "Invalid credentials", http.StatusUnauthorized)
		return
	}
	
	json.NewEncoder(w).Encode(user)
}

// Predict handler
func (s *Server) Predict(w http.ResponseWriter, r *http.Request) {
	var req PredictionRequest
	
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "Invalid request", http.StatusBadRequest)
		return
	}
	
	resp, err := s.mlService.Predict(req)
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}
	
	json.NewEncoder(w).Encode(resp)
}

// Train model handler
func (s *Server) TrainModel(w http.ResponseWriter, r *http.Request) {
	var req struct {
		ModelName string                 `json:"model_name"`
		Config    map[string]interface{} `json:"config"`
	}
	
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "Invalid request", http.StatusBadRequest)
		return
	}
	
	model, err := s.mlService.TrainModel(req.ModelName, req.Config)
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}
	
	json.NewEncoder(w).Encode(model)
}

func main() {
	// Load environment variables
	if err := godotenv.Load(); err != nil {
		log.Println("No .env file found")
	}
	
	// Database connection
	dbHost := os.Getenv("DB_HOST")
	dbPort := os.Getenv("DB_PORT")
	dbUser := os.Getenv("DB_USER")
	dbPassword := os.Getenv("DB_PASSWORD")
	dbName := os.Getenv("DB_NAME")
	
	dsn := fmt.Sprintf("host=%s port=%s user=%s password=%s dbname=%s sslmode=disable",
		dbHost, dbPort, dbUser, dbPassword, dbName)
	
	db, err := gorm.Open(postgres.Open(dsn), &gorm.Config{})
	if err != nil {
		log.Fatal("Failed to connect to database:", err)
	}
	
	// Auto migrate tables
	if err := db.AutoMigrate(&User{}, &Model{}); err != nil {
		log.Fatal("Failed to migrate database:", err)
	}
	
	// Create server
	server := NewServer(db)
	
	// Setup routes
	r := mux.NewRouter()
	r.HandleFunc("/api/register", server.RegisterUser).Methods("POST")
	r.HandleFunc("/api/login", server.Login).Methods("POST")
	r.HandleFunc("/api/predict", server.Predict).Methods("POST")
	r.HandleFunc("/api/train", server.TrainModel).Methods("POST")
	
	// Start server
	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	
	log.Printf("Server starting on port %s", port)
	if err := http.ListenAndServe(":"+port, r); err != nil {
		log.Fatal("Server failed to start:", err)
	}
}
