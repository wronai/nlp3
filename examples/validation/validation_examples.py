#!/usr/bin/env python3
"""
Validation Examples

Demonstrates various validation scenarios:
- JSON Schema validation
- Custom validators
- Composite validation
- Data type validation
- Pattern matching
"""

import json
from src.validators import (
    CustomValidators,
    CompositeValidator,
    SchemaValidator,
    create_composite_validator,
    USER_SCHEMA,
    API_RESPONSE_SCHEMA,
)


# =============================================================================
# Example 1: Basic Type Validators
# =============================================================================

def example_basic_validators():
    """Basic type validation"""
    print("\n" + "="*60)
    print("Example 1: Basic Type Validators")
    print("="*60)
    
    # Email validation
    print("\n📧 Email validation:")
    emails = ["test@example.com", "invalid-email", "user@domain.org", "@bad.com"]
    for email in emails:
        is_valid, msg = CustomValidators.is_email(email)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {email}: {msg}")
    
    # URL validation
    print("\n🔗 URL validation:")
    urls = ["https://example.com", "http://api.test.org/path", "not-a-url", "ftp://files.com"]
    for url in urls:
        is_valid, msg = CustomValidators.is_url(url)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {url}: {msg}")
    
    # UUID validation
    print("\n🔑 UUID validation:")
    uuids = [
        "550e8400-e29b-41d4-a716-446655440000",
        "not-a-uuid",
        "550E8400-E29B-41D4-A716-446655440000"  # Uppercase
    ]
    for uuid in uuids:
        is_valid, msg = CustomValidators.is_uuid(uuid)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {uuid[:30]}...: {msg}")


# =============================================================================
# Example 2: DateTime Validation
# =============================================================================

def example_datetime_validation():
    """DateTime format validation"""
    print("\n" + "="*60)
    print("Example 2: DateTime Validation")
    print("="*60)
    
    datetimes = [
        "2026-01-25T10:30:00Z",
        "2026-01-25T10:30:00+02:00",
        "2026-01-25",
        "25-01-2026",
        "2026/01/25",
        "invalid-date"
    ]
    
    for dt in datetimes:
        is_valid, msg = CustomValidators.is_iso_datetime(dt)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {dt}: {msg}")


# =============================================================================
# Example 3: Phone Number Validation
# =============================================================================

def example_phone_validation():
    """Phone number validation"""
    print("\n" + "="*60)
    print("Example 3: Phone Number Validation")
    print("="*60)
    
    phones = [
        "+48 123 456 789",
        "+1 (555) 123-4567",
        "123-456-789",
        "+48123456789",
        "12345",  # Too short
        "abcdefghij"  # Not a number
    ]
    
    for phone in phones:
        is_valid, msg = CustomValidators.is_phone(phone)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {phone}: {msg}")


# =============================================================================
# Example 4: Numeric Validators
# =============================================================================

def example_numeric_validators():
    """Numeric validation"""
    print("\n" + "="*60)
    print("Example 4: Numeric Validators")
    print("="*60)
    
    # Positive numbers
    print("\n➕ Positive validation:")
    numbers = [42, 0, -5, 0.001, -0.001]
    for num in numbers:
        is_valid, msg = CustomValidators.is_positive(num)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {num}: {msg}")
    
    # Non-negative numbers
    print("\n0️⃣ Non-negative validation:")
    for num in numbers:
        is_valid, msg = CustomValidators.is_non_negative(num)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {num}: {msg}")
    
    # Range validation
    print("\n📏 Range validation (1-100):")
    range_validator = CustomValidators.is_in_range(1, 100)
    test_values = [0, 1, 50, 100, 101, -5]
    for val in test_values:
        is_valid, msg = range_validator(val)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {val}: {msg}")


# =============================================================================
# Example 5: Enum Validators
# =============================================================================

