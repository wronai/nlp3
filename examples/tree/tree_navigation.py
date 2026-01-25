#!/usr/bin/env python3
"""
Tree Navigation Examples

Demonstrates tree-based data navigation:
- Building trees from various sources
- Navigating tree structures
- Searching and filtering nodes
- OpenAPI schema navigation
- Integration with API responses
"""

import json
from src.tree_adapter import (
    TreeNode,
    NodeType,
    TreeBuilder,
    TreeNavigator,
    APITreeAdapter,
)


# =============================================================================
# Example 1: Build Tree from JSON
# =============================================================================

def example_build_tree():
    """Build tree from JSON data"""
    print("\n" + "="*60)
    print("Example 1: Build Tree from JSON")
    print("="*60)
    
    data = {
        "company": "TechCorp",
        "employees": [
            {"id": 1, "name": "Alice", "department": "Engineering"},
            {"id": 2, "name": "Bob", "department": "Marketing"},
        ],
        "offices": {
            "hq": {"city": "Warsaw", "country": "Poland"},
            "branch": {"city": "Berlin", "country": "Germany"}
        }
    }
    
    tree = TreeBuilder.from_json(data, "company_data")
    
    print(f"Root: {tree.name}")
    print(f"Type: {tree.node_type.value}")
    print(f"Children: {len(list(tree.children()))}")
    
    # Print first level
    for child in tree.children():
        print(f"  - {child.name} ({child.node_type.value})")
    
    return tree


# =============================================================================
# Example 2: Navigate Tree
# =============================================================================

def example_navigate_tree():
    """Navigate through tree structure"""
    print("\n" + "="*60)
    print("Example 2: Navigate Tree")
    print("="*60)
    
    data = {
        "users": [
            {"id": 1, "profile": {"name": "Jan", "email": "jan@example.com"}},
            {"id": 2, "profile": {"name": "Anna", "email": "anna@example.com"}},
        ],
        "settings": {
            "theme": "dark",
            "language": "pl"
        }
    }
    
    tree = TreeBuilder.from_json(data)
    nav = TreeNavigator(tree)
    
    # Find by name
    print("\n🔍 Find nodes named 'email':")
    email_nodes = nav.find_by_name("email")
    for node in email_nodes:
        print(f"  Path: {node.path}")
        print(f"  Value: {node.value}")
    
    # Find by type
    print("\n🔍 Find all arrays:")
    arrays = nav.find_by_type(NodeType.ARRAY)
    for arr in arrays:
        print(f"  {arr.path} (length: {arr.metadata.get('length')})")
    
    # Find by value
    print("\n🔍 Find value 'dark':")
    dark_nodes = nav.find_by_value("dark")
    for node in dark_nodes:
        print(f"  {node.path}")
    
    return nav


# =============================================================================
# Example 3: Search Tree
# =============================================================================

def example_search_tree():
    """Search tree by pattern"""
    print("\n" + "="*60)
    print("Example 3: Search Tree")
    print("="*60)
    
    data = {
        "user_profile": {"user_name": "Jan", "user_email": "jan@test.com"},
        "user_settings": {"notifications": True},
        "system_config": {"debug": False}
    }
    
    tree = TreeBuilder.from_json(data)
    nav = TreeNavigator(tree)
    
    # Search by pattern
    print("\n🔍 Search 'user':")
    user_nodes = nav.search("user")
    for node in user_nodes:
        print(f"  {node.path}")
    
    print("\n🔍 Search 'config':")
    config_nodes = nav.search("config")
    for node in config_nodes:
        print(f"  {node.path}")
    
    return nav


# =============================================================================
# Example 4: Get Leaves and Branches
# =============================================================================

def example_leaves_branches():
    """Get all leaves and branches"""
    print("\n" + "="*60)
    print("Example 4: Leaves and Branches")
    print("="*60)
    
    data = {
        "level1": {
            "level2a": {
                "value1": "leaf1",
                "value2": "leaf2"
            },
            "level2b": "leaf3"
        },
        "simple": "leaf4"
    }
    
    tree = TreeBuilder.from_json(data)
    nav = TreeNavigator(tree)
    
    # Get all leaves
    print("\n🍃 Leaves:")
    leaves = nav.get_leaves()
    for leaf in leaves:
        print(f"  {leaf.path} = {leaf.value}")
    
    # Get all branches
    print("\n🌿 Branches:")
    branches = nav.get_branches()
    for branch in branches:
        children_count = len(list(branch.children()))
        print(f"  {branch.path} ({children_count} children)")
    
    return nav


# =============================================================================
# Example 5: Find by Metadata
# =============================================================================

