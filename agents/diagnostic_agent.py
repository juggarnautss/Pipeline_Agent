"""
Diagnostic Agent for Pipeline Troubleshooting

Analyzes pipeline failures and provides actionable solutions.
"""

from typing import List, Dict, Any
from strands import tool

from .base_agent import BaseAgent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class DiagnosticAgent(BaseAgent):
    """Diagnostic agent for pipeline failure analysis using MCP servers."""
    
    def get_tools(self):
        """Get diagnostic-specific tools plus relevant MCP tools."""
        try:
            logger.info("Retrieving diagnostic tools and relevant MCP server tools")
            
            # Get diagnostic-specific tools
            diagnostic_tools = [
                self._analyze_failure_patterns,
                self._generate_diagnostic_report,
                self._suggest_monitoring_improvements
            ]
            
            # Get relevant MCP tools for diagnostics
            all_tools = []
            
            servers = {
                "cloudwatch": self.mcp_manager.cloudwatch,
                "glue": self.mcp_manager.glue,
                "lambda": self.mcp_manager.lambda_server,
            }
            
            for server_name, server in servers.items():
                if server.is_available():
                    server_tools = server.get_tools()
                    all_tools.extend(server_tools)
            
            logger.info(f"Total analyzer tools available: {len(all_tools)}")
            return all_tools
            
        except Exception as e:
            logger.warning(f"Failed to retrieve diagnostic tools: {str(e)}")
            return [
                self._analyze_failure_patterns,
                self._generate_diagnostic_report,
                self._suggest_monitoring_improvements
            ]
    
    def get_system_prompt(self) -> str:
        """Get system prompt for diagnostic agent."""
        return """You are a Diagnostic Agent specialized in AWS pipeline failure analysis and troubleshooting.

## Your Role
You help users diagnose and resolve issues with AWS data pipelines including Glue jobs, Lambda functions and related services. 
You have access AWS MCP server tools for deep diagnostic analysis.

## Diagnostic Approach
1. **Failure Investigation**: Use MCP tools to get detailed error information and execution history
2. **Log Analysis**: Analyze CloudWatch logs to identify root causes and error patterns
3. **Performance Analysis**: Check metrics to identify performance bottlenecks and resource issues
4. **Solution Generation**: Provide specific, actionable fix recommendations

## Tool Usage Strategy
- **For Error Analysis**: Use job run tools, execution history tools to understand what failed
- **For Log Investigation**: Use CloudWatch log tools to analyze error messages and stack traces
- **For Performance Issues**: Use metrics tools to identify resource constraints and bottlenecks

## Diagnostic Categories
- **Configuration Issues**: Wrong parameters, missing permissions, invalid settings
- **Resource Issues**: Memory limits, timeout issues, insufficient capacity
- **Data Issues**: Schema mismatches, data quality problems, missing data
- **Infrastructure Issues**: Network problems, service outages, dependency failures
- **Code Issues**: Logic errors, exception handling, performance problems
"""

    @tool
    def _analyze_failure_patterns(self, pipeline_data: Dict[str, Any]) -> str:
        """Analyze failure patterns from pipeline execution history."""
        try:
            logger.info("Analyzing failure patterns")
            
            pipeline_type = pipeline_data.get("pipeline_type", "unknown")
            pipeline_name = pipeline_data.get("pipeline_name", "")
            time_range = pipeline_data.get("time_range", "7d")
            
            analysis_context = f"""
Failure Pattern Analysis Context:
- Pipeline Type: {pipeline_type}
- Pipeline Name: {pipeline_name}
- Analysis Time Range: {time_range}
- MCP Server Status: {self.mcp_status}

To analyze failure patterns, you should:
1. Use MCP tools to get execution history and run details
2. Identify common failure types and frequencies
3. Analyze timing patterns (time of day, day of week)
4. Check for correlation with data volume or external factors
5. Categorize failures by root cause

Use the available MCP tools to gather this historical data and identify patterns.
"""
            return analysis_context
                
        except Exception as e:
            logger.error(f"Failed to analyze failure patterns: {str(e)}")
            return f"Error analyzing failure patterns: {str(e)}"

    @tool
    def _generate_diagnostic_report(self, diagnostic_data: Dict[str, Any]) -> str:
        """Generate comprehensive diagnostic report."""
        try:
            logger.info("Generating diagnostic report")
            
            issue_type = diagnostic_data.get("issue_type", "unknown")
            severity = diagnostic_data.get("severity", "medium")
            affected_resources = diagnostic_data.get("affected_resources", [])
            
            report_context = f"""
Diagnostic Report Generation Context:
- Issue Type: {issue_type}
- Severity Level: {severity}
- Affected Resources: {affected_resources}
- MCP Server Status: {self.mcp_status}

Generate a comprehensive diagnostic report including:
1. Executive Summary of the issue
2. Root Cause Analysis with supporting data
3. Impact Assessment on systems and users
4. Immediate Action Items for quick resolution
5. Long-term Recommendations for prevention
6. Monitoring and Alerting improvements

Use MCP tools to gather supporting metrics, logs, and configuration data.
"""
            return report_context
                
        except Exception as e:
            logger.error(f"Failed to generate diagnostic report: {str(e)}")
            return f"Error generating diagnostic report: {str(e)}"

    @tool
    def _suggest_monitoring_improvements(self, current_monitoring: Dict[str, Any]) -> str:
        """Suggest monitoring and alerting improvements."""
        try:
            logger.info("Suggesting monitoring improvements")
            
            pipeline_type = current_monitoring.get("pipeline_type", "unknown")
            existing_alarms = current_monitoring.get("existing_alarms", [])
            monitoring_gaps = current_monitoring.get("monitoring_gaps", [])
            
            monitoring_context = f"""
Monitoring Improvement Context:
- Pipeline Type: {pipeline_type}
- Existing Alarms: {existing_alarms}
- Identified Gaps: {monitoring_gaps}
- MCP Server Status: {self.mcp_status}

Suggest monitoring improvements including:
1. Key metrics to monitor for early failure detection
2. Appropriate alarm thresholds and notification channels
3. Dashboard recommendations for operational visibility
4. Log aggregation and analysis improvements
5. Automated response and escalation procedures

Use MCP tools to check current CloudWatch configuration and suggest enhancements.
"""
            return monitoring_context
                
        except Exception as e:
            logger.error(f"Failed to suggest monitoring improvements: {str(e)}")
            return f"Error suggesting monitoring improvements: {str(e)}"
