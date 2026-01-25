"""
Data API Tester - Universal API Testing & Validation Framework

Supports: REST, GraphQL, JSON-RPC, SOAP/XML, WebSocket, File-based APIs
"""

from __future__ import annotations

import asyncio
import json
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Union, Callable
from urllib.parse import urljoin

import httpx
from pydantic import BaseModel, Field, validator
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()


# =============================================================================
# Enums & Types
# =============================================================================

class APIType(str, Enum):
    REST = "rest"
    GRAPHQL = "graphql"
    JSONRPC = "jsonrpc"
    SOAP = "soap"
    WEBSOCKET = "websocket"
    FILE = "file"
    GRPC = "grpc"


class ValidationStatus(str, Enum):
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"
    ERROR = "error"
    WARNING = "warning"


class HTTPMethod(str, Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"


# =============================================================================
# Data Models
# =============================================================================

class ValidationRule(BaseModel):
    """Single validation rule"""
    name: str
    path: str  # JSONPath or XPath
    expected: Any = None
    type_check: Optional[str] = None  # "string", "int", "array", etc.
    min_length: Optional[int] = None
    max_length: Optional[int] = None
    pattern: Optional[str] = None
    required: bool = True
    custom_validator: Optional[str] = None  # Name of custom validator function


class APIEndpoint(BaseModel):
    """API endpoint configuration"""
    name: str
    url: str
    method: HTTPMethod = HTTPMethod.GET
    headers: Dict[str, str] = Field(default_factory=dict)
    params: Dict[str, Any] = Field(default_factory=dict)
    body: Optional[Dict[str, Any]] = None
    timeout: float = 30.0
    expected_status: int = 200
    validations: List[ValidationRule] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)


class TestResult(BaseModel):
    """Result of a single test"""
    endpoint_name: str
    api_type: APIType
    url: str
    status: ValidationStatus
    http_status: Optional[int] = None
    response_time_ms: float
    validations: List[Dict[str, Any]] = Field(default_factory=list)
    error_message: Optional[str] = None
    response_body: Optional[Any] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}


class TestSuiteResult(BaseModel):
    """Aggregated results for test suite"""
    suite_name: str
    total_tests: int
    passed: int
    failed: int
    skipped: int
    errors: int
    total_time_ms: float
    results: List[TestResult] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    @property
    def success_rate(self) -> float:
        if self.total_tests == 0:
            return 0.0
        return (self.passed / self.total_tests) * 100


# =============================================================================
# Validators
# =============================================================================

