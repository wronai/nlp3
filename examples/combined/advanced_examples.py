#!/usr/bin/env python3
"""
Combined/Advanced Examples

Demonstrates advanced scenarios combining multiple data sources:
- Multi-source testing
- Data comparison across APIs
- Full test suite execution
- Performance testing
- CI/CD integration patterns
"""

import asyncio
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any

from src.api_tester import (
    APITester,
    APIType,
    APIEndpoint,
    ValidationRule,
    RESTAdapter,
    GraphQLAdapter,
    FileAdapter,
    TestSuiteResult,
)
from src.tree_adapter import TreeBuilder, TreeNavigator, APITreeAdapter
from src.validators import CompositeValidator, create_composite_validator


# =============================================================================
# Example 1: Multi-Source Data Comparison
# =============================================================================

async def example_multi_source_comparison():
    """Compare data from multiple sources"""
    print("\n" + "="*60)
    print("Example 1: Multi-Source Data Comparison")
    print("="*60)
    
    # Simulate getting users from different sources
    rest_users = [
        {"id": 1, "name": "Jan", "email": "jan@example.com"},
        {"id": 2, "name": "Anna", "email": "anna@example.com"},
    ]
    
    graphql_users = [
        {"id": "1", "name": "Jan", "email": "jan@example.com"},
        {"id": "2", "name": "Anna", "email": "anna@example.com"},
    ]
    
    # Build trees for comparison
    adapter = APITreeAdapter()
    rest_nav = adapter.add_response("rest_users", {"users": rest_users})
    graphql_nav = adapter.add_response("graphql_users", {"users": graphql_users})
    
    # Compare names
    rest_names = [n.value for n in rest_nav.find_by_name("name")]
    graphql_names = [n.value for n in graphql_nav.find_by_name("name")]
    
    print(f"\n📊 Comparison:")
    print(f"  REST names: {rest_names}")
    print(f"  GraphQL names: {graphql_names}")
    print(f"  Match: {'✓' if set(rest_names) == set(graphql_names) else '✗'}")
    
    # Compare emails
    rest_emails = set(n.value for n in rest_nav.find_by_name("email"))
    graphql_emails = set(n.value for n in graphql_nav.find_by_name("email"))
    
    print(f"\n  REST emails: {rest_emails}")
    print(f"  GraphQL emails: {graphql_emails}")
    print(f"  Match: {'✓' if rest_emails == graphql_emails else '✗'}")
    
    return rest_emails == graphql_emails


# =============================================================================
# Example 2: Full Test Suite
# =============================================================================

async def example_full_test_suite():
    """Run complete test suite across multiple APIs"""
    print("\n" + "="*60)
    print("Example 2: Full Test Suite")
    print("="*60)
    
    tester = APITester()
    
    # Register REST adapter
    rest_adapter = RESTAdapter("http://localhost:3000")
    tester.register_adapter(APIType.REST, rest_adapter)
    
    # Add REST endpoints
    rest_endpoints = [
        APIEndpoint(
            name="Health Check",
            url="/health",
            expected_status=200,
            tags=["health", "smoke"],
            validations=[
                ValidationRule(name="status", path="$.status", expected="healthy"),
            ]
        ),
        APIEndpoint(
            name="List Users",
            url="/api/users",
            expected_status=200,
            tags=["users", "crud"],
            validations=[
                ValidationRule(name="has_data", path="$.data", type_check="array"),
            ]
        ),
        APIEndpoint(
            name="Get User",
            url="/api/users/1",
            expected_status=200,
            tags=["users", "crud"],
            validations=[
                ValidationRule(name="has_id", path="$.id", expected=1),
            ]
        ),
    ]
    
    for endpoint in rest_endpoints:
        tester.add_endpoint(endpoint, APIType.REST)
    
    # Run tests
    print("\n🧪 Running tests...")
    result = await tester.run_tests(parallel=True)
    
    # Print results
    tester.print_results(result)
    
    return result


# =============================================================================
# Example 3: Performance Testing
# =============================================================================

async def example_performance_testing():
    """Performance and load testing"""
    print("\n" + "="*60)
    print("Example 3: Performance Testing")
    print("="*60)
    
    adapter = RESTAdapter("http://localhost:3000")
    
    endpoint = APIEndpoint(
        name="Performance Test",
        url="/api/users",
        expected_status=200,
    )
    
    # Run multiple requests
    num_requests = 10
    times = []
    
    print(f"\n⚡ Running {num_requests} requests...")
    
    for i in range(num_requests):
        result = await adapter.execute(endpoint)
        times.append(result.response_time_ms)
        status = "✓" if result.status.value == "passed" else "✗"
        print(f"  {status} Request {i+1}: {result.response_time_ms:.2f}ms")
    
    # Calculate statistics
    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)
    
    print(f"\n📊 Statistics:")
    print(f"  Average: {avg_time:.2f}ms")
    print(f"  Min: {min_time:.2f}ms")
    print(f"  Max: {max_time:.2f}ms")
    print(f"  Total: {sum(times):.2f}ms")
    
    return {
        "requests": num_requests,
        "avg_ms": avg_time,
        "min_ms": min_time,
        "max_ms": max_time,
    }


