"""
Test Agent
"""

from typing import List, Dict, Any
from strands import tool

from .base_agent import BaseAgent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class TestAgent(BaseAgent):
    
    def get_tools(self):
        """Get test tools."""
        try:
            logger.info("Loading test tools")
            
            # Core test tools
            test_tools = [
                self._generate_test_scenarios,
                self._create_test_data_plan,
                self._validate_test_coverage,
                self._design_test_strategy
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
            
            logger.info(f"Total test tools available: {len(all_tools)}")
            return all_tools
            
        except Exception as e:
            logger.warning(f"Failed to load tools: {str(e)}")
            return [self._generate_test_scenarios, self._create_test_data_plan, self._validate_test_coverage, self._design_test_strategy]
    
    def get_system_prompt(self) -> str:
        """Get system prompt."""
        return """You are a Test Agent

## What You Do
1. **Test Scenarios**: Generate test cases for pipeline validation
2. **Test Data Planning**: Design test data requirements
3. **Coverage Analysis**: Ensure comprehensive test coverage
4. **Test Strategy**: Create focused testing approach

## Your Goals
- Generate practical test scenarios
- Plan comprehensive test data
- Validate test coverage

"""

    @tool
    def _generate_test_scenarios(self, test_request: Dict[str, Any]) -> str:
        """Generate test scenarios for the pipeline."""
        try:
            logger.info("Generating test scenarios")
            
            pipeline_name = test_request.get("pipeline_name", "")
            test_types = test_request.get("test_types", ["functional", "data_quality", "performance"])
            
            context = f"""
Generate Test Scenarios: {pipeline_name}
Test Types: {test_types}
MCP Status: {self.mcp_status}

Create test scenarios:
1. Functional tests (transformations, logic)
2. Data quality tests (validation, integrity)
3. Performance tests (scalability, efficiency)
4. Error handling tests (failures, recovery)

Use MCP tools to understand pipeline structure.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to generate test scenarios: {str(e)}")
            return f"Error generating test scenarios: {str(e)}"

    @tool
    def _create_test_data_plan(self, data_request: Dict[str, Any]) -> str:
        """Create test data requirements and generation plan."""
        try:
            logger.info("Creating test data plan")
            
            data_volume = data_request.get("data_volume", "medium")
            data_types = data_request.get("data_types", ["valid", "invalid", "edge_cases"])
            
            context = f"""
Create Test Data Plan: {data_volume}
Data Types: {data_types}
MCP Status: {self.mcp_status}

Plan test data:
1. Valid test data (representative samples)
2. Invalid test data (malformed records)
3. Edge case data (boundary values)
4. Data generation strategy
5. Cleanup procedures

Use MCP tools to understand data schemas.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to create test data plan: {str(e)}")
            return f"Error creating test data plan: {str(e)}"

    @tool
    def _validate_test_coverage(self, coverage_request: Dict[str, Any]) -> str:
        """Validate test coverage and identify gaps."""
        try:
            logger.info("Validating test coverage")
            
            coverage_target = coverage_request.get("coverage_target", 80)
            
            context = f"""
Validate Test Coverage: {coverage_target}%
MCP Status: {self.mcp_status}

Coverage analysis:
1. Component coverage
2. Scenario coverage
3. Coverage gaps
4. Recommendations
5. Improvement plan

Use MCP tools to analyze pipeline structure.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to validate coverage: {str(e)}")
            return f"Error validating coverage: {str(e)}"

    @tool
    def _design_test_strategy(self, strategy_request: Dict[str, Any]) -> str:
        """Design overall test strategy and execution approach."""
        try:
            logger.info("Designing test strategy")
            
            automation_level = strategy_request.get("automation_level", "high")
            
            context = f"""
Design Test Strategy: {automation_level} automation
MCP Status: {self.mcp_status}

Strategy design:
1. Test execution sequence
2. Environment setup
3. Data management
4. Result validation
5. Success criteria

Create focused, executable test strategy.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to design strategy: {str(e)}")
            return f"Error designing strategy: {str(e)}"
