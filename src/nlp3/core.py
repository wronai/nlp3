"""Core NLP2Tree Components"""

from enum import Enum
from typing import Protocol, Iterator, Optional, Any, Dict, List
from abc import ABC, abstractmethod
from dataclasses import dataclass
import asyncio
import os
import time
from pathlib import Path


class NodeType(Enum):
    """Type of tree node"""
    BRANCH = "branch"  # Has children
    LEAF = "leaf"      # No children, has value


@dataclass
class NodeMetadata:
    """Metadata for tree nodes"""
    size: Optional[int] = None
    modified: Optional[float] = None
    mime_type: Optional[str] = None
    permissions: Optional[str] = None
    extra: Dict[str, Any] = None


class TreeNode(Protocol):
    """Universal tree node protocol"""
    
    @property
    def name(self) -> str:
        """Node name"""
        ...
    
    @property
    def path(self) -> str:
        """Full path from root"""
        ...
    
    @property
    def node_type(self) -> NodeType:
        """BRANCH or LEAF"""
        ...
    
    @property
    def metadata(self) -> NodeMetadata:
        """Node metadata"""
        ...
    
    def children(self) -> Iterator['TreeNode']:
        """Get child nodes"""
        ...
    
    def parent(self) -> Optional['TreeNode']:
        """Get parent node"""
        ...
    
    def value(self) -> Any:
        """Get value for leaf nodes"""
        ...


class BaseTreeNode(ABC):
    """Base implementation of TreeNode"""
    
    def __init__(self, name: str, path: str, node_type: NodeType, 
                 metadata: Optional[NodeMetadata] = None):
        self._name = name
        self._path = path
        self._node_type = node_type
        self._metadata = metadata or NodeMetadata()
        self._parent: Optional['BaseTreeNode'] = None
        self._children: List['BaseTreeNode'] = []
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def path(self) -> str:
        return self._path
    
    @property
    def node_type(self) -> NodeType:
        return self._node_type
    
    @property
    def metadata(self) -> NodeMetadata:
        return self._metadata
    
    def children(self) -> Iterator['TreeNode']:
        return iter(self._children)
    
    def parent(self) -> Optional['TreeNode']:
        return self._parent
    
    def add_child(self, child: 'BaseTreeNode'):
        """Add child node"""
        child._parent = self
        self._children.append(child)
    
    @abstractmethod
    def value(self) -> Any:
        """Get value for leaf nodes"""
        pass


class TreeAdapter(ABC):
    """Base adapter for different data sources"""
    
    @abstractmethod
    async def build_tree(self, source: Any, **kwargs) -> TreeNode:
        """Build tree from data source"""
        pass
    
    @abstractmethod
    def supports(self, source: Any) -> bool:
        """Check if adapter supports this source type"""
        pass


