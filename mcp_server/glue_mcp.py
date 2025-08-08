"""
Glue MCP Server Configuration and Management
"""

from typing import Dict, List, Any, Optional
from mcp import stdio_client, StdioServerParameters
from strands.tools.mcp import MCPClient
from utils.logger import setup_logger
import os

logger = setup_logger(__name__)


class GlueMCPServer:
    """Glue MCP Server handler."""

    def __init__(self):
        self.server_name = "glue"
        self.client = None
        self.tools = []
        self.status = "unavailable"
        self._client_entered = False

    def get_config(self) -> Dict[str, Any]:
        """Get Glue MCP server configuration."""
        return {
            "name": "glue",
            "command": "uvx",
            "args": ["awslabs.aws-dataprocessing-mcp-server@latest","--allow-write"],
            "description": "AWS Glue MCP server for ETL job analysis",
        }

    def initialize(self) -> bool:
        """Initialize Glue MCP server."""
        if self.status == "active" and self.client is not None and self.tools:
            logger.info(f"Glue MCP server already initialized with {len(self.tools)} tools")
            return True

        try:
            logger.info("Initializing Glue MCP server...")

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
            logger.info(f"Glue MCP server initialized with {len(self.tools)} tools")
            return True

        except Exception as e:
            logger.warning(f"Glue MCP server not available: {str(e)}")
            self.status = "unavailable"
            self.tools = []
            return False

    def get_tools(self) -> List[Any]:
        """Get available Glue tools."""
        return self.tools

    def is_available(self) -> bool:
        """Check if Glue MCP server is available."""
        return self.status == "active"
    
    def shutdown(self):
        """Cleanly shutdown the persistent MCP client."""
        try:
            if self.client and self._client_entered:
                logger.info("Shutting down Glue MCP server client...")
                self.client.__exit__(None, None, None)
                self._client_entered = False
                self.status = "unavailable"
                logger.info("Glue MCP server client shut down.")
                return True
        except Exception as e:
            logger.error(f"Failed to shutdown Glue MCP server client: {str(e)}")
            self.status = "unavailable"
            self._client_entered = False
            return False


