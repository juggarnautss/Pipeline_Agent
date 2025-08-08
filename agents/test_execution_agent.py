"""
Test Execution Agent
"""

from typing import List, Dict, Any
from strands import tool

from .base_agent import BaseAgent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class TestExecutionAgent(BaseAgent):
    
    def get_tools(self):
        """Get essential test execution tools."""
        try:
            logger.info("Loading test execution tools")
            
            # Core tools only
            execution_tools = [
                self._run_tests,
                self._check_results,
                self._cleanup_resources
            ]
            
            all_tools = []
            servers = {
                "glue": self.mcp_manager.glue,
                "cloudwatch": self.mcp_manager.cloudwatch,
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
            return [self._run_tests, self._check_results, self._cleanup_resources]
    
    def get_system_prompt(self) -> str:
        """Get system prompt."""
        return """You are a Test Execution Agent

## What You Do
1. **Run Tests**: Execute pipeline test suites
2. **Check Results**: Collect pass/fail results  
3. **Cleanup**: Clean up test resources

## Your Goals
- Execute tests efficiently
- Report results clearly
- Clean up properly

"""

    @tool
    def _run_tests(self, test_data: Dict[str, Any]) -> str:
        """Run test suite and monitor execution."""
        try:
            logger.info("Running tests")
            
            test_suite = test_data.get("test_suite", "Pipeline Tests")
            
            context = f"""
Run Test Suite: {test_suite}
MCP Status: {self.mcp_status}

Execute tests:
1. Run functional tests
2. Run data quality tests  
3. Run performance tests
4. Monitor progress
5. Collect results

Use MCP tools to execute and monitor tests.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to run tests: {str(e)}")
            return f"Error running tests: {str(e)}"

    @tool
    def _check_results(self, results_data: Dict[str, Any]) -> str:
        """Check test results and generate summary."""
        try:
            logger.info("Checking test results")
            
            test_run = results_data.get("test_run", "latest")
            
            context = f"""
Check Test Results: {test_run}
MCP Status: {self.mcp_status}

Collect results:
1. Test pass/fail counts
2. Execution times
3. Error details
4. Performance metrics
5. Generate summary

Use MCP tools to gather test execution data.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to check results: {str(e)}")
            return f"Error checking results: {str(e)}"

    @tool
    def _cleanup_resources(self, cleanup_data: Dict[str, Any]) -> str:
        """Clean up test resources."""
        try:
            logger.info("Cleaning up resources")
            
            cleanup_scope = cleanup_data.get("scope", "all")
            
            context = f"""
Cleanup Resources: {cleanup_scope}
MCP Status: {self.mcp_status}

Cleanup tasks:
1. Stop test instances
2. Remove test data
3. Clean up storage
4. Verify cleanup complete

Use MCP tools to clean up test resources.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to cleanup: {str(e)}")
            return f"Error cleaning up: {str(e)}"
