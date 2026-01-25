"""CLI Interface for NLP2Tree"""

import asyncio
import typer
from rich.console import Console
from rich.table import Table
from rich.tree import Tree as RichTree
from typing import Optional, Any
from pathlib import Path

from .core import TreeNavigator, TreeNode, NodeType
from .nlp import NLPEngine
from .adapters import FilesystemAdapter, JsonAdapter, YamlAdapter, HtmlAdapter


app = typer.Typer(help="NLP2Tree - Universal Tree Context Navigator")
console = Console()


class TreeRenderer:
    """Render tree structures using Rich"""
    
    @staticmethod
    def render_table(nodes: list[TreeNode], title: str = "Results"):
        """Render results as a table"""
        table = Table(title=title, show_header=True, header_style="bold magenta")
        table.add_column("Name", style="cyan", no_wrap=True)
        table.add_column("Type", style="green")
        table.add_column("Size", justify="right", style="blue")
        table.add_column("Modified", style="yellow")
        table.add_column("Path", style="dim")
        
        for node in nodes:
            size_str = ""
            if node.metadata.size:
                size = node.metadata.size
                if size < 1024:
                    size_str = f"{size}B"
                elif size < 1024**2:
                    size_str = f"{size/1024:.1f}KB"
                elif size < 1024**3:
                    size_str = f"{size/1024**2:.1f}MB"
                else:
                    size_str = f"{size/1024**3:.1f}GB"
            
            modified_str = ""
            if node.metadata.modified:
                import datetime
                modified_str = datetime.datetime.fromtimestamp(node.metadata.modified).strftime("%Y-%m-%d %H:%M")
            
            table.add_row(
                node.name,
                node.node_type.value,
                size_str,
                modified_str,
                node.path
            )
        
        console.print(table)
    
    @staticmethod
    def render_tree(root_node: TreeNode, title: str = "Tree Structure"):
        """Render tree structure"""
        tree = RichTree(f"[bold blue]{title}[/bold blue]")
        
        def add_node(parent, node: TreeNode):
            # Create label for this node
            label = f"[cyan]{node.name}[/cyan]"
            if node.node_type == NodeType.LEAF:
                label += f" [dim]({node.node_type.value})[/dim]"
            
            # Add metadata
            if node.metadata.size:
                size = node.metadata.size
                if size < 1024:
                    size_str = f"{size}B"
                elif size < 1024**2:
                    size_str = f"{size/1024:.1f}KB"
                else:
                    size_str = f"{size/1024**2:.1f}MB"
                label += f" [blue]{size_str}[/blue]"
            
            # Add to tree
            child = parent.add(label)
            
            # Add children
            for child_node in node.children():
                add_node(child, child_node)
        
        add_node(tree, root_node)
        console.print(tree)


def create_navigator() -> TreeNavigator:
    """Create and configure TreeNavigator with adapters"""
    navigator = TreeNavigator()
    # HTML adapter should be registered before filesystem for HTML files
    navigator.register_adapter(HtmlAdapter())
    navigator.register_adapter(JsonAdapter())
    navigator.register_adapter(YamlAdapter())
    navigator.register_adapter(FilesystemAdapter())  # Most generic, last
    return navigator


