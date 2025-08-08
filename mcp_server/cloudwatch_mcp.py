"""
CloudWatch MCP Server Configuration and Management
"""

from typing import Dict, List, Any, Optional
from mcp import stdio_client, StdioServerParameters
from strands.tools.mcp import MCPClient
from utils.logger import setup_logger
import os

logger = setup_logger(__name__)


class CloudWatchMCPServer:
    """CloudWatch MCP Server handler."""
    
    def __init__(self):
        self.server_name = "cloudwatch"
        self.client = None
        self.tools = []
        self.status = "unavailable"
        self._client_entered = False # Track if client is entered
        
    def get_config(self) -> Dict[str, Any]:
        """Get CloudWatch MCP server configuration."""
            
        return {
            "name": "cloudwatch",
            "command": "uvx",
            "args": ["awslabs.cloudwatch-mcp-server@latest"],
            "description": "AWS CloudWatch MCP server for metrics and monitoring",
        }
    
    def initialize(self) -> bool:
        """Initialize CloudWatch MCP server."""

        if self.status == "active" and self.client is not None and self.tools:
            logger.info(f"CloudWatch MCP server already initialized with {len(self.tools)} tools")
            return True

        try:
            logger.info("Initializing CloudWatch MCP server...")
            
            config = self.get_config()
            
            self.client = MCPClient(
                lambda: stdio_client(
                    StdioServerParameters(
                        command=config["command"],
                        args=config["args"],
                        env=None
                    )
                )
            )

            self.client.__enter__()
            self._client_entered = True
            
            self.tools = self.client.list_tools_sync()
            self.status = "active"
            logger.info(f"CloudWatch MCP server initialized with {len(self.tools)} tools")
            return True
                
        except Exception as e:
            logger.warning(f"CloudWatch MCP server not available: {str(e)}")
            self.status = "unavailable"
            self.tools = []
            return False
    
    def get_tools(self) -> List[Any]:
        """Get available CloudWatch tools."""
        return self.tools
    
    def is_available(self) -> bool:
        """Check if CloudWatch MCP server is available."""
        return self.status == "active"
    
    def shutdown(self):
        """Cleanly shutdown the persistent MCP client."""
        try:
            if self.client and self._client_entered:
                logger.info("Shutting down CloudWatch MCP server client...")
                self.client.__exit__(None, None, None)
                self._client_entered = False
                self.status = "unavailable"
                logger.info("CloudWatch MCP server client shut down.")
                return True
        except Exception as e:
            logger.error(f"Failed to shutdown CloudWatch MCP server client: {str(e)}")
            self.status = "unavailable"
            self._client_entered = False
            return False