def example_enum_validators():
    """Enum/allowed values validation"""
    print("\n" + "="*60)
    print("Example 5: Enum Validators")
    print("="*60)
    
    # Status enum
    status_validator = CustomValidators.is_one_of(["pending", "active", "completed", "cancelled"])
    
    print("\n📋 Status validation:")
    statuses = ["pending", "active", "invalid", "ACTIVE", "completed"]
    for status in statuses:
        is_valid, msg = status_validator(status)
        icon = "✓" if is_valid else "✗"
        print(f"  {icon} {status}: {msg}")
    
    # Role enum
    role_validator = CustomValidators.is_one_of(["admin", "user", "guest"])
    
    print("\n👤 Role validation:")
    roles = ["admin", "user", "superuser", "guest"]
    for role in roles:
        is_valid, msg = role_validator(role)
        icon = "✓" if is_valid else "✗"
        print(f"  {icon} {role}: {msg}")


# =============================================================================
# Example 6: Pattern Matching
# =============================================================================

def example_pattern_validators():
    """Regex pattern validation"""
    print("\n" + "="*60)
    print("Example 6: Pattern Matching")
    print("="*60)
    
    # Product code: ABC-1234
    product_validator = CustomValidators.matches_pattern(r"^[A-Z]{3}-\d{4}$")
    
    print("\n📦 Product code validation (ABC-1234):")
    codes = ["ABC-1234", "XYZ-9999", "abc-1234", "AB-123", "ABCD-12345"]
    for code in codes:
        is_valid, msg = product_validator(code)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {code}: {msg}")
    
    # Polish postal code
    postal_validator = CustomValidators.matches_pattern(r"^\d{2}-\d{3}$")
    
    print("\n📮 Postal code validation (XX-XXX):")
    codes = ["00-001", "12-345", "123-45", "12345", "AB-CDE"]
    for code in codes:
        is_valid, msg = postal_validator(code)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {code}: {msg}")


# =============================================================================
# Example 7: Length Validators
# =============================================================================

def example_length_validators():
    """Length validation"""
    print("\n" + "="*60)
    print("Example 7: Length Validators")
    print("="*60)
    
    # String length (2-50 chars)
    name_validator = CustomValidators.has_length(min_len=2, max_len=50)
    
    print("\n📝 Name length validation (2-50 chars):")
    names = ["J", "Jan", "A very long name that exceeds the maximum allowed length limit", "OK"]
    for name in names:
        is_valid, msg = name_validator(name)
        status = "✓" if is_valid else "✗"
        print(f"  {status} '{name[:20]}{'...' if len(name) > 20 else ''}' (len={len(name)}): {msg}")
    
    # Array length
    array_validator = CustomValidators.has_length(min_len=1, max_len=5)
    
    print("\n📋 Array length validation (1-5 items):")
    arrays = [[], [1], [1, 2, 3], [1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6]]
    for arr in arrays:
        is_valid, msg = array_validator(arr)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {arr}: {msg}")


# =============================================================================
# Example 8: Composite Validator
# =============================================================================