@app.command()
def query(
    query_text: str = typer.Argument(..., help="Natural language query"),
    source: str = typer.Argument(..., help="Data source (path, URL, etc.)"),
    format_output: str = typer.Option("table", "--format", "-f", help="Output format (table, tree, json)"),
    preload: bool = typer.Option(False, "--preload", help="Preload all children"),
):
    """Execute natural language query on data source"""
    async def run_query():
        navigator = create_navigator()
        nlp_engine = NLPEngine()
        
        try:
            # Parse query
            parsed_query = nlp_engine.parse_query(query_text)
            console.print(f"[dim]Parsed intent: {parsed_query.intent.type.value}[/dim]")
            
            # Determine source type
            # First try to parse as JSON, then check if it's a file path
            try:
                import json
                source_obj = json.loads(source)
            except (json.JSONDecodeError, TypeError):
                # Not valid JSON, check if it's a file path
                source_path = Path(source)
                if source_path.exists():
                    source_obj = source_path
                else:
                    source_obj = source
            
            # Execute query
            results = await navigator.query(query_text, source_obj, preload=preload)
            
            # Render results
            if format_output == "table":
                TreeRenderer.render_table(results, f"Query: '{query_text}'")
            elif format_output == "tree":
                if results:
                    TreeRenderer.render_tree(results[0], f"Query: '{query_text}'")
                else:
                    console.print("[yellow]No results found[/yellow]")
            elif format_output == "json":
                import json
                output = []
                for node in results:
                    output.append({
                        "name": node.name,
                        "path": node.path,
                        "type": node.node_type.value,
                        "metadata": {
                            "size": node.metadata.size,
                            "modified": node.metadata.modified,
                            "mime_type": node.metadata.mime_type,
                        }
                    })
                console.print(json.dumps(output, indent=2))
            
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
            raise typer.Exit(1)
    
    asyncio.run(run_query())


@app.command()
def explore(
    source: str = typer.Argument(..., help="Data source to explore"),
    depth: int = typer.Option(3, "--depth", "-d", help="Maximum depth to show"),
    format_output: str = typer.Option("tree", "--format", "-f", help="Output format (tree, table)"),
):
    """Explore data source structure"""
    async def run_explore():
        navigator = create_navigator()
        
        try:
            # Determine source type
            # First try to parse as JSON, then check if it's a file path
            try:
                import json
                source_obj = json.loads(source)
            except (json.JSONDecodeError, TypeError):
                # Not valid JSON, check if it's a file path
                source_path = Path(source)
                if source_path.exists():
                    source_obj = source_path
                else:
                    source_obj = source
            
            # Build tree
            adapter = navigator._find_adapter(source_obj)
            if not adapter:
                console.print(f"[red]No adapter found for source: {type(source_obj)}[/red]")
                raise typer.Exit(1)
            
            tree = await adapter.build_tree(source_obj, preload=True)
            
            # Render tree
            if format_output == "tree":
                TreeRenderer.render_tree(tree, f"Exploring: {source}")
            elif format_output == "table":
                # Collect all nodes up to specified depth
                def collect_nodes(node: TreeNode, current_depth: int = 0) -> list[TreeNode]:
                    if current_depth >= depth:
                        return [node]
                    nodes = [node]
                    for child in node.children():
                        nodes.extend(collect_nodes(child, current_depth + 1))
                    return nodes
                
                all_nodes = collect_nodes(tree)
                TreeRenderer.render_table(all_nodes, f"Exploring: {source}")
            
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
            raise typer.Exit(1)
    
    asyncio.run(run_explore())


@app.command()
def parse(
    query_text: str = typer.Argument(..., help="Natural language query to parse"),
):
    """Parse and analyze natural language query"""
    nlp_engine = NLPEngine()
    
    try:
        parsed = nlp_engine.parse_query(query_text)
        
        console.print(f"[bold]Original:[/bold] {parsed.original}")
        console.print(f"[bold]Intent:[/bold] {parsed.intent.type.value} (confidence: {parsed.intent.confidence:.2f})")
        
        if parsed.intent.predicates:
            console.print("[bold]Predicates:[/bold]")
            for pred in parsed.intent.predicates:
                console.print(f"  • {pred.type.value} {pred.operator} {pred.value} (confidence: {pred.confidence:.2f})")
        
        if parsed.entities:
            console.print("[bold]Entities:[/bold]")
            for key, value in parsed.entities.items():
                console.print(f"  • {key}: {value}")
        
        console.print(f"[bold]Tokens:[/bold] {', '.join(parsed.tokens)}")
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


def main():
    """Main CLI entry point"""
    app()
