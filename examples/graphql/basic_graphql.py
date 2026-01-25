#!/usr/bin/env python3
"""
GraphQL API Testing Examples

Demonstrates various GraphQL testing scenarios:
- Basic queries
- Queries with variables
- Mutations
- Fragments and nested queries
- Error handling
- Pagination and filtering
"""

import asyncio
import os
from src.api_tester import (
    APITester,
    APIType,
    APIEndpoint,
    ValidationRule,
    GraphQLAdapter,
)


# =============================================================================
# Example 1: Basic Query
# =============================================================================

async def example_basic_query():
    """Simple GraphQL query"""
    print("\n" + "="*60)
    print("Example 1: Basic GraphQL Query")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Get All Users",
        url="/graphql",
        body={
            "query": """
                query {
                    users {
                        id
                        name
                        email
                        city
                    }
                }
            """
        },
        validations=[
            ValidationRule(
                name="users_returned",
                path="$.users",
                type_check="array"
            ),
            ValidationRule(
                name="first_user_has_id",
                path="$.users[0].id",
                type_check="string"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Users found: {len(result.response_body.get('data', {}).get('users', []))}")
    
    for user in result.response_body.get('data', {}).get('users', [])[:3]:
        print(f"  - {user.get('name')} ({user.get('email')})")
    
    return result


# =============================================================================
# Example 2: Query with Variables
# =============================================================================

async def example_query_variables():
    """GraphQL query with variables"""
    print("\n" + "="*60)
    print("Example 2: Query with Variables")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Get User by ID",
        url="/graphql",
        body={
            "query": """
                query GetUser($id: ID!) {
                    user(id: $id) {
                        id
                        name
                        email
                        role
                        posts {
                            id
                            title
                        }
                    }
                }
            """,
            "variables": {
                "id": "1"
            }
        },
        validations=[
            ValidationRule(name="user_found", path="$.user", type_check="object"),
            ValidationRule(name="user_id", path="$.user.id", expected="1"),
            ValidationRule(name="has_role", path="$.user.role", type_check="string"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    user = result.response_body.get('data', {}).get('user', {})
    print(f"User: {user.get('name')} (Role: {user.get('role')})")
    print(f"Posts: {len(user.get('posts', []))}")
    
    return result


# =============================================================================
# Example 3: Nested Query
# =============================================================================

async def example_nested_query():
    """Query with nested relationships"""
    print("\n" + "="*60)
    print("Example 3: Nested Query")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Posts with Authors and Comments",
        url="/graphql",
        body={
            "query": """
                query {
                    posts(published: true) {
                        id
                        title
                        status
                        author {
                            id
                            name
                        }
                        comments {
                            id
                            text
                            author {
                                name
                            }
                        }
                        commentCount
                    }
                }
            """
        },
        validations=[
            ValidationRule(name="posts_array", path="$.posts", type_check="array"),
            ValidationRule(name="first_post_title", path="$.posts[0].title", type_check="string"),
            ValidationRule(name="has_author", path="$.posts[0].author.name", type_check="string"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    posts = result.response_body.get('data', {}).get('posts', [])
    for post in posts:
        print(f"\n📝 {post.get('title')}")
        print(f"   Author: {post.get('author', {}).get('name')}")
        print(f"   Comments: {post.get('commentCount')}")
    
    return result


# =============================================================================
# Example 4: Filtering Query
# =============================================================================

async def example_filtering():
    """Query with filters"""
    print("\n" + "="*60)
    print("Example 4: Filtering Query")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    # Filter users by role
    endpoint = APIEndpoint(
        name="Filter Users by Role",
        url="/graphql",
        body={
            "query": """
                query GetUsersByRole($role: Role!) {
                    users(role: $role) {
                        id
                        name
                        role
                    }
                }
            """,
            "variables": {
                "role": "ADMIN"
            }
        },
        validations=[
            ValidationRule(name="users_array", path="$.users", type_check="array"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    users = result.response_body.get('data', {}).get('users', [])
    print(f"Admin users: {len(users)}")
    for user in users:
        print(f"  - {user.get('name')} ({user.get('role')})")
    
    return result


# =============================================================================
# Example 5: Mutation - Create
# =============================================================================

async def example_mutation_create():
    """Create mutation"""
    print("\n" + "="*60)
    print("Example 5: Mutation - Create")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Create User",
        url="/graphql",
        body={
            "query": """
                mutation CreateUser($input: CreateUserInput!) {
                    createUser(input: $input) {
                        id
                        name
                        email
                        role
                    }
                }
            """,
            "variables": {
                "input": {
                    "name": "New GraphQL User",
                    "email": "graphql@example.com",
                    "city": "Berlin",
                    "role": "USER"
                }
            }
        },
        validations=[
            ValidationRule(name="user_created", path="$.createUser", type_check="object"),
            ValidationRule(name="has_id", path="$.createUser.id", type_check="string"),
            ValidationRule(name="name_correct", path="$.createUser.name", expected="New GraphQL User"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    user = result.response_body.get('data', {}).get('createUser', {})
    print(f"Created user: {user.get('name')} (ID: {user.get('id')})")
    
    return result


# =============================================================================
# Example 6: Mutation - Update
# =============================================================================

async def example_mutation_update():
    """Update mutation"""
    print("\n" + "="*60)
    print("Example 6: Mutation - Update")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Update User",
        url="/graphql",
        body={
            "query": """
                mutation UpdateUser($id: ID!, $input: UpdateUserInput!) {
                    updateUser(id: $id, input: $input) {
                        id
                        name
                        city
                    }
                }
            """,
            "variables": {
                "id": "1",
                "input": {
                    "city": "Amsterdam"
                }
            }
        },
        validations=[
            ValidationRule(name="user_updated", path="$.updateUser", type_check="object"),
            ValidationRule(name="city_changed", path="$.updateUser.city", expected="Amsterdam"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    user = result.response_body.get('data', {}).get('updateUser', {})
    print(f"Updated user: {user.get('name')} - City: {user.get('city')}")
    
    return result


# =============================================================================
# Example 7: Create Post Mutation
# =============================================================================

async def example_create_post():
    """Create post mutation"""
    print("\n" + "="*60)
    print("Example 7: Create Post Mutation")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Create Post",
        url="/graphql",
        body={
            "query": """
                mutation CreatePost($input: CreatePostInput!) {
                    createPost(input: $input) {
                        id
                        title
                        content
                        author {
                            name
                        }
                    }
                }
            """,
            "variables": {
                "input": {
                    "title": "My New Post",
                    "content": "This is the content of my new post",
                    "authorId": "1",
                    "published": False
                }
            }
        },
        validations=[
            ValidationRule(name="post_created", path="$.createPost.id", type_check="string"),
            ValidationRule(name="title_correct", path="$.createPost.title", expected="My New Post"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    post = result.response_body.get('data', {}).get('createPost', {})
    print(f"Created post: '{post.get('title')}' by {post.get('author', {}).get('name')}")
    
    return result


# =============================================================================
# Example 8: Stats Query
# =============================================================================

async def example_stats_query():
    """Get statistics"""
    print("\n" + "="*60)
    print("Example 8: Stats Query")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Get Stats",
        url="/graphql",
        body={
            "query": """
                query {
                    stats {
                        totalUsers
                        totalPosts
                        totalComments
                        publishedPosts
                    }
                }
            """
        },
        validations=[
            ValidationRule(name="has_stats", path="$.stats", type_check="object"),
            ValidationRule(name="total_users", path="$.stats.totalUsers", type_check="integer"),
            ValidationRule(name="total_posts", path="$.stats.totalPosts", type_check="integer"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    stats = result.response_body.get('data', {}).get('stats', {})
    print(f"📊 Statistics:")
    print(f"   Total Users: {stats.get('totalUsers')}")
    print(f"   Total Posts: {stats.get('totalPosts')}")
    print(f"   Published Posts: {stats.get('publishedPosts')}")
    print(f"   Total Comments: {stats.get('totalComments')}")
    
    return result


# =============================================================================
# Example 9: Error Handling
# =============================================================================

async def example_error_handling():
    """GraphQL error handling"""
    print("\n" + "="*60)
    print("Example 9: Error Handling")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    # Query non-existent user
    endpoint = APIEndpoint(
        name="Non-existent User",
        url="/graphql",
        body={
            "query": """
                query {
                    user(id: "99999") {
                        id
                        name
                    }
                }
            """
        },
        validations=[
            ValidationRule(name="user_null", path="$.user", expected=None, required=False),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    user = result.response_body.get('data', {}).get('user')
    print(f"User found: {user}")
    
    # Invalid query
    invalid_endpoint = APIEndpoint(
        name="Invalid Query",
        url="/graphql",
        body={
            "query": """
                query {
                    invalidField {
                        id
                    }
                }
            """
        },
    )
    
    invalid_result = await adapter.execute(invalid_endpoint)
    print(f"\nInvalid query status: {invalid_result.status.value}")
    if invalid_result.error_message:
        print(f"Error: {invalid_result.error_message[:100]}...")
    
    return result


# =============================================================================
# Example 10: Complex Query with Multiple Operations
# =============================================================================

async def example_complex_query():
    """Complex query combining multiple data types"""
    print("\n" + "="*60)
    print("Example 10: Complex Query")
    print("="*60)
    
    adapter = GraphQLAdapter(os.getenv("GRAPHQL_API_URL", "http://localhost:4000"))
    
    endpoint = APIEndpoint(
        name="Complex Dashboard Query",
        url="/graphql",
        body={
            "query": """
                query DashboardData($userId: ID!, $postLimit: Int) {
                    user(id: $userId) {
                        id
                        name
                        email
                        postCount
                    }
                    posts(limit: $postLimit) {
                        id
                        title
                        status
                        author {
                            name
                        }
                    }
                    stats {
                        totalUsers
                        publishedPosts
                    }
                }
            """,
            "variables": {
                "userId": "1",
                "postLimit": 5
            }
        },
        validations=[
            ValidationRule(name="has_user", path="$.user", type_check="object"),
            ValidationRule(name="has_posts", path="$.posts", type_check="array"),
            ValidationRule(name="has_stats", path="$.stats", type_check="object"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    
    data = result.response_body.get('data', {})
    user = data.get('user', {})
    posts = data.get('posts', [])
    stats = data.get('stats', {})
    
    print(f"\n👤 User: {user.get('name')} ({user.get('postCount')} posts)")
    print(f"\n📝 Recent Posts ({len(posts)}):")
    for post in posts[:3]:
        print(f"   - {post.get('title')} ({post.get('status')})")
    print(f"\n📊 Stats: {stats.get('totalUsers')} users, {stats.get('publishedPosts')} published posts")
    
    return result


# =============================================================================
# Main Runner
# =============================================================================

async def run_all_examples():
    """Run all GraphQL examples"""
    print("\n" + "="*60)
    print("🚀 GRAPHQL API EXAMPLES")
    print("="*60)
    
    try:
        await example_basic_query()
        await example_query_variables()
        await example_nested_query()
        await example_filtering()
        await example_mutation_create()
        await example_mutation_update()
        await example_create_post()
        await example_stats_query()
        await example_error_handling()
        await example_complex_query()
        
        print("\n" + "="*60)
        print("✅ All GraphQL examples completed!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure the GraphQL mock server is running on port 4000")
        print("Run: docker-compose up graphql-mock")


if __name__ == "__main__":
    asyncio.run(run_all_examples())
