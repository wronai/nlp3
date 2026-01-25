# NLP3 Optimized Search Engine

Fast code search with indexing, caching, and semantic search for large repositories.

## Features

🔥 **Multi-layer Search Architecture**
- **Layer 1**: Inverted index for fast syntactic search (Whoosh-like)
- **Layer 2**: Vector index for semantic search (FAISS-like)
- **Layer 3**: Hybrid search combining both approaches

⚡ **Performance Optimizations**
- **Incremental parsing**: Only reparse changed files (tree-sitter)
- **AST caching**: Cache parsed ASTs with TTL
- **Query caching**: Cache search results with LRU eviction
- **Multi-language support**: Python, JavaScript, TypeScript, Go, Java, and more

🎯 **Search Capabilities**
- Syntactic search with token matching
- Semantic search with embeddings
- Filtering by node type, language, file patterns
- Fuzzy matching and relevance scoring

## Quick Start

### Installation

```bash
# Install dependencies
pip install tree-sitter sentence-transformers

# Optional: Install language parsers
pip install tree-sitter-python tree-sitter-javascript tree-sitter-typescript
```

### Basic Usage

```bash
# Index a repository
nlp3-search index /path/to/your/repo

# Search for functions
nlp3-search search "validate input" --type function --limit 10

# Semantic search
nlp3-search search "authentication logic" --semantic

# Update index for changed files
nlp3-search update /path/to/your/repo

# Show statistics
nlp3-search stats /path/to/your/repo
```

### Python API

```python
from nlp3.search import OptimizedSearchEngine, SearchQuery, SearchType

# Initialize search engine
engine = OptimizedSearchEngine("/path/to/repo")

# Index repository
stats = engine.index_repository()
print(f"Indexed {stats['total_nodes']} nodes")

# Search
query = SearchQuery(
    text="validate user input",
    search_type=SearchType.HYBRID,
    node_types=["function"],
    limit=10
)

results = engine.search(query)
for result in results:
    print(f"{result.score:.3f} - {result.node.display_name}")
    print(f"  {result.node.file_path}:{result.node.range.start.line}")
```

## Architecture

### Search Layers

1. **Inverted Index** (Syntactic Search)
   - Token-based indexing
   - O(1) token lookup
   - CamelCase/snake_case splitting
   - Identifier extraction

2. **Vector Index** (Semantic Search)
   - Sentence transformer embeddings
   - Cosine similarity search
   - Fallback dummy embeddings

3. **Hybrid Search**
   - Combines syntactic (60%) + semantic (40%)
   - Re-ranking with combined scores
   - Explanation generation

### Caching Strategy

- **AST Cache**: File hash → parsed nodes (24h TTL)
- **Query Cache**: Query hash → search results (30min TTL)
- **LRU eviction** for query cache
- **Automatic cleanup** of expired entries

### Incremental Parsing

- **File tracking**: Hash + modification time
- **Tree-sitter**: Multi-language AST parsing
- **Fallback parsers**: Regex-based when tree-sitter unavailable
- **Change detection**: Git diff + mtime comparison

## Performance

Expected performance improvements:

| Repository Size | Without Index | With Index |
|---------------|---------------|------------|
| 1k files      | 10-30s        | 0.1-0.5s   |
| 10k files     | 60-180s       | 0.3-1s     |
| 100k files    | 5-20min       | 1-2s       |

## Configuration

### Environment Variables

```bash
# Cache TTL settings
NLP3_AST_CACHE_TTL_HOURS=24
NLP3_QUERY_CACHE_TTL_MINUTES=30
NLP3_MAX_CACHE_ENTRIES=1000

# Index settings
NLP3_INDEX_DIR=.nlp3_index
NLP3_EMBEDDING_MODEL=all-MiniLM-L6-v2
```

### Advanced Usage

```python
from nlp3.search import OptimizedSearchEngine, SearchQuery, SearchType

# Create engine with custom index directory
engine = OptimizedSearchEngine(
    repository_path="/path/to/repo",
    index_dir="/custom/index/dir"
)

# Force complete reindexing
stats = engine.index_repository(force_reindex=True)

# Complex search with filters
query = SearchQuery(
    text="authentication",
    search_type=SearchType.HYBRID,
    node_types=["function", "method"],
    languages=["python", "javascript"],
    file_patterns=["*/auth/*", "*/security/*"],
    limit=20,
    min_score=0.3
)

results = engine.search(query)

# Update only changed files
update_stats = engine.update_index()
print(f"Updated {update_stats['updated_files']} files")

# Get detailed statistics
stats = engine.get_statistics()
print(f"Cache hit rate: {stats['performance']['cache_hit_rate']:.2%}")
```

## CLI Reference

### Commands

```bash
# Index repository
nlp3-search index <repository> [--force] [--index-dir DIR]

# Search
nlp3-search search <query> [repository] [options]
  --type {syntactic,semantic,hybrid}
  --node-types TYPES...
  --languages LANGS...
  --file-patterns PATTERNS...
  --limit NUM
  --min-score FLOAT
  --json
  --explain

# Update index
nlp3-search update <repository> [--index-dir DIR]

# Statistics
nlp3-search stats <repository> [--json]

# Cleanup cache
nlp3-search cleanup <repository>
```

### Examples

```bash
# Find all validation functions
nlp3-search search "validate" --type function --explain

# Semantic search for authentication code
nlp3-search search "user authentication" --semantic --limit 5

# Search only Python files
nlp3-search search "database connection" --languages python --file-patterns "*.py"

# JSON output for scripting
nlp3-search search "api endpoint" --json --limit 100
```

## Development

### Project Structure

```
src/nlp3/search/
├── __init__.py          # Package exports
├── core.py              # Main search engine
├── indexing.py          # Inverted + vector indices
├── parsing.py           # Incremental parsing
├── cache.py             # AST + query caching
└── cli.py               # Command line interface
```

### Adding New Languages

1. Add language mapping in `parsing.py`
2. Install tree-sitter language package
3. Add type mappings in `_map_tree_sitter_type()`
4. Add fallback parser if needed

### Extending Search

1. Add new search types to `SearchType` enum
2. Implement search method in `OptimizedSearchEngine`
3. Update hybrid search merging logic

## Troubleshooting

### Common Issues

1. **Tree-sitter not installed**: Falls back to regex parsing
2. **Sentence-transformers missing**: Uses dummy embeddings
3. **Large repositories**: Increase cache TTL or memory limits
4. **Slow first search**: Index building takes time

### Debug Mode

```python
import logging
logging.basicConfig(level=logging.DEBUG)

engine = OptimizedSearchEngine("/path/to/repo")
stats = engine.index_repository()  # Will show detailed logs
```

### Performance Tuning

```python
# For very large repositories
engine = OptimizedSearchEngine("/path/to/large/repo")

# Increase cache limits
engine.query_cache.max_entries = 5000
engine.ast_cache.ttl = timedelta(hours=48)

# Use only syntactic search for faster results
query = SearchQuery(text="function", search_type=SearchType.SYNTACTIC)
```

## License

MIT License - see LICENSE file for details.
