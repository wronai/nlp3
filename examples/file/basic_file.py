#!/usr/bin/env python3
"""
File-Based Data Testing Examples

Demonstrates testing file-based data sources:
- JSON files
- YAML files
- XML files
- CSV files (via custom adapter)
- Configuration validation
"""

import asyncio
import json
import tempfile
from pathlib import Path
from src.api_tester import (
    APIEndpoint,
    ValidationRule,
    FileAdapter,
)


# =============================================================================
# Setup - Create sample files
# =============================================================================

def create_sample_files(temp_dir: Path):
    """Create sample data files for testing"""
    
    # JSON file
    json_data = {
        "users": [
            {"id": 1, "name": "Jan Kowalski", "email": "jan@example.com", "active": True},
            {"id": 2, "name": "Anna Nowak", "email": "anna@example.com", "active": True},
            {"id": 3, "name": "Piotr Wiśniewski", "email": "piotr@example.com", "active": False},
        ],
        "meta": {
            "version": "1.0",
            "generated": "2026-01-25"
        }
    }
    (temp_dir / "users.json").write_text(json.dumps(json_data, indent=2))
    
    # YAML file
    yaml_content = """
config:
  app_name: DataAPITester
  version: 1.0.0
  debug: false
  
database:
  host: localhost
  port: 5432
  name: testdb
  
features:
  - name: rest_testing
    enabled: true
  - name: graphql_testing
    enabled: true
  - name: websocket_testing
    enabled: false
"""
    (temp_dir / "config.yaml").write_text(yaml_content)
    
    # XML file
    xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<catalog>
    <book id="1">
        <title>Python Testing</title>
        <author>John Smith</author>
        <price>29.99</price>
        <category>Programming</category>
    </book>
    <book id="2">
        <title>API Design</title>
        <author>Jane Doe</author>
        <price>39.99</price>
        <category>Software</category>
    </book>