def example_metadata_search():
    """Search by node metadata"""
    print("\n" + "="*60)
    print("Example 5: Find by Metadata")
    print("="*60)
    
    data = {
        "items": [1, 2, 3, 4, 5],
        "config": {"a": 1, "b": 2},
        "nested": {"deep": {"values": [10, 20]}}
    }
    
    tree = TreeBuilder.from_json(data)
    nav = TreeNavigator(tree)
    
    # Find arrays by length
    print("\n🔍 Find arrays with length 5:")
    nodes = nav.find_by_metadata("length", 5)
    for node in nodes:
        print(f"  {node.path}")
    
    # Find arrays with length 2
    print("\n🔍 Find arrays with length 2:")
    nodes = nav.find_by_metadata("length", 2)
    for node in nodes:
        print(f"  {node.path}")
    
    # Find objects with 2 keys
    print("\n🔍 Find objects with 2 keys:")
    nodes = nav.find_by_metadata("size", 2)
    for node in nodes:
        print(f"  {node.path} (keys: {node.metadata.get('keys')})")
    
    return nav


# =============================================================================
# Example 6: API Tree Adapter
# =============================================================================

def example_api_adapter():
    """Use API Tree Adapter for multiple responses"""
    print("\n" + "="*60)
    print("Example 6: API Tree Adapter")
    print("="*60)
    
    adapter = APITreeAdapter()
    
    # Add first response
    users_response = {
        "data": [
            {"id": 1, "name": "Jan"},
            {"id": 2, "name": "Anna"}
        ],
        "total": 2
    }
    nav1 = adapter.add_response("users", users_response)
    
    # Add second response
    products_response = {
        "products": [
            {"sku": "A001", "name": "Laptop", "price": 999},
            {"sku": "A002", "name": "Phone", "price": 599}
        ]
    }
    nav2 = adapter.add_response("products", products_response)
    
    print(f"\n📦 Stored trees: {adapter.list_trees()}")
    
    # Navigate users
    print("\n👥 Users:")
    names = nav1.find_by_name("name")
    for node in names:
        print(f"  {node.value}")
    
    # Navigate products
    print("\n📦 Products:")
    skus = nav2.find_by_name("sku")
    for node in skus:
        print(f"  {node.value}")
    
    return adapter


# =============================================================================
# Example 7: OpenAPI Schema Navigation
# =============================================================================

def example_openapi_navigation():
    """Navigate OpenAPI specification"""
    print("\n" + "="*60)
    print("Example 7: OpenAPI Schema Navigation")
    print("="*60)
    
    openapi_spec = {
        "openapi": "3.0.0",
        "info": {
            "title": "Sample API",
            "version": "1.0.0"
        },
        "paths": {
            "/users": {
                "get": {
                    "summary": "List users",
                    "tags": ["users"],
                    "security": [{"bearerAuth": []}]
                },
                "post": {
                    "summary": "Create user",
                    "tags": ["users"],
                    "security": [{"bearerAuth": []}]
                }
            },
            "/products": {
                "get": {
                    "summary": "List products",
                    "tags": ["products"],
                    "security": []
                }
            }
        },
        "components": {
            "schemas": {
                "User": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "name": {"type": "string"},
                        "email": {"type": "string", "format": "email"}
                    }
                },
                "Product": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "name": {"type": "string"},
                        "price": {"type": "number"}
                    }
                }
            }
        }
    }
    
    tree = TreeBuilder.from_openapi(openapi_spec)
    nav = TreeNavigator(tree)
    
    print(f"\n📋 API: {tree.name}")
    print(f"   Version: {tree.metadata.get('version')}")
    
    # Find all endpoints
    print("\n🔗 Endpoints:")
    paths_node = nav.find_by_name("paths")
    if paths_node:
        for path_node in paths_node[0].children():
            print(f"\n  {path_node.name}:")
            for method_node in path_node.children():
                summary = method_node.metadata.get('summary', 'No summary')
                has_security = bool(method_node.metadata.get('security'))
                security_icon = "🔒" if has_security else "🔓"
                print(f"    {security_icon} {method_node.name}: {summary}")
    
    # Find schemas
    print("\n📦 Schemas:")
    schemas_node = nav.find_by_name("schemas")
    if schemas_node:
        for schema in schemas_node[0].children():
            print(f"  - {schema.name}")
    
    return nav


# =============================================================================
# Example 8: Tree to Dict Export
# =============================================================================

