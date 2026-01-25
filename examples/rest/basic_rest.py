#!/usr/bin/env python3
"""
REST API Testing Examples

Demonstrates various REST API testing scenarios:
- Basic GET/POST/PUT/DELETE operations
- Query parameters and filtering
- Authentication headers
- Error handling
- Pagination
"""

import asyncio
import os
from src.api_tester import (
    APITester,
    APIType,
    APIEndpoint,
    ValidationRule,
    RESTAdapter,
    HTTPMethod,
)


# =============================================================================
# Example 1: Basic GET Request
# =============================================================================

async def example_basic_get():
    """Simple GET request with validation"""
    print("\n" + "="*60)
    print("Example 1: Basic GET Request")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    endpoint = APIEndpoint(
        name="Get All Users",
        url="/api/users",
        method=HTTPMethod.GET,
        expected_status=200,
        validations=[
            ValidationRule(
                name="response_has_data",
                path="$.data",
                type_check="array"
            ),
            ValidationRule(
                name="has_pagination",
                path="$.meta.total",
                type_check="integer"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"HTTP Status: {result.http_status}")
    print(f"Response Time: {result.response_time_ms:.2f}ms")
    print(f"Users found: {len(result.response_body.get('data', []))}")
    
    return result


# =============================================================================
# Example 2: GET with Query Parameters
# =============================================================================

async def example_query_params():
    """GET request with filtering"""
    print("\n" + "="*60)
    print("Example 2: GET with Query Parameters")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    # Filter users by city
    endpoint = APIEndpoint(
        name="Filter Users by City",
        url="/api/users",
        method=HTTPMethod.GET,
        params={
            "city": "Warszawa",
            "active": "true"
        },
        expected_status=200,
        validations=[
            ValidationRule(
                name="filtered_results",
                path="$.data",
                type_check="array"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Filtered users: {len(result.response_body.get('data', []))}")
    
    for user in result.response_body.get('data', []):
        print(f"  - {user.get('name')} ({user.get('city')})")
    
    return result


# =============================================================================
# Example 3: GET Single Resource
# =============================================================================

async def example_get_single():
    """GET single resource by ID"""
    print("\n" + "="*60)
    print("Example 3: GET Single Resource")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    endpoint = APIEndpoint(
        name="Get User by ID",
        url="/api/users/1",
        method=HTTPMethod.GET,
        expected_status=200,
        validations=[
            ValidationRule(name="has_id", path="$.id", expected=1),
            ValidationRule(name="has_name", path="$.name", type_check="string"),
            ValidationRule(
                name="valid_email",
                path="$.email",
                type_check="string",
                pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"User: {result.response_body}")
    
    return result


# =============================================================================
# Example 4: POST Request (Create)
# =============================================================================

async def example_post_create():
    """POST request to create new resource"""
    print("\n" + "="*60)
    print("Example 4: POST Request (Create)")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    endpoint = APIEndpoint(
        name="Create New User",
        url="/api/users",
        method=HTTPMethod.POST,
        headers={"Content-Type": "application/json"},
        body={
            "name": "Test User",
            "email": "test@example.com",
            "city": "Poznań"
        },
        expected_status=201,
        validations=[
            ValidationRule(name="has_id", path="$.id", type_check="integer"),
            ValidationRule(name="name_matches", path="$.name", expected="Test User"),
            ValidationRule(name="is_active", path="$.active", expected=True),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Created user: {result.response_body}")
    
    return result


# =============================================================================
# Example 5: PUT Request (Update)
# =============================================================================

async def example_put_update():
    """PUT request to update resource"""
    print("\n" + "="*60)
    print("Example 5: PUT Request (Update)")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    endpoint = APIEndpoint(
        name="Update User",
        url="/api/users/1",
        method=HTTPMethod.PUT,
        headers={"Content-Type": "application/json"},
        body={
            "name": "Jan Kowalski Updated",
            "city": "Łódź"
        },
        expected_status=200,
        validations=[
            ValidationRule(name="name_updated", path="$.name", expected="Jan Kowalski Updated"),
            ValidationRule(name="city_updated", path="$.city", expected="Łódź"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Updated user: {result.response_body}")
    
    return result


# =============================================================================
# Example 6: DELETE Request
# =============================================================================

async def example_delete():
    """DELETE request to remove resource"""
    print("\n" + "="*60)
    print("Example 6: DELETE Request")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    # First create a user to delete
    create_endpoint = APIEndpoint(
        name="Create User to Delete",
        url="/api/users",
        method=HTTPMethod.POST,
        body={"name": "To Delete", "email": "delete@example.com"},
        expected_status=201,
    )
    
    create_result = await adapter.execute(create_endpoint)
    user_id = create_result.response_body.get('id')
    print(f"Created user with ID: {user_id}")
    
    # Now delete
    delete_endpoint = APIEndpoint(
        name="Delete User",
        url=f"/api/users/{user_id}",
        method=HTTPMethod.DELETE,
        expected_status=204,
    )
    
    result = await adapter.execute(delete_endpoint)
    print(f"Delete status: {result.status.value}")
    print(f"HTTP Status: {result.http_status}")
    
    return result


# =============================================================================
# Example 7: Error Handling
# =============================================================================

async def example_error_handling():
    """Testing error responses"""
    print("\n" + "="*60)
    print("Example 7: Error Handling")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    # Test 404 Not Found
    endpoint_404 = APIEndpoint(
        name="User Not Found",
        url="/api/users/99999",
        method=HTTPMethod.GET,
        expected_status=404,
        validations=[
            ValidationRule(name="error_code", path="$.code", expected="USER_NOT_FOUND"),
            ValidationRule(name="has_error_message", path="$.error", type_check="string"),
        ]
    )
    
    result_404 = await adapter.execute(endpoint_404)
    print(f"404 Test - Status: {result_404.status.value}")
    print(f"Error response: {result_404.response_body}")
    
    # Test 400 Validation Error
    endpoint_400 = APIEndpoint(
        name="Validation Error",
        url="/api/users",
        method=HTTPMethod.POST,
        body={"name": ""},  # Invalid - empty name
        expected_status=400,
        validations=[
            ValidationRule(name="error_code", path="$.code", expected="VALIDATION_ERROR"),
        ]
    )
    
    result_400 = await adapter.execute(endpoint_400)
    print(f"\n400 Test - Status: {result_400.status.value}")
    print(f"Validation error: {result_400.response_body}")
    
    return result_404, result_400


# =============================================================================
# Example 8: Authentication Headers
# =============================================================================

async def example_auth_headers():
    """Using authentication headers"""
    print("\n" + "="*60)
    print("Example 8: Authentication Headers")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    endpoint = APIEndpoint(
        name="Authenticated Request",
        url="/api/users",
        method=HTTPMethod.GET,
        headers={
            "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
            "X-API-Key": "my-api-key-123",
            "X-Request-ID": "req-456",
        },
        expected_status=200,
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Headers sent successfully")
    
    return result


# =============================================================================
# Example 9: Pagination Testing
# =============================================================================

async def example_pagination():
    """Testing paginated responses"""
    print("\n" + "="*60)
    print("Example 9: Pagination Testing")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    # Page 1
    endpoint_page1 = APIEndpoint(
        name="Users Page 1",
        url="/api/users",
        method=HTTPMethod.GET,
        params={"page": "1", "limit": "2"},
        expected_status=200,
        validations=[
            ValidationRule(name="page_number", path="$.meta.page", expected=1),
            ValidationRule(name="limit", path="$.meta.limit", expected=2),
            ValidationRule(name="has_total", path="$.meta.total", type_check="integer"),
        ]
    )
    
    result1 = await adapter.execute(endpoint_page1)
    print(f"Page 1 - Users: {len(result1.response_body.get('data', []))}")
    print(f"Total: {result1.response_body.get('meta', {}).get('total')}")
    
    # Page 2
    endpoint_page2 = APIEndpoint(
        name="Users Page 2",
        url="/api/users",
        method=HTTPMethod.GET,
        params={"page": "2", "limit": "2"},
        expected_status=200,
    )
    
    result2 = await adapter.execute(endpoint_page2)
    print(f"Page 2 - Users: {len(result2.response_body.get('data', []))}")
    
    return result1, result2


# =============================================================================
# Example 10: Products API
# =============================================================================

async def example_products_api():
    """Testing products endpoints with various filters"""
    print("\n" + "="*60)
    print("Example 10: Products API")
    print("="*60)
    
    adapter = RESTAdapter(os.getenv("REST_API_URL", "http://localhost:3000"))
    
    # Get all products
    all_products = APIEndpoint(
        name="All Products",
        url="/api/products",
        method=HTTPMethod.GET,
        expected_status=200,
        validations=[
            ValidationRule(name="has_products", path="$.data", type_check="array"),
        ]
    )
    
    result = await adapter.execute(all_products)
    print(f"All products: {len(result.response_body.get('data', []))}")
    
    # Filter by category
    electronics = APIEndpoint(
        name="Electronics Only",
        url="/api/products",
        method=HTTPMethod.GET,
        params={"category": "electronics"},
        expected_status=200,
    )
    
    result_electronics = await adapter.execute(electronics)
    print(f"Electronics: {len(result_electronics.response_body.get('data', []))}")
    
    # Filter in stock
    in_stock = APIEndpoint(
        name="In Stock Products",
        url="/api/products",
        method=HTTPMethod.GET,
        params={"inStock": "true"},
        expected_status=200,
    )
    
    result_stock = await adapter.execute(in_stock)
    print(f"In stock: {len(result_stock.response_body.get('data', []))}")
    
    # Price range
    price_range = APIEndpoint(
        name="Price Range",
        url="/api/products",
        method=HTTPMethod.GET,
        params={"minPrice": "100", "maxPrice": "500"},
        expected_status=200,
    )
    
    result_price = await adapter.execute(price_range)
    print(f"Price 100-500: {len(result_price.response_body.get('data', []))}")
    
    return result


# =============================================================================
# Main Runner
# =============================================================================

async def run_all_examples():
    """Run all REST examples"""
    print("\n" + "="*60)
    print("🚀 REST API EXAMPLES")
    print("="*60)
    
    try:
        await example_basic_get()
        await example_query_params()
        await example_get_single()
        await example_post_create()
        await example_put_update()
        await example_delete()
        await example_error_handling()
        await example_auth_headers()
        await example_pagination()
        await example_products_api()
        
        print("\n" + "="*60)
        print("✅ All REST examples completed!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure the REST mock server is running on port 3000")
        print("Run: docker-compose up rest-mock")


if __name__ == "__main__":
    asyncio.run(run_all_examples())
