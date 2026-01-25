"""
Validators Module - Schema and custom validators for API responses
"""

from __future__ import annotations

import re
from typing import Any, Callable, Dict, List, Optional, Tuple, Union
from datetime import datetime
import json

try:
    import jsonschema
    HAS_JSONSCHEMA = True
except ImportError:
    HAS_JSONSCHEMA = False


class SchemaValidator:
    """JSON Schema validator wrapper"""

    def __init__(self, schema: Dict[str, Any]):
        if not HAS_JSONSCHEMA:
            raise ImportError("jsonschema package required: pip install jsonschema")
        self.schema = schema
        self.validator = jsonschema.Draft7Validator(schema)

    def validate(self, data: Any) -> Tuple[bool, List[str]]:
        """Validate data against schema, returns (is_valid, errors)"""
        errors = list(self.validator.iter_errors(data))
        if errors:
            error_messages = [
                f"{'.'.join(str(p) for p in e.path)}: {e.message}"
                for e in errors
            ]
            return False, error_messages
        return True, []

    def is_valid(self, data: Any) -> bool:
        """Quick check if data is valid"""
        return self.validator.is_valid(data)


class CustomValidators:
    """Collection of custom validators"""

    @staticmethod
    def is_email(value: Any) -> Tuple[bool, str]:
        """Validate email format"""
        if not isinstance(value, str):
            return False, "Value must be a string"
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if re.match(pattern, value):
            return True, "Valid email"
        return False, "Invalid email format"

    @staticmethod
    def is_url(value: Any) -> Tuple[bool, str]:
        """Validate URL format"""
        if not isinstance(value, str):
            return False, "Value must be a string"
        pattern = r'^https?://[\w\.-]+(?:/[\w\.-]*)*/?$'
        if re.match(pattern, value):
            return True, "Valid URL"
        return False, "Invalid URL format"

    @staticmethod
    def is_uuid(value: Any) -> Tuple[bool, str]:
        """Validate UUID format"""
        if not isinstance(value, str):
            return False, "Value must be a string"
        pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
        if re.match(pattern, value.lower()):
            return True, "Valid UUID"
        return False, "Invalid UUID format"

    @staticmethod
    def is_iso_datetime(value: Any) -> Tuple[bool, str]:
        """Validate ISO 8601 datetime format"""
        if not isinstance(value, str):
            return False, "Value must be a string"
        try:
            datetime.fromisoformat(value.replace('Z', '+00:00'))
            return True, "Valid ISO datetime"
        except ValueError:
            return False, "Invalid ISO datetime format"

    @staticmethod
    def is_phone(value: Any) -> Tuple[bool, str]:
        """Validate phone number format (basic)"""
        if not isinstance(value, str):
            return False, "Value must be a string"
        # Remove common separators
        clean = re.sub(r'[\s\-\.\(\)]', '', value)
        if re.match(r'^\+?[0-9]{9,15}$', clean):
            return True, "Valid phone number"
        return False, "Invalid phone number format"

    @staticmethod
    def is_positive(value: Any) -> Tuple[bool, str]:
        """Validate positive number"""
        if not isinstance(value, (int, float)):
            return False, "Value must be a number"
        if value > 0:
            return True, "Value is positive"
        return False, "Value must be positive"

    @staticmethod
    def is_non_negative(value: Any) -> Tuple[bool, str]:
        """Validate non-negative number"""
        if not isinstance(value, (int, float)):
            return False, "Value must be a number"
        if value >= 0:
            return True, "Value is non-negative"
        return False, "Value must be non-negative"

    @staticmethod
    def is_in_range(min_val: float, max_val: float) -> Callable[[Any], Tuple[bool, str]]:
        """Create range validator"""
        def validator(value: Any) -> Tuple[bool, str]:
            if not isinstance(value, (int, float)):
                return False, "Value must be a number"
            if min_val <= value <= max_val:
                return True, f"Value in range [{min_val}, {max_val}]"
            return False, f"Value must be between {min_val} and {max_val}"
        return validator

    @staticmethod
    def is_one_of(allowed: List[Any]) -> Callable[[Any], Tuple[bool, str]]:
        """Create enum validator"""
        def validator(value: Any) -> Tuple[bool, str]:
            if value in allowed:
                return True, "Value is allowed"
            return False, f"Value must be one of: {allowed}"
        return validator

    @staticmethod
    def matches_pattern(pattern: str) -> Callable[[Any], Tuple[bool, str]]:
        """Create regex pattern validator"""
        compiled = re.compile(pattern)
        def validator(value: Any) -> Tuple[bool, str]:
            if not isinstance(value, str):
                return False, "Value must be a string"
            if compiled.match(value):
                return True, "Value matches pattern"
            return False, f"Value does not match pattern: {pattern}"
        return validator

    @staticmethod
    def has_length(min_len: int = 0, max_len: Optional[int] = None) -> Callable[[Any], Tuple[bool, str]]:
        """Create length validator"""
        def validator(value: Any) -> Tuple[bool, str]:
            if not hasattr(value, '__len__'):
                return False, "Value must have length"
            length = len(value)
            if length < min_len:
                return False, f"Length {length} below minimum {min_len}"
            if max_len is not None and length > max_len:
                return False, f"Length {length} exceeds maximum {max_len}"
            return True, f"Length {length} is valid"
        return validator


