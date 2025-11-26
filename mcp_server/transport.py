"""
MCP transport configuration
Supports stdio, SSE, and HTTP transports
"""
import os
from typing import Optional


class MCPTransportConfig:
    """Configuration for MCP transport layer"""
    
    def __init__(
        self,
        transport_type: str = "stdio",
        host: Optional[str] = None,
        port: Optional[int] = None
    ):
        self.transport_type = transport_type
        self.host = host or os.getenv("MCP_HOST", "localhost")
        self.port = port or int(os.getenv("MCP_PORT", "8080"))
    
    def get_connection_params(self) -> dict:
        """Get connection parameters for ADK MCPToolset"""
        if self.transport_type == "stdio":
            return {
                "command": "python",
                "args": ["-m", "mcp_server.server"]
            }
        
        elif self.transport_type == "sse":
            return {
                "url": f"http://{self.host}:{self.port}/sse",
                "transport": "sse"
            }
        
        elif self.transport_type == "http":
            return {
                "url": f"http://{self.host}:{self.port}",
                "transport": "http"
            }
        
        else:
            raise ValueError(f"Unknown transport type: {self.transport_type}")


# Default config
default_config = MCPTransportConfig()
