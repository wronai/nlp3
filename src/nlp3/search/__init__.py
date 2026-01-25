"""
NLP3 Optimized Search Engine

Fast code search with indexing, caching, and semantic search.
Implements multi-layer search architecture for large repositories.
"""

__version__ = "0.1.0"
__author__ = "WronAI"

from .core import OptimizedSearchEngine, SearchResult
from .indexing import InvertedIndex, VectorIndex
from .parsing import IncrementalParser
from .cache import ASTCache, QueryCache

__all__ = [
    "OptimizedSearchEngine",
    "SearchResult", 
    "InvertedIndex",
    "VectorIndex",
    "IncrementalParser",
    "ASTCache",
    "QueryCache"
]
