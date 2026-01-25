
"""
Authentication module for user management.
Handles user validation and session management.
"""

import hashlib
import jwt
from datetime import datetime, timedelta
from typing import Optional, Dict

class UserAuthenticator:
    """Handles user authentication and validation."""
    
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.sessions = {}
    
    def validate_user(self, username: str, password: str) -> bool:
        """Validate user credentials against database."""
        # Hash password for comparison
        hashed_password = self._hash_password(password)
        
        # Check against user database (simplified)
        user_data = self._get_user_data(username)
        if not user_data:
            return False
        
        return hashed_password == user_data['password_hash']
    
    def create_session(self, username: str) -> str:
        """Create JWT session token for authenticated user."""
        payload = {
            'username': username,
            'exp': datetime.utcnow() + timedelta(hours=24),
            'iat': datetime.utcnow()
        }
        token = jwt.encode(payload, self.secret_key, algorithm='HS256')
        self.sessions[token] = username
        return token
    
    def validate_token(self, token: str) -> Optional[str]:
        """Validate JWT token and return username."""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            username = payload.get('username')
            
            if username in self.sessions.values():
                return username
            return None
        except jwt.InvalidTokenError:
            return None
    
    def _hash_password(self, password: str) -> str:
        """Hash password using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def _get_user_data(self, username: str) -> Optional[Dict]:
        """Retrieve user data from database (mock)."""
        # Mock database
        users = {
            'admin': {'password_hash': hashlib.sha256('admin123'.encode()).hexdigest()},
            'user1': {'password_hash': hashlib.sha256('password1'.encode()).hexdigest()}
        }
        return users.get(username)

def authenticate_request(request_headers: Dict[str, str]) -> Optional[str]:
    """Authenticate HTTP request and extract username."""
    auth_header = request_headers.get('Authorization')
    if not auth_header:
        return None
    
    try:
        token = auth_header.split(' ')[1]  # Bearer <token>
        auth = UserAuthenticator("secret_key")
        return auth.validate_token(token)
    except (IndexError, AttributeError):
        return None