def example_composite_validator():
    """Composite validator with multiple rules"""
    print("\n" + "="*60)
    print("Example 8: Composite Validator")
    print("="*60)
    
    validator = create_composite_validator()
    
    # Add custom validators
    validator.register("positive", CustomValidators.is_positive)
    validator.register("percentage", CustomValidators.is_in_range(0, 100))
    validator.register("short_string", CustomValidators.has_length(1, 10))
    
    # Test single validation
    print("\n🔍 Single validations:")
    test_cases = [
        ("test@example.com", "email"),
        ("https://api.com", "url"),
        (42, "positive"),
        (50, "percentage"),
        ("hello", "short_string"),
    ]
    
    for value, validator_name in test_cases:
        is_valid, msg = validator.validate(value, validator_name)
        status = "✓" if is_valid else "✗"
        print(f"  {status} {validator_name}({value}): {msg}")
    
    # Test multiple validations
    print("\n🔍 Multiple validations:")
    is_valid, errors = validator.validate_all(75, ["positive", "percentage"])
    print(f"  Value 75 with ['positive', 'percentage']: {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    is_valid, errors = validator.validate_all(150, ["positive", "percentage"])
    print(f"  Value 150 with ['positive', 'percentage']: {'✓ Valid' if is_valid else '✗ Invalid'}")
    if errors:
        for error in errors:
            print(f"    - {error}")


# =============================================================================
# Example 9: JSON Schema Validation
# =============================================================================

def example_schema_validation():
    """JSON Schema validation"""
    print("\n" + "="*60)
    print("Example 9: JSON Schema Validation")
    print("="*60)
    
    try:
        # User schema validation
        user_validator = SchemaValidator(USER_SCHEMA)
        
        print("\n👤 User schema validation:")
        
        # Valid user
        valid_user = {
            "id": 1,
            "name": "Jan Kowalski",
            "email": "jan@example.com",
            "active": True
        }
        is_valid, errors = user_validator.validate(valid_user)
        print(f"  Valid user: {'✓ Passed' if is_valid else '✗ Failed'}")
        
        # Invalid user - missing required fields
        invalid_user = {
            "id": 1,
            "name": "Jan"
            # Missing email
        }
        is_valid, errors = user_validator.validate(invalid_user)
        print(f"  Missing email: {'✓ Passed' if is_valid else '✗ Failed'}")
        if errors:
            for error in errors[:2]:
                print(f"    - {error}")
        
        # Invalid user - wrong type
        wrong_type_user = {
            "id": "not-a-number",  # Should be integer
            "name": "Jan",
            "email": "jan@example.com"
        }
        is_valid, errors = user_validator.validate(wrong_type_user)
        print(f"  Wrong type: {'✓ Passed' if is_valid else '✗ Failed'}")
        if errors:
            for error in errors[:2]:
                print(f"    - {error}")
        
    except ImportError:
        print("  ⚠️ jsonschema not installed, skipping")


# =============================================================================
# Example 10: API Response Schema
# =============================================================================

def example_api_response_schema():
    """API response schema validation"""
    print("\n" + "="*60)
    print("Example 10: API Response Schema")
    print("="*60)
    
    try:
        response_validator = SchemaValidator(API_RESPONSE_SCHEMA)
        
        print("\n📡 API Response validation:")
        
        # Valid response
        valid_response = {
            "data": {"users": [{"id": 1, "name": "Jan"}]},
            "meta": {"total": 1, "page": 1}
        }
        is_valid, errors = response_validator.validate(valid_response)
        print(f"  Valid response: {'✓ Passed' if is_valid else '✗ Failed'}")
        
        # Response with error
        error_response = {
            "data": None,
            "error": {
                "code": "NOT_FOUND",
                "message": "User not found"
            }
        }
        is_valid, errors = response_validator.validate(error_response)
        print(f"  Error response: {'✓ Passed' if is_valid else '✗ Failed'}")
        
        # Invalid response - missing data
        invalid_response = {
            "meta": {"total": 0}
            # Missing required 'data' field
        }
        is_valid, errors = response_validator.validate(invalid_response)
        print(f"  Missing data: {'✓ Passed' if is_valid else '✗ Failed'}")
        if errors:
            for error in errors[:2]:
                print(f"    - {error}")
        
    except ImportError:
        print("  ⚠️ jsonschema not installed, skipping")


# =============================================================================
# Example 11: Custom Schema Definition
# =============================================================================

def example_custom_schema():
    """Custom schema definition and validation"""
    print("\n" + "="*60)
    print("Example 11: Custom Schema Definition")
    print("="*60)
    
    try:
        # Define custom product schema
        product_schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "type": "object",
            "required": ["sku", "name", "price"],
            "properties": {
                "sku": {
                    "type": "string",
                    "pattern": "^[A-Z]{2}\\d{4}$"  # AB1234 format
                },
                "name": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 100
                },
                "price": {
                    "type": "number",
                    "minimum": 0,
                    "exclusiveMinimum": True
                },
                "stock": {
                    "type": "integer",
                    "minimum": 0,
                    "default": 0
                },
                "categories": {
                    "type": "array",
                    "items": {"type": "string"},
                    "minItems": 1
                }
            },
            "additionalProperties": False
        }
        
        product_validator = SchemaValidator(product_schema)
        
        print("\n📦 Product schema validation:")
        
        products = [
            {"sku": "AB1234", "name": "Laptop", "price": 999.99, "stock": 10, "categories": ["electronics"]},
            {"sku": "CD5678", "name": "Phone", "price": 599.00},  # Missing categories
            {"sku": "invalid", "name": "Test", "price": 100},  # Invalid SKU
            {"sku": "EF9012", "name": "Free Item", "price": 0},  # Price must be > 0
        ]
        
        for product in products:
            is_valid, errors = product_validator.validate(product)
            status = "✓" if is_valid else "✗"
            print(f"  {status} {product.get('sku')}: {'Valid' if is_valid else errors[0] if errors else 'Invalid'}")
        
    except ImportError:
        print("  ⚠️ jsonschema not installed, skipping")


