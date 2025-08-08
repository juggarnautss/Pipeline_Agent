"""
Lambda MCP Server Configuration and Management
"""

from typing import Dict, List, Any, Optional
from mcp import stdio_client, StdioServerParameters
from strands.tools.mcp import MCPClient
from utils.logger import setup_logger
import os

logger = setup_logger(__name__)


class LambdaMCPServer:
    """Lambda MCP Server handler."""
    
    def __init__(self):
        self.server_name = "lambda"
        self.client = None
        self.tools = []
        self.status = "unavailable"
        self._client_entered = False
        
    def get_config(self) -> Dict[str, Any]:
        """Get Lambda MCP server configuration."""
            
        return {
            "name": "lambda",
            "command": "uvx",
            "args": ["awslabs.lambda-tool-mcp-server@latest"],
            "description": "AWS Lambda MCP server for function analysis",
            "env": {
               "AWS_PROFILE": "XXXX",
               "AWS_REGION": "YYYY",
               "FUNCTION_PREFIX": "XXXX",
               "FUNCTION_LIST": "YYYY",
            }
        }
    
    def initialize(self) -> bool:
        """Initialize Lambda MCP server."""
        try:
            logger.info("Initializing Lambda MCP server...")
            
            config = self.get_config()
            
            self.client = MCPClient(
                lambda: stdio_client(
                    StdioServerParameters(
                        command=config["command"],
                        args=config["args"],
                        env=config["env"]
                    )
                )
            )

            self.client.__enter__()
            self._client_entered = True
            
            self.tools = self.client.list_tools_sync()
            self.status = "active"
            logger.info(f"Lambda MCP server initialized with {len(self.tools)} tools")
            return True
                
        except Exception as e:
            logger.warning(f"Lambda MCP server not available: {str(e)}")
            self.status = "unavailable"
            self.tools = []
            return False
    
    def get_tools(self) -> List[Any]:
        """Get available Lambda tools."""
        return self.tools
    
    def is_available(self) -> bool:
        """Check if Lambda MCP server is available."""
        return self.status == "active"

    def shutdown(self):
        """Cleanly shutdown the persistent MCP client."""
        try:
            if self.client and self._client_entered:
                logger.info("Shutting down lambda MCP server client...")
                self.client.__exit__(None, None, None)
                self._client_entered = False
                self.status = "unavailable"
                logger.info("lambda MCP server client shut down.")
                return True
        except Exception as e:
            logger.error(f"Failed to shutdown Lambda MCP server client: {str(e)}")
            self.status = "unavailable"
            self._client_entered = False
            return False