class TreeNavigator:
    """Main navigator class"""
    
    def __init__(self):
        self._adapters: List[TreeAdapter] = []
        # Import NLP engine here to avoid circular imports
        from .nlp import NLPEngine
        self._nlp_engine = NLPEngine()
    
    def register_adapter(self, adapter: TreeAdapter):
        """Register a new adapter"""
        self._adapters.append(adapter)
    
    async def query(self, query_text: str, source: Any, **kwargs) -> List[TreeNode]:
        """Execute natural language query on data source"""
        # Find appropriate adapter
        adapter = self._find_adapter(source)
        if not adapter:
            raise ValueError(f"No adapter found for source: {type(source)}")
        
        # Build tree
        tree = await adapter.build_tree(source, **kwargs)
        
        # Parse query with NLP engine
        parsed_query = self._nlp_engine.parse_query(query_text)
        
        # Process query with parsed intent
        return self._process_query(parsed_query, tree)
    
    def _find_adapter(self, source: Any) -> Optional[TreeAdapter]:
        """Find adapter that supports the source"""
        for adapter in self._adapters:
            if adapter.supports(source):
                return adapter
        return None
    
    def _process_query(self, parsed_query, tree: TreeNode) -> List[TreeNode]:
        """Process natural language query using parsed intent"""
        from .nlp import IntentType, PredicateType
        
        results = []
        
        # If it's a FIND or LIST intent, search the tree
        if parsed_query.intent.type in [IntentType.FIND, IntentType.LIST]:
            results = self._search_tree(tree, parsed_query.intent.predicates)
        
        # If it's a TREE intent, return the root
        elif parsed_query.intent.type == IntentType.TREE:
            results = [tree]
        
        # If no predicates, return direct children
        elif not parsed_query.intent.predicates:
            results = list(tree.children())
        
        return results
    
    def _search_tree(self, node: TreeNode, predicates: List, results: List[TreeNode] = None) -> List[TreeNode]:
        """Recursively search tree for nodes matching predicates"""
        if results is None:
            results = []
        
        # Check if current node matches predicates
        if self._matches_predicates(node, predicates):
            results.append(node)
        
        # Recursively search children
        for child in node.children():
            self._search_tree(child, predicates, results)
        
        return results
    
    def _matches_predicates(self, node: TreeNode, predicates: List) -> bool:
        """Check if node matches all predicates"""
        from .nlp import PredicateType
        
        if not predicates:
            return True
        
        for predicate in predicates:
            if predicate.type == PredicateType.EXTENSION:
                # Check file extension
                if not node.name.endswith(predicate.value):
                    return False
            
            elif predicate.type == PredicateType.NAME:
                # Check name contains or equals
                if predicate.operator == "contains":
                    if predicate.value.lower() not in node.name.lower():
                        return False
                elif predicate.operator == "=":
                    if node.name != predicate.value:
                        return False
            
            elif predicate.type == PredicateType.SIZE:
                # Check file size
                if not node.metadata.size:
                    return False
                
                if predicate.operator == ">":
                    if node.metadata.size <= predicate.value:
                        return False
                elif predicate.operator == "<":
                    if node.metadata.size >= predicate.value:
                        return False
                elif predicate.operator == "=":
                    if node.metadata.size != predicate.value:
                        return False
                elif predicate.operator == "range":
                    # Check if size is within range
                    min_size, max_size = predicate.value
                    if not (min_size <= node.metadata.size <= max_size):
                        return False
            
            elif predicate.type == PredicateType.MODIFIED:
                # Check modification time
                if not node.metadata.modified:
                    return False
                
                # Convert days to seconds
                days_ago = time.time() - (predicate.value * 24 * 3600)
                if predicate.operator == "<":
                    if node.metadata.modified < days_ago:
                        return False
            
            elif predicate.type == PredicateType.TAG:
                # Check HTML tag
                if not node.metadata.extra or 'tag' not in node.metadata.extra:
                    return False
                if node.metadata.extra['tag'] != predicate.value:
                    return False
            
            elif predicate.type == PredicateType.CLASS:
                # Check HTML class
                if not node.metadata.extra or 'class' not in node.metadata.extra:
                    return False
                classes = node.metadata.extra['class']
                if isinstance(classes, list):
                    if predicate.value not in classes:
                        return False
                elif isinstance(classes, str):
                    if predicate.value not in classes.split():
                        return False
            
            elif predicate.type == PredicateType.ID:
                # Check HTML ID
                if not node.metadata.extra or 'id' not in node.metadata.extra:
                    return False
                if node.metadata.extra['id'] != predicate.value:
                    return False
            
            elif predicate.type == PredicateType.ATTRIBUTE:
                # Check HTML attribute
                if not node.metadata.extra or 'attributes' not in node.metadata.extra:
                    return False
                
                # Parse attribute value (format: "name=value")
                if '=' in predicate.value:
                    attr_name, attr_value = predicate.value.split('=', 1)
                    attrs = node.metadata.extra['attributes']
                    if attr_name not in attrs or attrs[attr_name] != attr_value:
                        return False
        
        return True
