"""
Tree Adapter - Converts API responses to navigable tree structure

This module provides integration with NLP2Tree for natural language
navigation of API responses and schemas.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Iterator, List, Optional, Union
import json


class NodeType(str, Enum):
    """Type of tree node"""
    ROOT = "root"
    BRANCH = "branch"
    LEAF = "leaf"
    ARRAY = "array"
    OBJECT = "object"


@dataclass
class TreeNode:
    """Universal tree node representation"""
    name: str
    path: str
    node_type: NodeType
    value: Any = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    _children: List['TreeNode'] = field(default_factory=list)
    _parent: Optional['TreeNode'] = None

    def children(self) -> Iterator['TreeNode']:
        """Iterate over children"""
        return iter(self._children)

    def parent(self) -> Optional['TreeNode']:
        """Get parent node"""
        return self._parent

    def add_child(self, child: 'TreeNode') -> None:
        """Add child node"""
        child._parent = self
        self._children.append(child)

    def find(self, predicate) -> List['TreeNode']:
        """Find nodes matching predicate"""
        results = []
        if predicate(self):
            results.append(self)
        for child in self._children:
            results.extend(child.find(predicate))
        return results

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "name": self.name,
            "path": self.path,
            "type": self.node_type.value,
            "value": self.value,
            "metadata": self.metadata,
            "children": [c.to_dict() for c in self._children]
        }

    def __repr__(self) -> str:
        return f"TreeNode({self.path}, type={self.node_type.value})"


class TreeBuilder:
    """Builds tree structure from various data formats"""

    @staticmethod
    def from_json(data: Any, root_name: str = "root") -> TreeNode:
        """Build tree from JSON/dict data"""
        return TreeBuilder._build_node(data, root_name, "$")

    @staticmethod
    def _build_node(data: Any, name: str, path: str) -> TreeNode:
        """Recursively build tree nodes"""
        if isinstance(data, dict):
            node = TreeNode(
                name=name,
                path=path,
                node_type=NodeType.OBJECT,
                metadata={"keys": list(data.keys()), "size": len(data)}
            )
            for key, value in data.items():
                child_path = f"{path}.{key}"
                child = TreeBuilder._build_node(value, key, child_path)
                node.add_child(child)

        elif isinstance(data, list):
            node = TreeNode(
                name=name,
                path=path,
                node_type=NodeType.ARRAY,
                metadata={"length": len(data)}
            )
            for i, item in enumerate(data):
                child_path = f"{path}[{i}]"
                child = TreeBuilder._build_node(item, f"[{i}]", child_path)
                node.add_child(child)

        else:
            # Leaf node
            node = TreeNode(
                name=name,
                path=path,
                node_type=NodeType.LEAF,
                value=data,
                metadata={"type": type(data).__name__}
            )

        return node

    @staticmethod
    def from_openapi(spec: Dict[str, Any]) -> TreeNode:
        """Build tree from OpenAPI specification"""
        root = TreeNode(
            name=spec.get("info", {}).get("title", "API"),
            path="$",
            node_type=NodeType.ROOT,
            metadata={
                "version": spec.get("info", {}).get("version"),
                "openapi": spec.get("openapi")
            }
        )

        # Add paths
        paths_node = TreeNode(name="paths", path="$.paths", node_type=NodeType.BRANCH)
        root.add_child(paths_node)

        for path, methods in spec.get("paths", {}).items():
            path_node = TreeNode(
                name=path,
                path=f"$.paths.{path}",
                node_type=NodeType.BRANCH,
                metadata={"endpoint": path}
            )
            paths_node.add_child(path_node)

            for method, details in methods.items():
                if method.startswith("x-"):
                    continue
                method_node = TreeNode(
                    name=method.upper(),
                    path=f"$.paths.{path}.{method}",
                    node_type=NodeType.LEAF,
                    value=details,
                    metadata={
                        "method": method.upper(),
                        "summary": details.get("summary"),
                        "tags": details.get("tags", []),
                        "security": details.get("security", [])
                    }
                )
                path_node.add_child(method_node)

        # Add schemas
        schemas = spec.get("components", {}).get("schemas", {})
        if schemas:
            schemas_node = TreeNode(
                name="schemas",
                path="$.components.schemas",
                node_type=NodeType.BRANCH
            )
            root.add_child(schemas_node)

            for schema_name, schema_def in schemas.items():
                schema_node = TreeBuilder._build_node(
                    schema_def,
                    schema_name,
                    f"$.components.schemas.{schema_name}"
                )
                schemas_node.add_child(schema_node)

        return root


class TreeNavigator:
    """Navigate tree structures using simple queries"""

    def __init__(self, root: TreeNode):
        self.root = root

    def find_by_path(self, path: str) -> Optional[TreeNode]:
        """Find node by exact path"""
        parts = self._parse_path(path)
        current = self.root

        for part in parts:
            found = False
            for child in current.children():
                if child.name == part or child.path.endswith(part):
                    current = child
                    found = True
                    break
            if not found:
                return None

        return current

    def find_by_name(self, name: str) -> List[TreeNode]:
        """Find all nodes with given name"""
        return self.root.find(lambda n: n.name == name)

    def find_by_type(self, node_type: NodeType) -> List[TreeNode]:
        """Find all nodes of given type"""
        return self.root.find(lambda n: n.node_type == node_type)

    def find_by_value(self, value: Any) -> List[TreeNode]:
        """Find leaf nodes with given value"""
        return self.root.find(lambda n: n.value == value)

    def find_by_metadata(self, key: str, value: Any) -> List[TreeNode]:
        """Find nodes with specific metadata"""
        return self.root.find(lambda n: n.metadata.get(key) == value)

    def search(self, query: str) -> List[TreeNode]:
        """Search nodes by name pattern (case-insensitive)"""
        query_lower = query.lower()
        return self.root.find(lambda n: query_lower in n.name.lower())

    def get_leaves(self) -> List[TreeNode]:
        """Get all leaf nodes"""
        return self.root.find(lambda n: n.node_type == NodeType.LEAF)

    def get_branches(self) -> List[TreeNode]:
        """Get all branch nodes"""
        return self.root.find(
            lambda n: n.node_type in (NodeType.BRANCH, NodeType.OBJECT, NodeType.ARRAY)
        )

    def _parse_path(self, path: str) -> List[str]:
        """Parse path string into parts"""
        # Handle JSONPath-like syntax
        path = path.replace("$.", "").replace("$", "")
        parts = []
        current = ""

        for char in path:
            if char == ".":
                if current:
                    parts.append(current)
                    current = ""
            elif char == "[":
                if current:
                    parts.append(current)
                    current = ""
                current = "["
            elif char == "]":
                current += "]"
                parts.append(current)
                current = ""
            else:
                current += char

        if current:
            parts.append(current)

        return parts


class APITreeAdapter:
    """Adapter for converting API responses to trees"""

    def __init__(self):
        self.trees: Dict[str, TreeNode] = {}

    def add_response(self, name: str, data: Any) -> TreeNavigator:
        """Add API response and return navigator"""
        tree = TreeBuilder.from_json(data, name)
        self.trees[name] = tree
        return TreeNavigator(tree)

    def add_openapi(self, name: str, spec: Dict[str, Any]) -> TreeNavigator:
        """Add OpenAPI spec and return navigator"""
        tree = TreeBuilder.from_openapi(spec)
        self.trees[name] = tree
        return TreeNavigator(tree)

    def get_navigator(self, name: str) -> Optional[TreeNavigator]:
        """Get navigator for named tree"""
        tree = self.trees.get(name)
        if tree:
            return TreeNavigator(tree)
        return None

    def list_trees(self) -> List[str]:
        """List all stored trees"""
        return list(self.trees.keys())


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example: Parse API response
    api_response = {
        "data": {
            "users": [
                {"id": 1, "name": "Jan", "email": "jan@example.com"},
                {"id": 2, "name": "Anna", "email": "anna@example.com"},
            ],
            "total": 2
        },
        "meta": {
            "page": 1,
            "limit": 10
        }
    }

    # Build tree
    tree = TreeBuilder.from_json(api_response, "api_response")
    nav = TreeNavigator(tree)

    # Navigate
    print("All leaves:")
    for leaf in nav.get_leaves():
        print(f"  {leaf.path} = {leaf.value}")

    print("\nFind 'email' nodes:")
    for node in nav.find_by_name("email"):
        print(f"  {node.path} = {node.value}")

    print("\nSearch 'user':")
    for node in nav.search("user"):
        print(f"  {node.path}")

    # Export
    print("\nTree structure:")
    print(json.dumps(tree.to_dict(), indent=2, default=str))
