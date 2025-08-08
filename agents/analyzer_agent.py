"""
Analyzer Agent
"""

from typing import List, Dict, Any
from strands import tool

from .base_agent import BaseAgent
from utils.logger import setup_logger
from mcp_server.unified_mcp_manager import get_unified_mcp_manager


logger = setup_logger(__name__)


class AnalyzerAgent(BaseAgent):
    
    def get_tools(self):
        """Get analyzer tools."""
        try:
            logger.info("Loading analyzer tools")
            
            # Core analyzer tools
            analyzer_tools = [
                self._analyze_pipeline_health,
                self._analyze_performance_issues,
                self._analyze_cost_patterns,
                self._generate_recommendations
            ]
            
            # Essential MCP tools
            all_tools = []
            
            servers = {
                "cloudwatch": self.mcp_manager.cloudwatch,
                "glue": self.mcp_manager.glue,
                ##"lambda": self.mcp_manager.lambda_server,
            }
            
            for server_name, server in servers.items():
                if server.is_available():
                    server_tools = server.get_tools()
                    all_tools.extend(server_tools)
            
            logger.info(f"Total analyzer tools available: {len(all_tools)}")
            return all_tools
            
        except Exception as e:
            logger.warning(f"Failed to load tools: {str(e)}")
            return [self._analyze_pipeline_health, self._analyze_performance_issues, self._analyze_cost_patterns, self._generate_recommendations]
    
    def get_system_prompt(self) -> str:
        """Get system prompt."""
        return """You are an Analyzer Agent

## What You Do
1. **Health Check**: Analyze pipeline health and status
2. **Performance Analysis**: Identify performance issues and bottlenecks
3. **Cost Analysis**: Find cost optimization opportunities
4. **Recommendations**: Generate actionable insights

## Your Goals
- Analyze pipelines efficiently
- Identify critical issues
- Provide clear recommendations

"""

    @tool
    def _analyze_pipeline_health(self, health_request: Dict[str, Any]) -> str:
        """Analyze pipeline health and identify critical issues."""
        try:
            logger.info("Analyzing pipeline health")
            
            pipeline_name = health_request.get("pipeline_name", "")
            
            context = f"""
Analyze Health: {pipeline_name}
MCP Status: {self.mcp_status}

Health check:
1. Execution success/failure rates
2. Current operational status
3. Recent error patterns
4. Resource availability
5. Overall health rating

Use MCP tools to gather pipeline status data.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to analyze health: {str(e)}")
            return f"Error analyzing health: {str(e)}"

    @tool
    def _analyze_performance_issues(self, performance_request: Dict[str, Any]) -> str:
        """Analyze performance issues and bottlenecks."""
        try:
            logger.info("Analyzing performance issues")
            
            pipeline_scope = performance_request.get("pipeline_scope", "all")
            
            context = f"""
Analyze Performance: {pipeline_scope}
MCP Status: {self.mcp_status}

Performance analysis:
1. Execution times and trends
2. Resource bottlenecks
3. Throughput issues
4. Scaling problems
5. Quick fixes

Use MCP tools to identify performance bottlenecks.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to analyze performance: {str(e)}")
            return f"Error analyzing performance: {str(e)}"

    @tool
    def _analyze_cost_patterns(self, cost_request: Dict[str, Any]) -> str:
        """Analyze cost patterns and optimization opportunities."""
        try:
            logger.info("Analyzing cost patterns")
            
            cost_scope = cost_request.get("cost_scope", "all_pipelines")
            
            context = f"""
Analyze Costs: {cost_scope}
MCP Status: {self.mcp_status}

Cost analysis:
1. High-cost resources
2. Cost growth trends
3. Resource utilization
4. Optimization opportunities
5. Estimated savings

Use MCP tools to gather resource usage data.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to analyze costs: {str(e)}")
            return f"Error analyzing costs: {str(e)}"

    @tool
    def _generate_recommendations(self, recommendation_request: Dict[str, Any]) -> str:
        """Generate actionable recommendations based on analysis."""
        try:
            logger.info("Generating recommendations")
            
            analysis_focus = recommendation_request.get("analysis_focus", ["health", "performance", "cost"])
            
            context = f"""
Generate Recommendations: {analysis_focus}
MCP Status: {self.mcp_status}

Recommendations:
1. Immediate actions (today)
2. Short-term improvements (this week)
3. Priority ranking
4. Expected impact
5. Implementation guidance

Focus on high-impact, actionable recommendations.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to generate recommendations: {str(e)}")
            return f"Error generating recommendations: {str(e)}"