# =============================================================================
# Example 12: Real-world Validation Pipeline
# =============================================================================

def example_validation_pipeline():
    """Complete validation pipeline"""
    print("\n" + "="*60)
    print("Example 12: Validation Pipeline")
    print("="*60)
    
    # Simulate incoming data
    incoming_data = {
        "user": {
            "email": "user@example.com",
            "phone": "+48 123 456 789",
            "age": 25
        },
        "order": {
            "amount": 150.50,
            "currency": "PLN",
            "items": ["item1", "item2"]
        }
    }
    
    validator = create_composite_validator()
    validator.register("adult_age", CustomValidators.is_in_range(18, 120))
    validator.register("valid_amount", CustomValidators.is_in_range(0.01, 10000))
    validator.register("valid_currency", CustomValidators.is_one_of(["PLN", "EUR", "USD"]))
    
    print("\n🔄 Validation Pipeline:")
    
    # Validate user
    print("\n  👤 User validation:")
    email_valid, _ = validator.validate(incoming_data["user"]["email"], "email")
    phone_valid, _ = validator.validate(incoming_data["user"]["phone"], "phone")
    age_valid, _ = validator.validate(incoming_data["user"]["age"], "adult_age")
    
    print(f"    Email: {'✓' if email_valid else '✗'}")
    print(f"    Phone: {'✓' if phone_valid else '✗'}")
    print(f"    Age: {'✓' if age_valid else '✗'}")
    
    # Validate order
    print("\n  📦 Order validation:")
    amount_valid, _ = validator.validate(incoming_data["order"]["amount"], "valid_amount")
    currency_valid, _ = validator.validate(incoming_data["order"]["currency"], "valid_currency")
    
    print(f"    Amount: {'✓' if amount_valid else '✗'}")
    print(f"    Currency: {'✓' if currency_valid else '✗'}")
    
    # Overall result
    all_valid = all([email_valid, phone_valid, age_valid, amount_valid, currency_valid])
    print(f"\n  📋 Overall: {'✓ All validations passed' if all_valid else '✗ Some validations failed'}")
    
    return all_valid


# =============================================================================
# Main Runner
# =============================================================================

def run_all_examples():
    """Run all validation examples"""
    print("\n" + "="*60)
    print("🚀 VALIDATION EXAMPLES")
    print("="*60)
    
    example_basic_validators()
    example_datetime_validation()
    example_phone_validation()
    example_numeric_validators()
    example_enum_validators()
    example_pattern_validators()
    example_length_validators()
    example_composite_validator()
    example_schema_validation()
    example_api_response_schema()
    example_custom_schema()
    example_validation_pipeline()
    
    print("\n" + "="*60)
    print("✅ All validation examples completed!")
    print("="*60)


if __name__ == "__main__":
    run_all_examples()