</catalog>
"""
    (temp_dir / "catalog.xml").write_text(xml_content)
    
    # Nested JSON
    nested_json = {
        "company": {
            "name": "TechCorp",
            "departments": [
                {
                    "name": "Engineering",
                    "manager": "Alice",
                    "employees": [
                        {"name": "Bob", "role": "Senior Dev"},
                        {"name": "Carol", "role": "Junior Dev"}
                    ]
                },
                {
                    "name": "Marketing",
                    "manager": "Dave",
                    "employees": [
                        {"name": "Eve", "role": "Marketing Manager"}
                    ]
                }
            ]
        }
    }
    (temp_dir / "company.json").write_text(json.dumps(nested_json, indent=2))
    
    # API Response simulation
    api_response = {
        "data": {
            "products": [
                {"id": 1, "name": "Laptop", "price": 999.99, "stock": 15},
                {"id": 2, "name": "Phone", "price": 599.99, "stock": 42},
            ]
        },
        "meta": {
            "total": 2,
            "page": 1
        },
        "status": "success"
    }
    (temp_dir / "api_response.json").write_text(json.dumps(api_response, indent=2))
    
    return temp_dir


# =============================================================================
# Example 1: Basic JSON File
# =============================================================================

async def example_json_basic(temp_dir: Path):
    """Basic JSON file validation"""
    print("\n" + "="*60)
    print("Example 1: Basic JSON File")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    endpoint = APIEndpoint(
        name="Users JSON",
        url="users.json",
        validations=[
            ValidationRule(name="has_users", path="$.users", type_check="array"),
            ValidationRule(name="users_count", path="$.users", min_length=1),
            ValidationRule(name="has_meta", path="$.meta.version", expected="1.0"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Users found: {len(result.response_body.get('users', []))}")
    
    for user in result.response_body.get('users', []):
        status = "✓" if user.get('active') else "✗"
        print(f"  {status} {user.get('name')} ({user.get('email')})")
    
    return result


# =============================================================================
# Example 2: YAML Configuration
# =============================================================================

async def example_yaml_config(temp_dir: Path):
    """YAML configuration validation"""
    print("\n" + "="*60)
    print("Example 2: YAML Configuration")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    endpoint = APIEndpoint(
        name="Config YAML",
        url="config.yaml",
        validations=[
            ValidationRule(name="has_config", path="$.config", type_check="object"),
            ValidationRule(name="app_name", path="$.config.app_name", expected="DataAPITester"),
            ValidationRule(name="debug_off", path="$.config.debug", expected=False),
            ValidationRule(name="has_database", path="$.database.host", type_check="string"),
            ValidationRule(name="has_features", path="$.features", type_check="array"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    config = result.response_body.get('config', {})
    print(f"App: {config.get('app_name')} v{config.get('version')}")
    print(f"Debug: {config.get('debug')}")
    
    db = result.response_body.get('database', {})
    print(f"Database: {db.get('host')}:{db.get('port')}/{db.get('name')}")
    
    return result


# =============================================================================
# Example 3: XML File
# =============================================================================

async def example_xml_file(temp_dir: Path):
    """XML file validation"""
    print("\n" + "="*60)
    print("Example 3: XML File")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    endpoint = APIEndpoint(
        name="Catalog XML",
        url="catalog.xml",
        validations=[
            ValidationRule(name="has_catalog", path="$.catalog", type_check="object"),
            ValidationRule(name="has_books", path="$.catalog.book", type_check="array"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    books = result.response_body.get('catalog', {}).get('book', [])
    print(f"Books found: {len(books)}")
    
    for book in books:
        print(f"  📚 {book.get('title')} by {book.get('author')} - ${book.get('price')}")
    
    return result


# =============================================================================
# Example 4: Nested JSON Structure
# =============================================================================

async def example_nested_json(temp_dir: Path):
    """Nested JSON structure validation"""
    print("\n" + "="*60)
    print("Example 4: Nested JSON Structure")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    endpoint = APIEndpoint(
        name="Company Structure",
        url="company.json",
        validations=[
            ValidationRule(name="has_company", path="$.company", type_check="object"),
            ValidationRule(name="company_name", path="$.company.name", expected="TechCorp"),
            ValidationRule(name="has_departments", path="$.company.departments", type_check="array"),
            ValidationRule(
                name="first_dept_name",
                path="$.company.departments[0].name",
                expected="Engineering"
            ),
            ValidationRule(
                name="has_employees",
                path="$.company.departments[0].employees",
                type_check="array",
                min_length=1
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    company = result.response_body.get('company', {})
    print(f"\n🏢 {company.get('name')}")
    
    for dept in company.get('departments', []):
        print(f"\n  📁 {dept.get('name')} (Manager: {dept.get('manager')})")
        for emp in dept.get('employees', []):
            print(f"     👤 {emp.get('name')} - {emp.get('role')}")
    
    return result


# =============================================================================
# Example 5: API Response Simulation
# =============================================================================

async def example_api_response(temp_dir: Path):
    """Validate API response from file"""
    print("\n" + "="*60)
    print("Example 5: API Response Simulation")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    endpoint = APIEndpoint(
        name="API Response",
        url="api_response.json",
        validations=[
            ValidationRule(name="status_success", path="$.status", expected="success"),
            ValidationRule(name="has_data", path="$.data", type_check="object"),
            ValidationRule(name="has_products", path="$.data.products", type_check="array"),
            ValidationRule(name="has_meta", path="$.meta.total", type_check="integer"),
            ValidationRule(
                name="first_product_price",
                path="$.data.products[0].price",
                type_check="number"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"API Status: {result.response_body.get('status')}")
    
    products = result.response_body.get('data', {}).get('products', [])
    print(f"\nProducts ({len(products)}):")
    for prod in products:
        print(f"  - {prod.get('name')}: ${prod.get('price')} (stock: {prod.get('stock')})")
    
    return result


# =============================================================================
# Example 6: File Not Found Handling
# =============================================================================

async def example_file_not_found(temp_dir: Path):
    """Handle missing files"""
    print("\n" + "="*60)
    print("Example 6: File Not Found Handling")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    endpoint = APIEndpoint(
        name="Missing File",
        url="nonexistent.json",
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Error: {result.error_message}")
    
    return result


# =============================================================================
# Example 7: Custom Validation Rules
# =============================================================================

async def example_custom_validation(temp_dir: Path):
    """Complex validation rules"""
    print("\n" + "="*60)
    print("Example 7: Custom Validation Rules")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    # Add custom validator to check email format
    adapter.validator.register_validator(
        "valid_email",
        lambda v: (
            "@" in str(v) and "." in str(v),
            "Valid email" if "@" in str(v) else "Invalid email format"
        )
    )
    
    endpoint = APIEndpoint(
        name="Users with Custom Validation",
        url="users.json",
        validations=[
            ValidationRule(
                name="first_user_email",
                path="$.users[0].email",
                custom_validator="valid_email"
            ),
            ValidationRule(
                name="user_id_positive",
                path="$.users[0].id",
                type_check="integer"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    for validation in result.validations:
        status = "✓" if validation['status'] == 'passed' else "✗"
        print(f"  {status} {validation['rule']}: {validation['message']}")
    
    return result


# =============================================================================
# Example 8: Schema Comparison
# =============================================================================

async def example_schema_comparison(temp_dir: Path):
    """Compare data against expected schema"""
    print("\n" + "="*60)
    print("Example 8: Schema Comparison")
    print("="*60)
    
    from src.validators import SchemaValidator
    
    # Define expected schema
    user_schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "type": "object",
        "required": ["users", "meta"],
        "properties": {
            "users": {
                "type": "array",
                "items": {
                    "type": "object",
                    "required": ["id", "name", "email"],
                    "properties": {
                        "id": {"type": "integer"},
                        "name": {"type": "string"},
                        "email": {"type": "string", "format": "email"},
                        "active": {"type": "boolean"}
                    }
                }
            },
            "meta": {
                "type": "object",
                "properties": {
                    "version": {"type": "string"},
                    "generated": {"type": "string"}
                }
            }
        }
    }
    
    # Load and validate
    data = json.loads((temp_dir / "users.json").read_text())
    
    try:
        validator = SchemaValidator(user_schema)
        is_valid, errors = validator.validate(data)
        
        print(f"Schema valid: {is_valid}")
        if errors:
            for error in errors:
                print(f"  ✗ {error}")
        else:
            print("  ✓ All schema validations passed")
            
    except ImportError:
        print("jsonschema not installed, skipping schema validation")
    
    return is_valid


# =============================================================================
# Example 9: Batch File Processing
# =============================================================================

async def example_batch_processing(temp_dir: Path):
    """Process multiple files"""
    print("\n" + "="*60)
    print("Example 9: Batch File Processing")
    print("="*60)
    
    adapter = FileAdapter(str(temp_dir))
    
    files_to_test = [
        ("users.json", "$.users", "array"),
        ("config.yaml", "$.config", "object"),
        ("api_response.json", "$.data", "object"),
    ]
    
    results = []
    for filename, path, expected_type in files_to_test:
        endpoint = APIEndpoint(
            name=f"Test {filename}",
            url=filename,
            validations=[
                ValidationRule(name="type_check", path=path, type_check=expected_type),
            ]
        )
        result = await adapter.execute(endpoint)
        results.append((filename, result))
        
        status = "✓" if result.status.value == "passed" else "✗"
        print(f"  {status} {filename}: {result.status.value}")
    
    passed = sum(1 for _, r in results if r.status.value == "passed")
    print(f"\nTotal: {passed}/{len(results)} passed")
    
    return results


# =============================================================================
# Example 10: Data Transformation Pipeline
# =============================================================================

async def example_data_pipeline(temp_dir: Path):
    """Process and transform data from files"""
    print("\n" + "="*60)
    print("Example 10: Data Transformation Pipeline")
    print("="*60)
    
    # Load users
    users_data = json.loads((temp_dir / "users.json").read_text())
    
    # Transform: Filter active users and extract emails
    active_users = [u for u in users_data['users'] if u.get('active')]
    emails = [u['email'] for u in active_users]
    
    print(f"Total users: {len(users_data['users'])}")
    print(f"Active users: {len(active_users)}")
    print(f"Active emails: {emails}")
    
    # Load config and check features
    import yaml
    config_data = yaml.safe_load((temp_dir / "config.yaml").read_text())
    
    enabled_features = [
        f['name'] for f in config_data.get('features', [])
        if f.get('enabled')
    ]
    
    print(f"\nEnabled features: {enabled_features}")
    
    return {
        "active_users": active_users,
        "emails": emails,
        "enabled_features": enabled_features
    }


# =============================================================================
# Main Runner
# =============================================================================

async def run_all_examples():
    """Run all file-based examples"""
    print("\n" + "="*60)
    print("🚀 FILE-BASED DATA EXAMPLES")
    print("="*60)
    
    # Create temporary directory with sample files
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        create_sample_files(temp_path)
        
        print(f"\n📁 Sample files created in: {temp_path}")
        
        await example_json_basic(temp_path)
        await example_yaml_config(temp_path)
        await example_xml_file(temp_path)
        await example_nested_json(temp_path)
        await example_api_response(temp_path)
        await example_file_not_found(temp_path)
        await example_custom_validation(temp_path)
        await example_schema_comparison(temp_path)
        await example_batch_processing(temp_path)
        await example_data_pipeline(temp_path)
        
        print("\n" + "="*60)
        print("✅ All file-based examples completed!")
        print("="*60)


if __name__ == "__main__":
    asyncio.run(run_all_examples())
