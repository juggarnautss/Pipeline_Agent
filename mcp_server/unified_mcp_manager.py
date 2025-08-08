"""
Unified MCP Manager

Coordinates AWS MCP servers for pipeline analysis.
"""

from typing import Dict, List, Any
from .cloudwatch_mcp import CloudWatchMCPServer
from .glue_mcp import GlueMCPServer
from .lambda_mcp import LambdaMCPServer
from utils.logger import setup_logger

logger = setup_logger(__name__)


class UnifiedMCPManager:
    """Simple MCP manager that coordinates AWS service MCP servers."""
    
    def __init__(self):
        
        # Initialize MCP servers
        self.cloudwatch = CloudWatchMCPServer()
        self.glue = GlueMCPServer()
        self.lambda_server = LambdaMCPServer()
        
        # Initialize all servers
        self._initialize_servers()
    
    def _initialize_servers(self):
        """Initialize all MCP servers."""
        logger.info("Initializing MCP servers...")
        
        servers = [
            ("CloudWatch", self.cloudwatch),
            ("Glue", self.glue),
            ("Lambda", self.lambda_server),
        ]
        
        active_count = 0
        for name, server in servers:
            if server.initialize():
                active_count += 1
        
        logger.info(f"MCP servers initialized: {active_count}/3 active")

    def _shutdown_servers(self):
        """Shutdown all MCP servers."""
        logger.info("Shutting down MCP servers...")
        
        servers = [
            ("CloudWatch", self.cloudwatch),
            ("Glue", self.glue),
            ("Lambda", self.lambda_server),
        ]
        
        active_count = len(servers)
        logger.info(f"MCP servers shutting down: {active_count}")
        for name, server in servers:
            if server.shutdown():
                active_count -= 1
        
        logger.info(f"MCP servers shudown: {active_count}/3 active")
    
    def get_server_status(self) -> Dict[str, Any]:
        """Get status of all MCP servers."""
        servers = {
            "cloudwatch": self.cloudwatch,
            "glue": self.glue,
            "lambda": self.lambda_server,
        }
        
        status = {}
        active_count = 0
        
        for name, server in servers.items():
            try:
                is_active = server.is_available()
                if is_active:
                    active_count += 1

                tool_count = len(server.get_tools()) if hasattr(server, 'get_tools') else 0
                
                status[name] = {
                    "status": "active" if is_active else "unavailable",
                    "tool_count": tool_count
                }
            except Exception as e:
                logger.warning(f"Error getting status for {name}: {str(e)}")
                status[name] = {
                    "status": "error",
                    "tool_count": 0,
                    "error": str(e)
                }
        
        return {
            "total_servers": 3,
            "active_servers": active_count,
        }
    

    def get_service_tools(self, service_name: str) -> List[Any]:
        """Get tools for a specific service."""
        service_map = {
            "cloudwatch": self.cloudwatch,
            "glue": self.glue,
            "lambda": self.lambda_server,
        }
        
        server = service_map.get(service_name)
        if server and server.is_available():
            return server.get_tools()
        return []


# Singleton instance storage
_mcp_manager_instance = None

# Factory function with singleton pattern
def get_unified_mcp_manager() -> UnifiedMCPManager:
    """Get unified MCP manager instance"""
    global _mcp_manager_instance
    if _mcp_manager_instance is None:
        _mcp_manager_instance = UnifiedMCPManager()
    return _mcp_manager_instance
