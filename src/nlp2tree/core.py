"""Core NLP2Tree Components"""

from enum import Enum
from typing import Protocol, Iterator, Optional, Any, Dict, List
from abc import ABC, abstractmethod
from dataclasses import dataclass
import asyncio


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
        
        # Process query (placeholder for NLP engine)
        return self._process_query(query_text, tree)
    
    def _find_adapter(self, source: Any) -> Optional[TreeAdapter]:
        """Find adapter that supports the source"""
        for adapter in self._adapters:
            if adapter.supports(source):
                return adapter
        return None
    
    def _process_query(self, query_text: str, tree: TreeNode) -> List[TreeNode]:
        """Process natural language query (placeholder)"""
        # TODO: Integrate with NLP engine
        return [tree]
