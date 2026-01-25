"""
Data API Tester - Universal API Testing & Validation Framework

Supports testing: REST, GraphQL, SOAP/XML, WebSocket, File-based APIs
"""

from .api_tester import (
    APITester,
    APIType,
    ValidationStatus,
    APIEndpoint,
    ValidationRule,
    TestResult,
    TestSuiteResult,
    RESTAdapter,
    GraphQLAdapter,
    WebSocketAdapter,
    FileAdapter,
    ResponseValidator,
    quick_test_rest,
    quick_test_graphql,
)

from .tree_adapter import (
    TreeNode,
    NodeType,
    TreeBuilder,
    TreeNavigator,
    APITreeAdapter,
)

from .validators import (
    SchemaValidator,
    CustomValidators,
    CompositeValidator,
    create_schema_validator,
    create_composite_validator,
    USER_SCHEMA,
    API_RESPONSE_SCHEMA,
    ERROR_RESPONSE_SCHEMA,
)

__version__ = "1.0.0"
__all__ = [
    # Core
    "APITester",
    "APIType",
    "ValidationStatus",
    "APIEndpoint",
    "ValidationRule",
    "TestResult",
    "TestSuiteResult",
    # Adapters
    "RESTAdapter",
    "GraphQLAdapter",
    "WebSocketAdapter",
    "FileAdapter",
    # Validators
    "ResponseValidator",
    "SchemaValidator",
    "CustomValidators",
    "CompositeValidator",
    "create_schema_validator",
    "create_composite_validator",
    # Tree
    "TreeNode",
    "NodeType",
    "TreeBuilder",
    "TreeNavigator",
    "APITreeAdapter",
    # Schemas
    "USER_SCHEMA",
    "API_RESPONSE_SCHEMA",
    "ERROR_RESPONSE_SCHEMA",
    # Quick tests
    "quick_test_rest",
    "quick_test_graphql",
]