# =============================================================================
# Example 4: Data Pipeline
# =============================================================================

async def example_data_pipeline():
    """Data processing pipeline across sources"""
    print("\n" + "="*60)
    print("Example 4: Data Pipeline")
    print("="*60)
    
    # Step 1: Get users from REST
    print("\n📥 Step 1: Fetch users from REST API")
    rest_adapter = RESTAdapter("http://localhost:3000")
    users_endpoint = APIEndpoint(name="Get Users", url="/api/users")
    
    try:
        users_result = await rest_adapter.execute(users_endpoint)
        users = users_result.response_body.get('data', [])
        print(f"  Fetched {len(users)} users")
    except:
        # Simulate data if API not available
        users = [
            {"id": 1, "name": "Jan", "email": "jan@example.com", "active": True},
            {"id": 2, "name": "Anna", "email": "anna@example.com", "active": True},
            {"id": 3, "name": "Piotr", "email": "piotr@example.com", "active": False},
        ]
        print(f"  Using simulated data: {len(users)} users")
    
    # Step 2: Filter active users
    print("\n🔍 Step 2: Filter active users")
    active_users = [u for u in users if u.get('active', True)]
    print(f"  Active users: {len(active_users)}")
    
    # Step 3: Validate emails
    print("\n✅ Step 3: Validate emails")
    validator = create_composite_validator()
    valid_emails = []
    for user in active_users:
        email = user.get('email', '')
        is_valid, _ = validator.validate(email, "email")
        if is_valid:
            valid_emails.append(email)
            print(f"  ✓ {email}")
        else:
            print(f"  ✗ {email}")
    
    # Step 4: Build tree structure
    print("\n🌳 Step 4: Build tree structure")
    tree = TreeBuilder.from_json({
        "pipeline_result": {
            "total_users": len(users),
            "active_users": len(active_users),
            "valid_emails": valid_emails,
            "timestamp": datetime.now().isoformat()
        }
    })
    nav = TreeNavigator(tree)
    
    # Navigate results
    print("\n📊 Pipeline Results:")
    for leaf in nav.get_leaves():
        print(f"  {leaf.name}: {leaf.value}")
    
    return {
        "total": len(users),
        "active": len(active_users),
        "valid_emails": valid_emails
    }


# =============================================================================
# Example 5: CI/CD Integration Pattern
# =============================================================================