class ResponseValidator:
    """Validates API responses against rules"""

    def __init__(self):
        self._custom_validators: Dict[str, Callable] = {}

    def register_validator(self, name: str, func: Callable) -> None:
        """Register a custom validator function"""
        self._custom_validators[name] = func

    def validate(
        self,
        data: Any,
        rules: List[ValidationRule]
    ) -> List[Dict[str, Any]]:
        """Validate data against rules"""
        results = []

        for rule in rules:
            result = self._validate_rule(data, rule)
            results.append(result)

        return results

    def _validate_rule(self, data: Any, rule: ValidationRule) -> Dict[str, Any]:
        """Validate single rule"""
        result = {
            "rule": rule.name,
            "path": rule.path,
            "status": ValidationStatus.PASSED.value,
            "message": "OK"
        }

        try:
            # Extract value using path
            value = self._extract_value(data, rule.path)

            # Check required
            if value is None:
                if rule.required:
                    result["status"] = ValidationStatus.FAILED.value
                    result["message"] = f"Required field missing: {rule.path}"
                else:
                    result["status"] = ValidationStatus.SKIPPED.value
                    result["message"] = "Optional field not present"
                return result

            # Type check
            if rule.type_check:
                if not self._check_type(value, rule.type_check):
                    result["status"] = ValidationStatus.FAILED.value
                    result["message"] = f"Type mismatch: expected {rule.type_check}, got {type(value).__name__}"
                    return result

            # Expected value
            if rule.expected is not None:
                if value != rule.expected:
                    result["status"] = ValidationStatus.FAILED.value
                    result["message"] = f"Value mismatch: expected {rule.expected}, got {value}"
                    return result

            # Length checks
            if rule.min_length is not None:
                if len(value) < rule.min_length:
                    result["status"] = ValidationStatus.FAILED.value
                    result["message"] = f"Length {len(value)} below minimum {rule.min_length}"
                    return result

            if rule.max_length is not None:
                if len(value) > rule.max_length:
                    result["status"] = ValidationStatus.FAILED.value
                    result["message"] = f"Length {len(value)} exceeds maximum {rule.max_length}"
                    return result

            # Pattern check
            if rule.pattern:
                import re
                if not re.match(rule.pattern, str(value)):
                    result["status"] = ValidationStatus.FAILED.value
                    result["message"] = f"Value does not match pattern: {rule.pattern}"
                    return result

            # Custom validator
            if rule.custom_validator:
                if rule.custom_validator in self._custom_validators:
                    is_valid, msg = self._custom_validators[rule.custom_validator](value)
                    if not is_valid:
                        result["status"] = ValidationStatus.FAILED.value
                        result["message"] = msg
                        return result
                else:
                    result["status"] = ValidationStatus.WARNING.value
                    result["message"] = f"Custom validator not found: {rule.custom_validator}"

            result["actual_value"] = value

        except Exception as e:
            result["status"] = ValidationStatus.ERROR.value
            result["message"] = f"Validation error: {str(e)}"

        return result

    def _extract_value(self, data: Any, path: str) -> Any:
        """Extract value from data using dot notation or JSONPath"""
        if path == "$" or path == ".":
            return data

        # Simple dot notation
        parts = path.replace("$.", "").split(".")
        current = data

        for part in parts:
            # Handle array indexing
            if "[" in part:
                key, idx = part.rstrip("]").split("[")
                if key:
                    current = current[key]
                current = current[int(idx)]
            else:
                if isinstance(current, dict):
                    current = current.get(part)
                elif isinstance(current, list) and part.isdigit():
                    current = current[int(part)]
                else:
                    return None

            if current is None:
                return None

        return current

    def _check_type(self, value: Any, type_name: str) -> bool:
        """Check value type"""
        type_map = {
            "string": str,
            "str": str,
            "int": int,
            "integer": int,
            "float": float,
            "number": (int, float),
            "bool": bool,
            "boolean": bool,
            "array": list,
            "list": list,
            "object": dict,
            "dict": dict,
            "null": type(None),
            "none": type(None),
        }

        expected_type = type_map.get(type_name.lower())
        if expected_type is None:
            return True  # Unknown type, skip check

        return isinstance(value, expected_type)


# =============================================================================
# API Adapters
# =============================================================================

