
"""
Input validation utilities.
"""

import re
from typing import Any, List, Optional

class InputValidator:
    """Validates various input types."""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> tuple[bool, List[str]]:
        """Validate password strength."""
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
        """Sanitize user input to prevent XSS."""
        # Remove potentially dangerous characters
        dangerous = ['<', '>', '&', '"', "'", 'javascript:', 'data:']
        sanitized = user_input
        
        for char in dangerous:
            sanitized = sanitized.replace(char, '')
        
        return sanitized.strip()

def validate_api_request(data: Dict[str, Any]) -> tuple[bool, List[str]]:
    """Validate API request data."""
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