def example_tree_export():
    """Export tree to dictionary"""
    print("\n" + "="*60)
    print("Example 8: Tree Export")
    print("="*60)
    
    data = {
        "config": {
            "app": "test",
            "version": "1.0"
        }
    }
    
    tree = TreeBuilder.from_json(data, "config_tree")
    
    # Export to dict
    exported = tree.to_dict()
    
    print("Exported tree structure:")
    print(json.dumps(exported, indent=2, default=str)[:500] + "...")
    
    return exported


# =============================================================================
# Example 9: Custom Tree Building
# =============================================================================

def example_custom_tree():
    """Build custom tree manually"""
    print("\n" + "="*60)
    print("Example 9: Custom Tree Building")
    print("="*60)
    
    # Build tree manually
    root = TreeNode(
        name="filesystem",
        path="/",
        node_type=NodeType.ROOT,
        metadata={"type": "directory"}
    )
    
    home = TreeNode(
        name="home",
        path="/home",
        node_type=NodeType.BRANCH,
        metadata={"type": "directory"}
    )
    root.add_child(home)
    
    user = TreeNode(
        name="user",
        path="/home/user",
        node_type=NodeType.BRANCH,
        metadata={"type": "directory"}
    )
    home.add_child(user)
    
    file1 = TreeNode(
        name="document.txt",
        path="/home/user/document.txt",
        node_type=NodeType.LEAF,
        value="Hello World",
        metadata={"type": "file", "size": 11}
    )
    user.add_child(file1)
    
    file2 = TreeNode(
        name="config.json",
        path="/home/user/config.json",
        node_type=NodeType.LEAF,
        value={"theme": "dark"},
        metadata={"type": "file", "size": 50}
    )
    user.add_child(file2)
    
    # Navigate
    nav = TreeNavigator(root)
    
    print("📁 Filesystem tree:")
    
    def print_tree(node, indent=0):
        icon = "📁" if node.node_type != NodeType.LEAF else "📄"
        print("  " * indent + f"{icon} {node.name}")
        for child in node.children():
            print_tree(child, indent + 1)
    
    print_tree(root)
    
    # Find files
    print("\n📄 Files:")
    files = nav.find_by_metadata("type", "file")
    for f in files:
        print(f"  {f.path} ({f.metadata.get('size')} bytes)")
    
    return nav


# =============================================================================
# Example 10: Complex Query
# =============================================================================

def example_complex_query():
    """Complex tree queries"""
    print("\n" + "="*60)
    print("Example 10: Complex Queries")
    print("="*60)
    
    data = {
        "departments": [
            {
                "name": "Engineering",
                "budget": 500000,
                "employees": [
                    {"name": "Alice", "salary": 80000, "level": "senior"},
                    {"name": "Bob", "salary": 60000, "level": "junior"},
                    {"name": "Carol", "salary": 90000, "level": "senior"}
                ]
            },
            {
                "name": "Marketing",
                "budget": 300000,
                "employees": [
                    {"name": "Dave", "salary": 70000, "level": "senior"},
                    {"name": "Eve", "salary": 55000, "level": "junior"}
                ]
            }
        ]
    }
    
    tree = TreeBuilder.from_json(data)
    nav = TreeNavigator(tree)
    
    # Find all employees
    print("👥 All employees:")
    names = nav.find_by_name("name")
    # Filter to only employee names (not department names)
    employee_names = [n for n in names if "employees" in n.path]
    for node in employee_names:
        print(f"  {node.value}")
    
    # Find all salaries
    print("\n💰 Salaries:")
    salaries = nav.find_by_name("salary")
    total = 0
    for node in salaries:
        total += node.value
        print(f"  {node.path}: ${node.value:,}")
    print(f"  Total: ${total:,}")
    
    # Find senior employees (using custom predicate)
    print("\n⭐ Senior employees:")
    levels = nav.find_by_name("level")
    for node in levels:
        if node.value == "senior":
            # Get sibling 'name' node
            parent = node.parent()
            if parent:
                for sibling in parent.children():
                    if sibling.name == "name":
                        print(f"  {sibling.value}")
    
    return nav


# =============================================================================
# Main Runner
# =============================================================================

def run_all_examples():
    """Run all tree navigation examples"""
    print("\n" + "="*60)
    print("🚀 TREE NAVIGATION EXAMPLES")
    print("="*60)
    
    example_build_tree()
    example_navigate_tree()
    example_search_tree()
    example_leaves_branches()
    example_metadata_search()
    example_api_adapter()
    example_openapi_navigation()
    example_tree_export()
    example_custom_tree()
    example_complex_query()
    
    print("\n" + "="*60)
    print("✅ All tree navigation examples completed!")
    print("="*60)


if __name__ == "__main__":
    run_all_examples()