class BaseAPIAdapter(ABC):
    """Base class for API adapters"""

    def __init__(self, base_url: str, timeout: float = 30.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.validator = ResponseValidator()

    @abstractmethod
    async def execute(self, endpoint: APIEndpoint) -> TestResult:
        """Execute API call and return result"""
        pass


class RESTAdapter(BaseAPIAdapter):
    """REST API adapter"""

    async def execute(self, endpoint: APIEndpoint) -> TestResult:
        start_time = time.perf_counter()

        try:
            async with httpx.AsyncClient(timeout=endpoint.timeout) as client:
                url = urljoin(self.base_url + "/", endpoint.url.lstrip("/"))

                response = await client.request(
                    method=endpoint.method.value,
                    url=url,
                    headers=endpoint.headers,
                    params=endpoint.params,
                    json=endpoint.body if endpoint.body else None,
                )

                elapsed_ms = (time.perf_counter() - start_time) * 1000

                # Parse response
                try:
                    response_data = response.json()
                except:
                    response_data = response.text

                # Validate status code
                status = ValidationStatus.PASSED
                error_msg = None

                if response.status_code != endpoint.expected_status:
                    status = ValidationStatus.FAILED
                    error_msg = f"Expected status {endpoint.expected_status}, got {response.status_code}"

                # Run validations
                validations = []
                if status == ValidationStatus.PASSED and endpoint.validations:
                    validations = self.validator.validate(response_data, endpoint.validations)

                    # Check if any validation failed
                    for v in validations:
                        if v["status"] == ValidationStatus.FAILED.value:
                            status = ValidationStatus.FAILED
                            break
                        elif v["status"] == ValidationStatus.ERROR.value:
                            status = ValidationStatus.ERROR
                            break

                return TestResult(
                    endpoint_name=endpoint.name,
                    api_type=APIType.REST,
                    url=url,
                    status=status,
                    http_status=response.status_code,
                    response_time_ms=elapsed_ms,
                    validations=validations,
                    error_message=error_msg,
                    response_body=response_data,
                )

        except httpx.TimeoutException:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return TestResult(
                endpoint_name=endpoint.name,
                api_type=APIType.REST,
                url=endpoint.url,
                status=ValidationStatus.ERROR,
                response_time_ms=elapsed_ms,
                error_message="Request timeout",
            )

        except Exception as e:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return TestResult(
                endpoint_name=endpoint.name,
                api_type=APIType.REST,
                url=endpoint.url,
                status=ValidationStatus.ERROR,
                response_time_ms=elapsed_ms,
                error_message=str(e),
            )


class GraphQLAdapter(BaseAPIAdapter):
    """GraphQL API adapter"""

    async def execute(self, endpoint: APIEndpoint) -> TestResult:
        start_time = time.perf_counter()

        try:
            async with httpx.AsyncClient(timeout=endpoint.timeout) as client:
                # GraphQL always uses POST
                response = await client.post(
                    self.base_url,
                    headers={
                        "Content-Type": "application/json",
                        **endpoint.headers
                    },
                    json={
                        "query": endpoint.body.get("query", ""),
                        "variables": endpoint.body.get("variables", {}),
                    } if endpoint.body else {},
                )

                elapsed_ms = (time.perf_counter() - start_time) * 1000
                response_data = response.json()

                # Check for GraphQL errors
                status = ValidationStatus.PASSED
                error_msg = None

                if "errors" in response_data:
                    status = ValidationStatus.FAILED
                    error_msg = "; ".join(e.get("message", "") for e in response_data["errors"])

                # Run validations on data
                validations = []
                if status == ValidationStatus.PASSED and endpoint.validations:
                    data = response_data.get("data", {})
                    validations = self.validator.validate(data, endpoint.validations)

                    for v in validations:
                        if v["status"] == ValidationStatus.FAILED.value:
                            status = ValidationStatus.FAILED
                            break

                return TestResult(
                    endpoint_name=endpoint.name,
                    api_type=APIType.GRAPHQL,
                    url=self.base_url,
                    status=status,
                    http_status=response.status_code,
                    response_time_ms=elapsed_ms,
                    validations=validations,
                    error_message=error_msg,
                    response_body=response_data,
                )

        except Exception as e:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return TestResult(
                endpoint_name=endpoint.name,
                api_type=APIType.GRAPHQL,
                url=self.base_url,
                status=ValidationStatus.ERROR,
                response_time_ms=elapsed_ms,
                error_message=str(e),
            )


class WebSocketAdapter(BaseAPIAdapter):
    """WebSocket API adapter"""

    async def execute(self, endpoint: APIEndpoint) -> TestResult:
        import websockets

        start_time = time.perf_counter()

        try:
            async with websockets.connect(
                self.base_url,
                extra_headers=endpoint.headers,
            ) as ws:
                # Send message if body provided
                if endpoint.body:
                    await ws.send(json.dumps(endpoint.body))

                # Wait for response
                response = await asyncio.wait_for(
                    ws.recv(),
                    timeout=endpoint.timeout
                )

                elapsed_ms = (time.perf_counter() - start_time) * 1000

                try:
                    response_data = json.loads(response)
                except:
                    response_data = response

                # Run validations
                status = ValidationStatus.PASSED
                validations = []

                if endpoint.validations:
                    validations = self.validator.validate(response_data, endpoint.validations)

                    for v in validations:
                        if v["status"] == ValidationStatus.FAILED.value:
                            status = ValidationStatus.FAILED
                            break

                return TestResult(
                    endpoint_name=endpoint.name,
                    api_type=APIType.WEBSOCKET,
                    url=self.base_url,
                    status=status,
                    response_time_ms=elapsed_ms,
                    validations=validations,
                    response_body=response_data,
                )

        except Exception as e:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return TestResult(
                endpoint_name=endpoint.name,
                api_type=APIType.WEBSOCKET,
                url=self.base_url,
                status=ValidationStatus.ERROR,
                response_time_ms=elapsed_ms,
                error_message=str(e),
            )


class FileAdapter(BaseAPIAdapter):
    """File-based data adapter (JSON, YAML, XML)"""

    async def execute(self, endpoint: APIEndpoint) -> TestResult:
        import yaml

        start_time = time.perf_counter()

        try:
            file_path = Path(self.base_url) / endpoint.url

            if not file_path.exists():
                return TestResult(
                    endpoint_name=endpoint.name,
                    api_type=APIType.FILE,
                    url=str(file_path),
                    status=ValidationStatus.ERROR,
                    response_time_ms=0,
                    error_message=f"File not found: {file_path}",
                )

            content = file_path.read_text()
            elapsed_ms = (time.perf_counter() - start_time) * 1000

            # Parse based on extension
            ext = file_path.suffix.lower()
            if ext == ".json":
                data = json.loads(content)
            elif ext in (".yml", ".yaml"):
                data = yaml.safe_load(content)
            elif ext == ".xml":
                import xmltodict
                data = xmltodict.parse(content)
            else:
                data = content

            # Run validations
            status = ValidationStatus.PASSED
            validations = []

            if endpoint.validations:
                validations = self.validator.validate(data, endpoint.validations)

                for v in validations:
                    if v["status"] == ValidationStatus.FAILED.value:
                        status = ValidationStatus.FAILED
                        break

            return TestResult(
                endpoint_name=endpoint.name,
                api_type=APIType.FILE,
                url=str(file_path),
                status=status,
                response_time_ms=elapsed_ms,
                validations=validations,
                response_body=data,
            )

        except Exception as e:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return TestResult(
                endpoint_name=endpoint.name,
                api_type=APIType.FILE,
                url=endpoint.url,
                status=ValidationStatus.ERROR,
                response_time_ms=elapsed_ms,
                error_message=str(e),
            )


# =============================================================================
# Main API Tester
# =============================================================================

class APITester:
    """Main API Tester orchestrator"""

    def __init__(self, config_path: Optional[Path] = None):
        self.adapters: Dict[APIType, BaseAPIAdapter] = {}
        self.endpoints: List[APIEndpoint] = []
        self.results: List[TestResult] = []

        if config_path:
            self.load_config(config_path)

    def register_adapter(self, api_type: APIType, adapter: BaseAPIAdapter) -> None:
        """Register an API adapter"""
        self.adapters[api_type] = adapter

    def add_endpoint(self, endpoint: APIEndpoint, api_type: APIType = APIType.REST) -> None:
        """Add endpoint to test"""
        endpoint._api_type = api_type
        self.endpoints.append(endpoint)

    def load_config(self, config_path: Path) -> None:
        """Load test configuration from file"""
        import yaml

        config = yaml.safe_load(config_path.read_text())

        # Setup adapters
        for api_config in config.get("apis", []):
            api_type = APIType(api_config["type"])
            base_url = api_config["base_url"]

            adapter = self._create_adapter(api_type, base_url)
            self.register_adapter(api_type, adapter)

            # Add endpoints
            for ep_config in api_config.get("endpoints", []):
                endpoint = APIEndpoint(**ep_config)
                endpoint._api_type = api_type
                self.endpoints.append(endpoint)

    def _create_adapter(self, api_type: APIType, base_url: str) -> BaseAPIAdapter:
        """Create appropriate adapter for API type"""
        adapter_map = {
            APIType.REST: RESTAdapter,
            APIType.GRAPHQL: GraphQLAdapter,
            APIType.WEBSOCKET: WebSocketAdapter,
            APIType.FILE: FileAdapter,
        }

        adapter_class = adapter_map.get(api_type, RESTAdapter)
        return adapter_class(base_url)

    async def run_tests(
        self,
        tags: Optional[List[str]] = None,
        parallel: bool = True
    ) -> TestSuiteResult:
        """Run all configured tests"""
        start_time = time.perf_counter()

        # Filter by tags if specified
        endpoints = self.endpoints
        if tags:
            endpoints = [e for e in endpoints if any(t in e.tags for t in tags)]

        console.print(f"\n[bold blue]Running {len(endpoints)} tests...[/bold blue]\n")

        if parallel:
            # Run tests in parallel
            tasks = [self._run_single_test(ep) for ep in endpoints]
            self.results = await asyncio.gather(*tasks)
        else:
            # Run sequentially
            self.results = []
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                task = progress.add_task("Testing...", total=len(endpoints))
                for endpoint in endpoints:
                    result = await self._run_single_test(endpoint)
                    self.results.append(result)
                    progress.advance(task)

        total_time = (time.perf_counter() - start_time) * 1000

        # Aggregate results
        return TestSuiteResult(
            suite_name="API Test Suite",
            total_tests=len(self.results),
            passed=sum(1 for r in self.results if r.status == ValidationStatus.PASSED),
            failed=sum(1 for r in self.results if r.status == ValidationStatus.FAILED),
            skipped=sum(1 for r in self.results if r.status == ValidationStatus.SKIPPED),
            errors=sum(1 for r in self.results if r.status == ValidationStatus.ERROR),
            total_time_ms=total_time,
            results=self.results,
        )

    async def _run_single_test(self, endpoint: APIEndpoint) -> TestResult:
        """Run single endpoint test"""
        api_type = getattr(endpoint, '_api_type', APIType.REST)
        adapter = self.adapters.get(api_type)

        if not adapter:
            return TestResult(
                endpoint_name=endpoint.name,
                api_type=api_type,
                url=endpoint.url,
                status=ValidationStatus.ERROR,
                response_time_ms=0,
                error_message=f"No adapter registered for {api_type}",
            )

        return await adapter.execute(endpoint)

    def print_results(self, suite_result: TestSuiteResult) -> None:
        """Print test results in a nice table"""
        table = Table(title="Test Results", show_header=True, header_style="bold magenta")
        table.add_column("Endpoint", style="cyan")
        table.add_column("Type", style="blue")
        table.add_column("Status", justify="center")
        table.add_column("HTTP", justify="center")
        table.add_column("Time (ms)", justify="right")
        table.add_column("Message")

        status_styles = {
            ValidationStatus.PASSED: "[green]✓ PASSED[/green]",
            ValidationStatus.FAILED: "[red]✗ FAILED[/red]",
            ValidationStatus.SKIPPED: "[yellow]⊘ SKIPPED[/yellow]",
            ValidationStatus.ERROR: "[red bold]⚠ ERROR[/red bold]",
        }

        for result in suite_result.results:
            table.add_row(
                result.endpoint_name,
                result.api_type.value,
                status_styles.get(result.status, str(result.status)),
                str(result.http_status or "-"),
                f"{result.response_time_ms:.1f}",
                result.error_message or "OK",
            )

        console.print(table)

        # Summary
        console.print(f"\n[bold]Summary:[/bold]")
        console.print(f"  Total: {suite_result.total_tests}")
        console.print(f"  [green]Passed: {suite_result.passed}[/green]")
        console.print(f"  [red]Failed: {suite_result.failed}[/red]")
        console.print(f"  [yellow]Skipped: {suite_result.skipped}[/yellow]")
        console.print(f"  [red]Errors: {suite_result.errors}[/red]")
        console.print(f"  Success Rate: {suite_result.success_rate:.1f}%")
        console.print(f"  Total Time: {suite_result.total_time_ms:.1f}ms")

    def export_results(
        self,
        suite_result: TestSuiteResult,
        output_path: Path,
        format: str = "json"
    ) -> None:
        """Export results to file"""
        output_path.parent.mkdir(parents=True, exist_ok=True)

        if format == "json":
            output_path.write_text(suite_result.json(indent=2))
        elif format == "html":
            self._export_html(suite_result, output_path)
        else:
            raise ValueError(f"Unknown format: {format}")

        console.print(f"\n[green]Results exported to: {output_path}[/green]")

    def _export_html(self, suite_result: TestSuiteResult, output_path: Path) -> None:
        """Export results as HTML report"""
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>API Test Results - {suite_result.timestamp.isoformat()}</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 20px; }}
        .summary {{ background: #f5f5f5; padding: 20px; border-radius: 8px; margin-bottom: 20px; }}
        .passed {{ color: #22c55e; }}
        .failed {{ color: #ef4444; }}
        .error {{ color: #f97316; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background: #1f2937; color: white; }}
        tr:hover {{ background: #f5f5f5; }}
    </style>
</head>
<body>
    <h1>API Test Results</h1>
    <div class="summary">
        <h2>Summary</h2>
        <p>Total: {suite_result.total_tests} | 
           <span class="passed">Passed: {suite_result.passed}</span> | 
           <span class="failed">Failed: {suite_result.failed}</span> | 
           <span class="error">Errors: {suite_result.errors}</span></p>
        <p>Success Rate: {suite_result.success_rate:.1f}% | Time: {suite_result.total_time_ms:.1f}ms</p>
    </div>
    <table>
        <tr>
            <th>Endpoint</th>
            <th>Type</th>
            <th>Status</th>
            <th>HTTP</th>
            <th>Time</th>
            <th>Message</th>
        </tr>
        {"".join(self._result_to_row(r) for r in suite_result.results)}
    </table>
</body>
</html>"""
        output_path.write_text(html)

    def _result_to_row(self, result: TestResult) -> str:
        status_class = result.status.value
        return f"""<tr>
            <td>{result.endpoint_name}</td>
            <td>{result.api_type.value}</td>
            <td class="{status_class}">{result.status.value.upper()}</td>
            <td>{result.http_status or '-'}</td>
            <td>{result.response_time_ms:.1f}ms</td>
            <td>{result.error_message or 'OK'}</td>
        </tr>"""


# =============================================================================
# Quick Test Functions
# =============================================================================

async def quick_test_rest(url: str, expected_status: int = 200) -> TestResult:
    """Quick REST endpoint test"""
    adapter = RESTAdapter(url)
    endpoint = APIEndpoint(
        name="Quick Test",
        url="",
        expected_status=expected_status,
    )
    return await adapter.execute(endpoint)


async def quick_test_graphql(url: str, query: str) -> TestResult:
    """Quick GraphQL query test"""
    adapter = GraphQLAdapter(url)
    endpoint = APIEndpoint(
        name="Quick GraphQL Test",
        url="",
        body={"query": query},
    )
    return await adapter.execute(endpoint)


# =============================================================================
# CLI Entry Point
# =============================================================================

def main():
    """CLI entry point"""
    import typer

    app = typer.Typer(help="Data API Tester - Universal API Testing Framework")

    @app.command()
    def run(
        config: Path = typer.Option("config/test-config.yaml", help="Config file path"),
        tags: Optional[str] = typer.Option(None, help="Filter by tags (comma-separated)"),
        output: Optional[Path] = typer.Option(None, help="Output file path"),
        format: str = typer.Option("json", help="Output format: json, html"),
        parallel: bool = typer.Option(True, help="Run tests in parallel"),
    ):
        """Run API tests"""
        tester = APITester(config)

        tag_list = tags.split(",") if tags else None
        suite_result = asyncio.run(tester.run_tests(tags=tag_list, parallel=parallel))

        tester.print_results(suite_result)

        if output:
            tester.export_results(suite_result, output, format)

    @app.command()
    def quick(
        url: str = typer.Argument(..., help="URL to test"),
        api_type: str = typer.Option("rest", help="API type: rest, graphql"),
    ):
        """Quick single URL test"""
        if api_type == "rest":
            result = asyncio.run(quick_test_rest(url))
        elif api_type == "graphql":
            result = asyncio.run(quick_test_graphql(url, "{ __typename }"))
        else:
            console.print(f"[red]Unknown API type: {api_type}[/red]")
            return

        status_color = "green" if result.status == ValidationStatus.PASSED else "red"
        console.print(f"\n[{status_color}]{result.status.value.upper()}[/{status_color}]")
        console.print(f"URL: {result.url}")
        console.print(f"HTTP Status: {result.http_status}")
        console.print(f"Response Time: {result.response_time_ms:.1f}ms")
        if result.error_message:
            console.print(f"Error: {result.error_message}")

    @app.command()
    def validate(
        file: Path = typer.Argument(..., help="JSON/YAML file to validate"),
        schema: Path = typer.Argument(..., help="JSON Schema file"),
    ):
        """Validate file against JSON Schema"""
        import jsonschema
        import yaml

        # Load file
        content = file.read_text()
        if file.suffix in (".yml", ".yaml"):
            data = yaml.safe_load(content)
        else:
            data = json.loads(content)

        # Load schema
        schema_data = json.loads(schema.read_text())

        # Validate
        try:
            jsonschema.validate(data, schema_data)
            console.print("[green]✓ Validation passed[/green]")
        except jsonschema.ValidationError as e:
            console.print(f"[red]✗ Validation failed: {e.message}[/red]")
            console.print(f"  Path: {' -> '.join(str(p) for p in e.path)}")

    app()


if __name__ == "__main__":
    main()
