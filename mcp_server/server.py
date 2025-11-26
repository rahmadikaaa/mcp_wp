"""
MCP Server for WordPress theme generation
Exposes 8 tools via Model Context Protocol
"""
import asyncio
from mcp.server import Server
from mcp.types import Tool
import mcp.server.stdio

# Import all tools
from mcp_server.tools import (
    parse_stitch,
    layout_extract,
    component_gen,
    html_css_gen,
    theme_json_gen,
    php_gen,
    folder_assemble,
    zip_theme
)

# Create MCP server
app = Server("wordpress-theme-generator-mcp")

# Tool registry
TOOLS = {
    "parse_stitch_json": parse_stitch,
    "extract_layout_structure": layout_extract,
    "generate_component_tree": component_gen,
    "generate_html_css": html_css_gen,
    "create_theme_json": theme_json_gen,
    "create_php_templates": php_gen,
    "assemble_theme_folder": folder_assemble,
    "zip_theme_folder": zip_theme
}


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List all available MCP tools"""
    return [tool.TOOL_SCHEMA for tool in TOOLS.values()]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[dict]:
    """
    Route tool calls to implementations
    Validates args, executes, returns result
    """
    if name not in TOOLS:
        return [{"type": "text", "text": f"Error: Tool '{name}' not found"}]
    
    try:
        # Get tool module
        tool_module = TOOLS[name]
        
        # Execute tool
        result = await tool_module.run(**arguments)
        
        # Return result as MCP response
        import json
        return [{"type": "text", "text": json.dumps(result, indent=2)}]
    
    except TypeError as e:
        return [{"type": "text", "text": f"Error: Invalid arguments for '{name}': {str(e)}"}]
    
    except Exception as e:
        return [{"type": "text", "text": f"Error executing '{name}': {str(e)}"}]


async def main():
    """Run MCP server with stdio transport"""
    from mcp.server.stdio import stdio_server
    
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