async def example_cicd_pattern():
    """CI/CD integration pattern"""
    print("\n" + "="*60)
    print("Example 5: CI/CD Integration Pattern")
    print("="*60)
    
    class CICDRunner:
        def __init__(self):
            self.results = []
            self.start_time = None
            
        async def run_smoke_tests(self) -> bool:
            """Run critical smoke tests"""
            print("\n🔥 Running smoke tests...")
            
            # Simulate smoke tests
            tests = [
                ("API Health", True),
                ("Database Connection", True),
                ("Cache Available", True),
            ]
            
            all_passed = True
            for name, passed in tests:
                status = "✓" if passed else "✗"
                print(f"  {status} {name}")
                all_passed = all_passed and passed
            
            return all_passed
        
        async def run_integration_tests(self) -> Dict[str, Any]:
            """Run integration tests"""
            print("\n🔗 Running integration tests...")
            
            # Simulate integration tests
            tests = [
                ("User CRUD", True, 45.2),
                ("Order Processing", True, 123.5),
                ("Payment Flow", True, 89.3),
                ("Notification Service", False, 234.1),
            ]
            
            passed = 0
            failed = 0
            for name, success, time_ms in tests:
                status = "✓" if success else "✗"
                print(f"  {status} {name} ({time_ms:.1f}ms)")
                if success:
                    passed += 1
                else:
                    failed += 1
            
            return {"passed": passed, "failed": failed}
        
        async def run_performance_tests(self) -> Dict[str, float]:
            """Run performance tests"""
            print("\n⚡ Running performance tests...")
            
            # Simulate performance metrics
            metrics = {
                "avg_response_ms": 45.3,
                "p95_response_ms": 120.5,
                "p99_response_ms": 250.2,
                "requests_per_second": 150.0,
            }
            
            for name, value in metrics.items():
                print(f"  {name}: {value}")
            
            return metrics
        
        async def generate_report(self, results: Dict[str, Any]) -> str:
            """Generate test report"""
            report = {
                "timestamp": datetime.now().isoformat(),
                "duration_ms": results.get("duration_ms", 0),
                "smoke_tests": results.get("smoke", False),
                "integration_tests": results.get("integration", {}),
                "performance": results.get("performance", {}),
                "overall_status": "PASSED" if results.get("smoke") and results.get("integration", {}).get("failed", 0) == 0 else "FAILED"
            }
            return json.dumps(report, indent=2)
        
        async def run(self) -> int:
            """Run full CI/CD pipeline"""
            self.start_time = time.time()
            results = {}
            
            # Smoke tests
            smoke_passed = await self.run_smoke_tests()
            results["smoke"] = smoke_passed
            
            if not smoke_passed:
                print("\n❌ Smoke tests failed! Stopping pipeline.")
                return 1
            
            # Integration tests
            integration_results = await self.run_integration_tests()
            results["integration"] = integration_results
            
            # Performance tests
            performance_results = await self.run_performance_tests()
            results["performance"] = performance_results
            
            # Calculate duration
            results["duration_ms"] = (time.time() - self.start_time) * 1000
            
            # Generate report
            report = await self.generate_report(results)
            print(f"\n📋 Report:\n{report}")
            
            # Return exit code
            if integration_results.get("failed", 0) > 0:
                print("\n❌ Some tests failed!")
                return 1
            
            print("\n✅ All tests passed!")
            return 0
    
    runner = CICDRunner()
    exit_code = await runner.run()
    
    return exit_code


# =============================================================================
# Example 6: Contract Testing
# =============================================================================

async def example_contract_testing():
    """API contract testing"""
    print("\n" + "="*60)
    print("Example 6: Contract Testing")
    print("="*60)
    
    # Define expected contract
    user_contract = {
        "endpoint": "/api/users/{id}",
        "method": "GET",
        "response": {
            "required_fields": ["id", "name", "email"],
            "field_types": {
                "id": "integer",
                "name": "string",
                "email": "string",
                "active": "boolean"
            }
        }
    }
    
    # Simulate API response
    actual_response = {
        "id": 1,
        "name": "Jan Kowalski",
        "email": "jan@example.com",
        "active": True,
        "createdAt": "2026-01-25T10:00:00Z"
    }
    
    print("\n📜 Contract validation:")
    print(f"  Endpoint: {user_contract['endpoint']}")
    
    # Check required fields
    print("\n  Required fields:")
    missing_fields = []
    for field in user_contract["response"]["required_fields"]:
        if field in actual_response:
            print(f"    ✓ {field}")
        else:
            print(f"    ✗ {field} (missing)")
            missing_fields.append(field)
    
    # Check field types
    print("\n  Field types:")
    type_map = {
        "integer": int,
        "string": str,
        "boolean": bool,
        "number": (int, float),
    }
    
    type_errors = []
    for field, expected_type in user_contract["response"]["field_types"].items():
        if field in actual_response:
            actual_value = actual_response[field]
            expected_python_type = type_map.get(expected_type)
            if isinstance(actual_value, expected_python_type):
                print(f"    ✓ {field}: {expected_type}")
            else:
                print(f"    ✗ {field}: expected {expected_type}, got {type(actual_value).__name__}")
                type_errors.append(field)
    
    # Summary
    contract_valid = len(missing_fields) == 0 and len(type_errors) == 0
    print(f"\n  Contract: {'✓ Valid' if contract_valid else '✗ Invalid'}")
    
    return contract_valid


# =============================================================================
# Example 7: Data Sync Verification
# =============================================================================

