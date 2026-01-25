"""Adapters package for NLP3Tree"""

from .filesystem import FilesystemAdapter, FilesystemNode
from .json_adapter import JsonAdapter, JsonNode, YamlAdapter
from .html import HTMLAdapter, HTMLTreeNode
from .api.rest import RESTAdapter, RESTTreeNode

__all__ = [
    "FilesystemAdapter", "FilesystemNode", 
    "JsonAdapter", "JsonNode", "YamlAdapter", 
    "HTMLAdapter", "HTMLTreeNode",
    "RESTAdapter", "RESTTreeNode"
]
