"""
Reporting Agent
"""

from typing import List, Dict, Any
from strands import tool
import json
import time

from .base_agent import BaseAgent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class ReportingAgent(BaseAgent):
    
    def get_tools(self):
        """Get reporting tools."""
        try:
            logger.info("Loading reporting tools")
            
            # Core reporting tools
            reporting_tools = [
                self._generate_markdown_report,
                self._create_pipeline_summary,
                self._export_report_file
            ]
            
            # Essential MCP tools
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
            logger.warning(f"Failed to load tools: {str(e)}")
            return [self._generate_markdown_report, self._create_pipeline_summary, self._export_report_file]
    
    def get_system_prompt(self) -> str:
        """Get system prompt."""
        return """You are a Reporting Agent

## What You Do
1. **Generate Reports**: Create Markdown reports for pipelines and test results
2. **Pipeline Summary**: Summarize pipeline health and performance
3. **Export Files**: Save reports as .md files

## Your Goals
- Generate comprehensive reports
- Include test execution results
- Export clean Markdown files

"""

    @tool
    def _generate_markdown_report(self, report_request: Dict[str, Any]) -> str:
        """Generate Markdown report including test execution results."""
        try:
            logger.info("Generating Markdown report")
            
            pipeline_name = report_request.get("pipeline_name", "AWS Pipeline")
            include_test_results = report_request.get("include_test_results", True)
            
            context = f"""
Generate Report: {pipeline_name}
Include Test Results: {include_test_results}
MCP Status: {self.mcp_status}

Create report with:
1. Executive summary
2. Pipeline overview
3. Test execution results
4. Key metrics
5. Recommendations

Use MCP tools to gather pipeline and test data.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to generate report: {str(e)}")
            return f"Error generating report: {str(e)}"

    @tool
    def _create_pipeline_summary(self, summary_request: Dict[str, Any]) -> str:
        """Create pipeline summary."""
        try:
            logger.info("Creating pipeline summary")
            
            pipeline_scope = summary_request.get("pipeline_scope", "all")
            
            context = f"""
Pipeline Summary: {pipeline_scope}
MCP Status: {self.mcp_status}

Create summary with:
1. Health status
2. Performance metrics
3. Cost insights
4. Issues identified
5. Top recommendations

Use MCP tools to gather current pipeline status.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to create summary: {str(e)}")
            return f"Error creating summary: {str(e)}"

    @tool
    def _export_report_file(self, export_request: Dict[str, Any]) -> str:
        """Export report as Markdown file."""
        try:
            logger.info("Exporting report file")
            
            filename = export_request.get("filename", f"pipeline_report_{int(time.time())}.md")
            output_path = export_request.get("output_path", "/home/ubuntu/pipeline_companion/reports/")
            
            context = f"""
Export Report: {filename}
Output Path: {output_path}
MCP Status: {self.mcp_status}

Export tasks:
1. Create directory if needed
2. Write report content to .md file
3. Verify file creation
4. Return file path

Save report as: {output_path}{filename}
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to export report: {str(e)}")
            return f"Error exporting report: {str(e)}"