async def example_data_sync():
    """Verify data synchronization between systems"""
    print("\n" + "="*60)
    print("Example 7: Data Sync Verification")
    print("="*60)
    
    # Simulate data from different systems
    primary_db = {
        "users": [
            {"id": 1, "name": "Jan", "updated_at": "2026-01-25T10:00:00Z"},
            {"id": 2, "name": "Anna", "updated_at": "2026-01-25T09:00:00Z"},
            {"id": 3, "name": "Piotr", "updated_at": "2026-01-25T08:00:00Z"},
        ]
    }
    
    replica_db = {
        "users": [
            {"id": 1, "name": "Jan", "updated_at": "2026-01-25T10:00:00Z"},
            {"id": 2, "name": "Anna", "updated_at": "2026-01-25T09:00:00Z"},
            # Missing user 3
        ]
    }
    
    cache = {
        "users": [
            {"id": 1, "name": "Jan (cached)", "updated_at": "2026-01-25T09:30:00Z"},  # Stale
            {"id": 2, "name": "Anna", "updated_at": "2026-01-25T09:00:00Z"},
        ]
    }
    
    print("\n🔄 Sync verification:")
    
    # Check replica
    print("\n  Primary vs Replica:")
    primary_ids = {u["id"] for u in primary_db["users"]}
    replica_ids = {u["id"] for u in replica_db["users"]}
    
    missing_in_replica = primary_ids - replica_ids
    if missing_in_replica:
        print(f"    ⚠️ Missing in replica: {missing_in_replica}")
    else:
        print("    ✓ All records synced")
    
    # Check cache freshness
    print("\n  Primary vs Cache:")
    primary_map = {u["id"]: u for u in primary_db["users"]}
    cache_map = {u["id"]: u for u in cache["users"]}
    
    stale_cache = []
    for id, cached in cache_map.items():
        if id in primary_map:
            if cached["updated_at"] < primary_map[id]["updated_at"]:
                stale_cache.append(id)
                print(f"    ⚠️ User {id}: cache stale")
            elif cached["name"] != primary_map[id]["name"]:
                stale_cache.append(id)
                print(f"    ⚠️ User {id}: name mismatch")
            else:
                print(f"    ✓ User {id}: in sync")
    
    # Summary
    issues = len(missing_in_replica) + len(stale_cache)
    print(f"\n  Summary: {issues} sync issues found")
    
    return issues == 0


# =============================================================================
# Example 8: Health Dashboard
# =============================================================================

async def example_health_dashboard():
    """Generate health dashboard data"""
    print("\n" + "="*60)
    print("Example 8: Health Dashboard")
    print("="*60)
    
    # Simulate service health checks
    services = [
        {"name": "API Gateway", "status": "healthy", "latency_ms": 12, "uptime": 99.99},
        {"name": "User Service", "status": "healthy", "latency_ms": 45, "uptime": 99.95},
        {"name": "Order Service", "status": "degraded", "latency_ms": 250, "uptime": 98.50},
        {"name": "Payment Service", "status": "healthy", "latency_ms": 89, "uptime": 99.99},
        {"name": "Notification Service", "status": "unhealthy", "latency_ms": 0, "uptime": 95.00},
    ]
    
    print("\n📊 Service Health Dashboard")
    print("-" * 60)
    
    status_icons = {
        "healthy": "🟢",
        "degraded": "🟡",
        "unhealthy": "🔴"
    }
    
    for service in services:
        icon = status_icons.get(service["status"], "⚪")
        print(f"  {icon} {service['name']:<25} {service['latency_ms']:>5}ms  {service['uptime']:>6.2f}%")
    
    # Summary
    healthy = sum(1 for s in services if s["status"] == "healthy")
    degraded = sum(1 for s in services if s["status"] == "degraded")
    unhealthy = sum(1 for s in services if s["status"] == "unhealthy")
    
    print("-" * 60)
    print(f"  Total: {len(services)} services")
    print(f"  🟢 Healthy: {healthy}  🟡 Degraded: {degraded}  🔴 Unhealthy: {unhealthy}")
    
    # Build tree for further analysis
    tree = TreeBuilder.from_json({"services": services})
    nav = TreeNavigator(tree)
    
    # Find unhealthy services
    unhealthy_services = [
        n.parent().to_dict() for n in nav.find_by_value("unhealthy")
    ]
    
    if unhealthy_services:
        print(f"\n  ⚠️ Action required for: {[s.get('name') for s in unhealthy_services]}")
    
    return {"healthy": healthy, "degraded": degraded, "unhealthy": unhealthy}


# =============================================================================
# Main Runner
# =============================================================================

async def run_all_examples():
    """Run all combined examples"""
    print("\n" + "="*60)
    print("🚀 COMBINED/ADVANCED EXAMPLES")
    print("="*60)
    
    await example_multi_source_comparison()
    
    try:
        await example_full_test_suite()
    except Exception as e:
        print(f"  ⚠️ Skipped (requires running services): {e}")
    
    try:
        await example_performance_testing()
    except Exception as e:
        print(f"  ⚠️ Skipped (requires running services): {e}")
    
    await example_data_pipeline()
    await example_cicd_pattern()
    await example_contract_testing()
    await example_data_sync()
    await example_health_dashboard()
    
    print("\n" + "="*60)
    print("✅ All combined examples completed!")
    print("="*60)


if __name__ == "__main__":
    asyncio.run(run_all_examples())