class CompositeValidator:
    """Combines multiple validators"""

    def __init__(self):
        self.validators: Dict[str, Callable[[Any], Tuple[bool, str]]] = {}
        self._register_defaults()

    def _register_defaults(self):
        """Register default validators"""
        self.validators["email"] = CustomValidators.is_email
        self.validators["url"] = CustomValidators.is_url
        self.validators["uuid"] = CustomValidators.is_uuid
        self.validators["iso_datetime"] = CustomValidators.is_iso_datetime
        self.validators["phone"] = CustomValidators.is_phone
        self.validators["positive"] = CustomValidators.is_positive
        self.validators["non_negative"] = CustomValidators.is_non_negative

    def register(self, name: str, validator: Callable[[Any], Tuple[bool, str]]) -> None:
        """Register custom validator"""
        self.validators[name] = validator

    def validate(self, value: Any, validator_name: str) -> Tuple[bool, str]:
        """Run named validator"""
        if validator_name not in self.validators:
            return False, f"Unknown validator: {validator_name}"
        return self.validators[validator_name](value)

    def validate_all(
        self,
        value: Any,
        validator_names: List[str]
    ) -> Tuple[bool, List[str]]:
        """Run multiple validators, return all errors"""
        errors = []
        for name in validator_names:
            is_valid, message = self.validate(value, name)
            if not is_valid:
                errors.append(f"{name}: {message}")
        return len(errors) == 0, errors


# =============================================================================
# Predefined Schemas
# =============================================================================

USER_SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "required": ["id", "name", "email"],
    "properties": {
        "id": {"type": "integer", "minimum": 1},
        "name": {"type": "string", "minLength": 1},
        "email": {"type": "string", "format": "email"},
        "active": {"type": "boolean"},
        "createdAt": {"type": "string", "format": "date-time"}
    }
}

API_RESPONSE_SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "required": ["data"],
    "properties": {
        "data": {},
        "meta": {
            "type": "object",
            "properties": {
                "total": {"type": "integer", "minimum": 0},
                "page": {"type": "integer", "minimum": 1},
                "limit": {"type": "integer", "minimum": 1, "maximum": 100}
            }
        },
        "error": {
            "type": "object",
            "required": ["code", "message"],
            "properties": {
                "code": {"type": "string"},
                "message": {"type": "string"}
            }
        }
    }
}

ERROR_RESPONSE_SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "required": ["error", "code"],
    "properties": {
        "error": {"type": "string"},
        "code": {"type": "string"},
        "details": {"type": "object"}
    }
}


# =============================================================================
# Factory Functions
# =============================================================================

def create_schema_validator(schema: Dict[str, Any]) -> SchemaValidator:
    """Create schema validator from dict"""
    return SchemaValidator(schema)


def create_composite_validator() -> CompositeValidator:
    """Create composite validator with defaults"""
    return CompositeValidator()


def load_schema_from_file(path: str) -> Dict[str, Any]:
    """Load JSON schema from file"""
    with open(path, 'r') as f:
        return json.load(f)
