"""
Pipeline Ingestion Agent
"""

from typing import List, Dict, Any
from strands import tool

from .base_agent import BaseAgent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class PipelineIngestionAgent(BaseAgent):
    
    def get_tools(self):
        """Get ingestion tools."""
        try:
            logger.info("Loading ingestion tools")
            
            # Core ingestion tools
            ingestion_tools = [
                self._discover_pipelines,
                self._analyze_pipeline_structure,
                self._extract_pipeline_metadata,
                self._map_data_lineage
            ]
            
            # Essential MCP tools
            relevant_mcp_tools = []
            
            servers = {
                "cloudwatch": self.mcp_manager.cloudwatch,
                "glue": self.mcp_manager.glue,
                "lambda": self.mcp_manager.lambda_server,
                "stepfunctions": self.mcp_manager.stepfunctions
            }
            
            for server_name, server in servers.items():
                if server.is_available():
                    server_tools = server.get_tools()
                    # Filter for injection/ingestion-relevant tools
                    injection_keywords = [
                        'catalog', 'database', 'table', 'crawler', 'classifier', 
                        'connection', 'partition', 'schema', 'metadata',
                        'list', 'get', 'describe', 'discover', 'import',
                        'manage_aws_glue_databases', 'manage_aws_glue_tables',
                        'manage_aws_glue_connections', 'manage_aws_glue_partitions',
                        'manage_aws_glue_catalog', 'manage_aws_glue_crawlers',
                        'manage_aws_glue_classifiers', 'manage_aws_athena_data_catalogs',
                        'manage_aws_athena_databases_and_tables'
                    ]
                    ingestion_relevant = [tool for tool in server_tools 
                                        if any(keyword in tool.name.lower() 
                                              for keyword in injection_keywords)]
                    relevant_mcp_tools.extend(ingestion_relevant)
                    logger.info(f"Retrieved {len(ingestion_relevant)} injection-relevant tools from {server_name}")
            
            all_tools = ingestion_tools + relevant_mcp_tools
            logger.info(f"Total ingestion tools available: {len(all_tools)}")
            return all_tools
            
        except Exception as e:
            logger.warning(f"Failed to load tools: {str(e)}")
            return [self._discover_pipelines, self._analyze_pipeline_structure, self._extract_pipeline_metadata, self._map_data_lineage]
    
    def get_system_prompt(self) -> str:
        """Get system prompt."""
        return """You are a Pipeline Ingestion Agent

## What You Do
1. **Discover Pipelines**: Find all available pipelines and resources
2. **Analyze Structure**: Analyze pipeline configurations and dependencies
3. **Extract Metadata**: Extract schemas, parameters, and settings
4. **Map Lineage**: Map data lineage and dependencies

## Your Goals
- Discover all pipeline resources
- Extract comprehensive metadata
- Map relationships and dependencies

"""

    @tool
    def _discover_pipelines(self, discovery_data: Dict[str, Any]) -> str:
        """Discover all pipelines within the specified scope."""
        try:
            logger.info("Discovering pipelines")
            
            services = discovery_data.get("services", ["glue", "lambda", "stepfunctions"])
            
            context = f"""
Discover Pipelines: {services}
MCP Status: {self.mcp_status}

Discovery tasks:
1. Use MCP listing tools to find all resources
2. Apply filters to narrow down to relevant pipelines
3. Collect basic metadata for each resource
4. Categorize pipelines by type and purpose
5. Identify active vs inactive pipelines

Use MCP tools to systematically discover pipeline resources.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to discover pipelines: {str(e)}")
            return f"Error discovering pipelines: {str(e)}"

    @tool
    def _analyze_pipeline_structure(self, pipeline_data: Dict[str, Any]) -> str:
        """Analyze the structure and configuration of discovered pipelines."""
        try:
            logger.info("Analyzing pipeline structure")
            
            pipeline_id = pipeline_data.get("pipeline_id", "")
            
            context = f"""
Analyze Structure: {pipeline_id}
MCP Status: {self.mcp_status}

Structure analysis:
1. Configuration parameters and settings
2. Input and output data sources
3. Transformation logic and business rules
4. Resource allocation and scaling
5. Error handling and retry mechanisms

Use MCP tools to get detailed configuration.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to analyze structure: {str(e)}")
            return f"Error analyzing structure: {str(e)}"

    @tool
    def _extract_pipeline_metadata(self, metadata_request: Dict[str, Any]) -> str:
        """Extract comprehensive metadata from pipelines."""
        try:
            logger.info("Extracting pipeline metadata")
            
            pipeline_list = metadata_request.get("pipeline_list", [])
            
            context = f"""
Extract Metadata: {len(pipeline_list)} pipelines
MCP Status: {self.mcp_status}

Metadata extraction:
1. Pipeline configuration and parameters
2. Data schemas and structure definitions
3. Performance characteristics
4. Security and compliance metadata
5. Operational metadata (schedules, triggers)

Use MCP tools to extract comprehensive metadata.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to extract metadata: {str(e)}")
            return f"Error extracting metadata: {str(e)}"

    @tool
    def _map_data_lineage(self, lineage_data: Dict[str, Any]) -> str:
        """Map data lineage and dependencies between pipeline components."""
        try:
            logger.info("Mapping data lineage")
            
            source_pipeline = lineage_data.get("source_pipeline", "")
            
            context = f"""
Map Lineage: {source_pipeline}
MCP Status: {self.mcp_status}

Lineage mapping:
1. Data source identification
2. Transformation flow and processing steps
3. Output destinations and consumers
4. Cross-pipeline dependencies
5. External system integrations

Use MCP tools to trace data flow and map lineage.
"""
            return context
                
        except Exception as e:
            logger.error(f"Failed to map lineage: {str(e)}")
            return f"Error mapping lineage: {str(e)}"
