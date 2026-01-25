# Data API Tester - Examples

Comprehensive examples demonstrating various data source testing scenarios.

## 📁 Directory Structure

```
examples/
├── rest/                    # REST API examples
│   └── basic_rest.py        # GET, POST, PUT, DELETE, pagination, errors
│
├── graphql/                 # GraphQL API examples
│   └── basic_graphql.py     # Queries, mutations, variables, nested data
│
├── websocket/               # WebSocket examples
│   └── basic_websocket.py   # Echo, pub/sub, broadcast, chat simulation
│
├── file/                    # File-based data examples
│   └── basic_file.py        # JSON, YAML, XML, validation
│
├── tree/                    # Tree navigation examples
│   └── tree_navigation.py   # Building, searching, OpenAPI navigation
│
├── validation/              # Validation examples
│   └── validation_examples.py # Schema, custom validators, patterns
│
└── combined/                # Advanced combined examples
    └── advanced_examples.py # Multi-source, CI/CD, performance
```

## 🚀 Quick Start

```bash
# Make sure services are running
docker-compose up -d

# Run REST examples
python examples/rest/basic_rest.py

# Run GraphQL examples
python examples/graphql/basic_graphql.py

# Run WebSocket examples
python examples/websocket/basic_websocket.py

# Run file examples (no services needed)
python examples/file/basic_file.py

# Run tree examples (no services needed)
python examples/tree/tree_navigation.py

# Run validation examples (no services needed)
python examples/validation/validation_examples.py

# Run combined examples
python examples/combined/advanced_examples.py
```

## 📖 Examples by Category

### REST API (`rest/basic_rest.py`)

| Example | Description |
|---------|-------------|
| Basic GET | Simple GET request with validation |
| Query Parameters | Filtering with query params |
| Single Resource | GET by ID |
| POST Create | Create new resource |
| PUT Update | Update existing resource |
| DELETE | Delete resource |
| Error Handling | 404, 400 errors |
| Auth Headers | Authorization headers |
| Pagination | Paginated responses |
| Products API | Multiple filters |

### GraphQL API (`graphql/basic_graphql.py`)

| Example | Description |
|---------|-------------|
| Basic Query | Simple query |
| Query Variables | Parameterized queries |
| Nested Query | Relationships |
| Filtering | Filter by enum |
| Create Mutation | Create records |
| Update Mutation | Update records |
| Stats Query | Aggregations |
| Error Handling | Invalid queries |
| Complex Query | Multiple operations |

### WebSocket (`websocket/basic_websocket.py`)

| Example | Description |
|---------|-------------|
| Echo | Basic echo test |
| Ping/Pong | Heartbeat |
| Server Status | Get server info |
| Subscribe | Subscribe to channel |
| Publish | Publish to channel |
| Broadcast | Broadcast to all |
| Error Handling | Unknown actions |
| Multiple Messages | Sequential messages |
| Chat Simulation | Real-time chat |

### File-Based (`file/basic_file.py`)

| Example | Description |
|---------|-------------|
| JSON Basic | Parse and validate JSON |
| YAML Config | Configuration files |
| XML File | XML parsing |
| Nested JSON | Deep structures |
| API Response | Response simulation |
| File Not Found | Error handling |
| Custom Validation | Custom validators |
| Schema Comparison | JSON Schema |
| Batch Processing | Multiple files |
| Data Pipeline | Transform data |

### Tree Navigation (`tree/tree_navigation.py`)

| Example | Description |
|---------|-------------|
| Build Tree | From JSON data |
| Navigate | Find by name/type/value |
| Search | Pattern search |
| Leaves & Branches | Tree structure |
| Metadata Search | By metadata |
| API Adapter | Multiple responses |
| OpenAPI Navigation | API spec navigation |
| Export | To dictionary |
| Custom Tree | Manual building |
| Complex Query | Advanced queries |

### Validation (`validation/validation_examples.py`)

| Example | Description |
|---------|-------------|
| Basic Validators | Email, URL, UUID |
| DateTime | ISO format validation |
| Phone | Phone number patterns |
| Numeric | Positive, range |
| Enum | Allowed values |
| Pattern Matching | Regex patterns |
| Length | Min/max length |
| Composite | Multiple validators |
| JSON Schema | Schema validation |
| Custom Schema | Define schemas |
| Pipeline | Full validation flow |

### Combined/Advanced (`combined/advanced_examples.py`)

| Example | Description |
|---------|-------------|
| Multi-Source | Compare REST vs GraphQL |
| Full Test Suite | Complete test run |
| Performance | Load testing |
| Data Pipeline | ETL pattern |
| CI/CD Pattern | Integration pattern |
| Contract Testing | API contracts |
| Data Sync | Verify sync |
| Health Dashboard | Service health |

## 🔧 Running with Docker

```bash
# Start all mock services
docker-compose up -d

# Run examples inside container
docker-compose run api-tester python examples/rest/basic_rest.py

# Run all examples
docker-compose run api-tester bash -c "
    python examples/rest/basic_rest.py &&
    python examples/graphql/basic_graphql.py &&
    python examples/websocket/basic_websocket.py
"
```

## 📝 Creating Your Own Examples

```python
#!/usr/bin/env python3
import asyncio
from src.api_tester import (
    APITester,
    APIType,
    APIEndpoint,
    ValidationRule,
    RESTAdapter,
)

async def my_example():
    adapter = RESTAdapter("http://localhost:3000")
    
    endpoint = APIEndpoint(
        name="My Test",
        url="/api/endpoint",
        expected_status=200,
        validations=[
            ValidationRule(
                name="check_field",
                path="$.data.field",
                type_check="string"
            ),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    return result

if __name__ == "__main__":
    asyncio.run(my_example())
```

## 📚 Related Documentation

- [Main README](../README.md)
- [API Reference](../src/api_tester.py)
- [Tree Adapter](../src/tree_adapter.py)
- [Validators](../src/validators.py)
