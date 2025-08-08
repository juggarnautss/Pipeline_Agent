from typing import Dict, Any, List
from .analyzer_agent import AnalyzerAgent
from .test_agent import TestAgent
from .diagnostic_agent import DiagnosticAgent
from .reporting_agent import ReportingAgent
from .test_execution_agent import TestExecutionAgent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class AgentOrchestrator:
    """
    Single entry point for all user requests.
    Intelligently routes to single agent or coordinates multi-agent workflows.
    """
    
    def __init__(self):
        logger.info("Initializing Agent Orchestrator as single entry point")

        self.analyzer = AnalyzerAgent()
        self.tester = TestAgent()
        self.diagnostician = DiagnosticAgent()
        self.reporter = ReportingAgent()
        self.test_executor = TestExecutionAgent()
        
        logger.info("All specialized agents initialized successfully")
    
    def process_user_request(self, user_prompt: str) -> str:
        """
        SINGLE ENTRY POINT for all user requests.
        Intelligently decides between single-agent or multi-agent workflows.
        """
        try:
            logger.info(f"Processing user request: {user_prompt[:100]}...")
            
            # Analyze the user prompt to determine the appropriate workflow
            workflow_decision = self._analyze_user_intent(user_prompt)
            
            if workflow_decision["type"] == "single_agent":
                return self._execute_single_agent_workflow(user_prompt, workflow_decision)
            elif workflow_decision["type"] == "multi_agent":
                return self._execute_multi_agent_workflow(user_prompt, workflow_decision)
            else:
                return self._execute_comprehensive_workflow(user_prompt)
                
        except Exception as e:
            logger.error(f"Request processing error: {str(e)}")
            return f"❌ Sorry, I encountered an error processing your request: {str(e)}"
    
    def _analyze_user_intent(self, user_prompt: str) -> Dict[str, Any]:
        """
        Analyze user prompt to determine the best workflow approach.
        This is the intelligence that decides single vs multi-agent.
        """
        prompt_lower = user_prompt.lower()
        
        # Single-agent workflow indicators
        single_agent_patterns = {
            "analyzer": ["analyze", "analysis", "examine", "performance", "metrics"],
            "tester": ["test", "testing", "generate test", "test case"],
            "optimizer": ["optimize", "optimization", "improve performance", "cost reduction"],
            "diagnostician": ["debug", "diagnose", "error", "failure", "troubleshoot"],
            "reporter": ["report", "dashboard", "summary", "documentation"],
            "ingestion": ["ingest", "discover", "catalog", "read pipeline"],
            "test_executor": ["execute test", "run test", "validate results"]
        }
        
        # Multi-agent workflow indicators
        multi_agent_patterns = [
            "complete analysis", "full analysis", "comprehensive", "end-to-end",
            "analyze and test", "test and optimize", "full report",
            "pipeline health", "complete assessment", "everything"
        ]
        
        # Check for multi-agent patterns first
        for pattern in multi_agent_patterns:
            if pattern in prompt_lower:
                return {
                    "type": "multi_agent",
                    "workflow": "comprehensive",
                    "reason": f"Detected multi-agent pattern: '{pattern}'"
                }
        
        # Check for single-agent patterns
        for agent, patterns in single_agent_patterns.items():
            for pattern in patterns:
                if pattern in prompt_lower:
                    return {
                        "type": "single_agent",
                        "agent": agent,
                        "reason": f"Detected single-agent pattern: '{pattern}' → {agent}"
                    }
        
        # Default to comprehensive if unclear
        return {
            "type": "comprehensive",
            "reason": "No clear pattern detected, using comprehensive workflow"
        }
    
    def _execute_single_agent_workflow(self, user_prompt: str, decision: Dict[str, Any]) -> str:
        """Execute single-agent workflow based on decision."""
        agent_name = decision["agent"]
        
        logger.info(f"Executing single-agent workflow: {agent_name}")
        
        # Route to the appropriate single agent
        if agent_name == "analyzer":
            response = self.analyzer.process(user_prompt)
            return f"🔍 **Analysis Results:**\n{response}"
           
        elif agent_name == "tester":
            response = self.tester.process(user_prompt)
            return f"🧪 **Test Generation Results:**\n{response}"

        elif agent_name == "diagnostician":
            response = self.diagnostician.process(user_prompt)
            return f"🩺 **Diagnostic Results:**\n{response}"
            
        elif agent_name == "reporter":
            response = self.reporter.process(user_prompt)
            return f"📊 **Report Results:**\n{response}"
    
        elif agent_name == "test_executor":
            response = self.test_executor.process(user_prompt)
            return f"⚡ **Test Execution Results:**\n{response}"
            
        else:
            return f"❌ Unknown agent: {agent_name}"
    
    def _execute_multi_agent_workflow(self, user_prompt: str, decision: Dict[str, Any]) -> str:
        """Execute coordinated multi-agent workflow."""
        logger.info("Executing multi-agent workflow")
        
        results = {}

        # Step 1: Pipeline Discovery and Analysis
        logger.info("Multi-agent Step 1: Pipeline discovery and Analysis")
        analysis_result = self.analyzer.process(f"Analyze pipeline based on: {user_prompt}")
        results["analysis"] = analysis_result
        
        # Step 2: Test Generation
        logger.info("Multi-agent Step 2: Test Generation")
        testing_plan = self.tester.process(f"Generate tests based on analysis: {analysis_result[:200]}")
        results["testing_plan"] = testing_plan

        # Step 3: Test Execution
        logger.info("Multi-agent Step 3: Test Execution")
        test_results = self.test_executor.process(f"Execute tests based on test generation: {analysis_result[:200]}")
        results["test_results"] = test_results
        
        # Step 4: Comprehensive Report
        logger.info("Multi-agent Step 4: Report Generation")
        report_result = self.reporter.process(f"Generate comprehensive report for all results")
        results["report"] = report_result
        
        # Format multi-agent response
        return self._format_multi_agent_response(results, decision)
    
    def _execute_comprehensive_workflow(self, user_prompt: str) -> str:
        """Execute comprehensive workflow when intent is unclear."""
        logger.info("Executing comprehensive workflow")
        
        # Start with analysis to understand what we're dealing with
        analysis = self.analyzer.process(user_prompt)
        
        # Ensure analysis is a string
        if isinstance(analysis, dict):
            analysis = str(analysis)
        elif not isinstance(analysis, str):
            analysis = str(analysis)
        
        # Based on analysis, decide next steps
        if "error" in analysis.lower() or "problem connecting" in analysis.lower():
            # If analysis fails, try diagnostics
            diagnostic = self.diagnostician.process(user_prompt)
            
            # Ensure diagnostic is also a string
            if isinstance(diagnostic, dict):
                diagnostic = str(diagnostic)
            elif not isinstance(diagnostic, str):
                diagnostic = str(diagnostic)
                
            return f"🔍 **Analysis & Diagnostics:**\n{analysis}\n\n🩺 **Additional Diagnostics:**\n{diagnostic}"

    
    def _format_multi_agent_response(self, results: Dict[str, Any], decision: Dict[str, Any]) -> str:
        """Format multi-agent workflow results into user-friendly response."""
        response = f"🤖 **Multi-Agent Pipeline Analysis Complete**\n"
        response += f"*Workflow: {decision.get('workflow', 'comprehensive')}*\n\n"
        
        if "discovery" in results:
            response += f"📥 **Discovery:**\n{results['discovery'][:300]}...\n\n"
        
        if "analysis" in results:
            response += f"🔍 **Analysis:**\n{results['analysis'][:300]}...\n\n"
        
        if "testing" in results:
            response += f"🧪 **Testing:**\n{results['testing'][:300]}...\n\n"
        
        if "report" in results:
            response += f"📊 **Final Report:**\n{results['report'][:300]}...\n\n"
        
        response += "✅ **Multi-agent analysis completed successfully!**"
        return response

    def chat(self, message: str) -> str:
        """Legacy chat method - redirects to new single entry point."""
        return self.process_user_request(message)
    