from abc import ABC, abstractmethod
from typing import Dict, Any, List
from strands import Agent, tool
from strands.models import BedrockModel
from mcp_server.unified_mcp_manager import get_unified_mcp_manager
from utils.logger import setup_logger


logger = setup_logger(__name__)

class BaseAgent(ABC):
    def __init__(self):
        
        # Create BedrockModel using environment configuration
        self.model = BedrockModel(
            model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
            region_name="us-east-1",
            temperature=0.3,
        )
        
        # Initialize Unified MCP Manager for enhanced capabilities
        self.mcp_manager = get_unified_mcp_manager()
        self.mcp_status = self.mcp_manager.get_server_status()
    
    @abstractmethod
    def get_tools(self):
        pass
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        pass
    
    def get_agent_tools(self):
        try:
            agent_tools = self.get_tools()
            logger.info(f"Agent provided {len(agent_tools)} tools")
            return agent_tools
            
        except Exception as e:
            logger.warning(f"Failed to get agent tools: {str(e)}")
            # Return empty list if tools not available
            return []
    
    def get_enhanced_system_prompt(self) -> str:
        """Get agent-specific prompt plus MCP server status"""
        base_prompt = self.get_system_prompt()
        
        try:
            # Add MCP server status information
            mcp_status_info = self._build_mcp_status_info()
            
            enhanced_prompt = f"""
{base_prompt}

## MCP Server Status
{mcp_status_info}
"""
            return enhanced_prompt
            
        except Exception as e:
            logger.warning(f"Failed to build enhanced system prompt: {str(e)}")
            return base_prompt
    
    def _build_mcp_status_info(self) -> str:
        """Build MCP server status information"""
        try:
            active_servers = self.mcp_status.get('active_servers', 0)
            total_servers = self.mcp_status.get('total_servers', 0)
            
            if active_servers == 0:
                return "No MCP servers currently active. Using standard capabilities."
            
            active_services = []
            for name, info in self.mcp_status.get("servers", {}).items():
                if info.get("status") == "active":
                    tool_count = info.get("tool_count", 0)
                    active_services.append(f"{name.upper()} ({tool_count} tools)")
            
            status_info = f"MCP Servers Active: {active_servers}/{total_servers}\n"
            status_info += f"Available Services: {', '.join(active_services)}\n"
            
            return status_info
            
        except Exception as e:
            logger.warning(f"Failed to build MCP status info: {str(e)}")
            return "MCP server status unavailable"
    
    def process(self, message: str) -> str:
        try:
            agent = Agent(
            model=self.model,
            tools=self.get_agent_tools(),
            system_prompt=self.get_enhanced_system_prompt()
        )
            result=agent(message)
            return result.message if hasattr(result, 'message') else str(result)
        except Exception as e:
            # Return informative response with MCP status
            active_servers = self.mcp_status.get('active_servers', 0)
            total_servers = self.mcp_status.get('total_servers', 0)
            
            if active_servers > 0:
                mcp_info = f"with {active_servers}/{total_servers} MCP servers active"
            else:
                mcp_info = "with standard capabilities (MCP servers unavailable)"
            
            logger.error(f"Agent processing failed: {str(e)}")
            return f"I encountered an issue processing your request. MCP Status: {mcp_info}. Error: {str(e)[:200]}"
