#!/usr/bin/env python3
"""
Pipeline Companion - AI Agent for AWS Data Pipeline Testing

An intelligent testing framework that autonomously understands pipeline logic,
profiles data, and learns from past executions to generate comprehensive test scenarios.

Features:
- AWS service deep insights via MCP servers
- Comprehensive test generation and execution
- Intelligent failure diagnosis and optimization
"""

import sys
import argparse
import time
from typing import Optional

from agents.orchestrator import AgentOrchestrator as PipelineCompanion
from web.app import app
from utils.logger import setup_logger
import uvicorn
from mcp_server.unified_mcp_manager import get_unified_mcp_manager
logger = setup_logger(__name__)


def run_cli_mode():
    """Run Pipeline Companion in interactive CLI mode."""

    # Initialize the agent
    companion = PipelineCompanion()
    
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                        🤝 Pipeline Companion                                 ║
║                                                                              ║
║              Your AI Assistant for AWS Data Pipeline Testing                 ║
║                                                                              ║
║  🔍 Analyze Pipelines    🧪 Generate Tests    🩺 Diagnose Issues            ║
║  ⚡ Optimize Performance  📊 Create Reports    🛠️ Expert Guidance           ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

📝 Quick Commands:
   • Type 'help' to see example commands
   • Type 'quit' or 'exit' to leave
   • Ask me anything about your AWS pipelines!
""")
    print("✅ Pipeline Companion is ready to assist!\n")
    
    while True:
        try:
            user_input = input("PipelineCompanion >> ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye! Happy testing!")
                break
            elif user_input.lower() == 'help':
                print_help()
                continue
            elif not user_input:
                continue
            
            # Process the input with the AI agent
            print("🤔 Pipeline Companion is thinking...")
            response = companion.chat(user_input)
            print(f"\n🤖 Pipeline Companion: {response}\n")
            
        except KeyboardInterrupt:
            print("\n👋 Goodbye! Happy testing!")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            logger.error(f"CLI error: {str(e)}")


def print_help():
    """Print help information."""
    help_text = """
🚀 Pipeline Companion Commands:

ANALYSIS:
• "Analyze my Glue job called [job-name]"
• "Check the status of my Lambda function [function-name]"
• "Analyze my Step Function [state-machine-arn]"

TESTING:
• "Generate tests for my pipeline"
• "Create performance tests"
• "Test schema changes"
• "Execute test suite"

OPTIMIZATION:
• "Optimize my pipeline performance"
• "Reduce my pipeline costs"
• "Set up monitoring dashboards"
• "Create automated alerts"

EXAMPLES:
• "Analyze my Glue job called data-processor"
• "Generate comprehensive tests for my ETL pipeline"
• "Optimize performance for my Lambda function"

Type your questions in natural language - I'll understand! 😊
    """
    print(help_text)


def run_web_mode(host: str = "0.0.0.0", port: int = 8000):
    """Run Pipeline Companion in web interface mode."""
    print(f"🚀 Starting Pipeline Companion web interface...")
    print(f"📱 Open your browser to: http://localhost:{port}")
    print("Press Ctrl+C to stop the server")
    
    try:
        uvicorn.run(app, host=host, port=port, log_level="info")
    except KeyboardInterrupt:
        print("\n👋 Pipeline Companion web interface stopped")


def run_demo():
    """Run Pipeline Companion demo showcasing capabilities."""
    print("🎬 Pipeline Companion Demo")
    print("=" * 40)
    print("Showcasing AI-powered AWS pipeline testing!")
    print()
    
    # Initialize Pipeline Companion
    print("🚀 Initializing Pipeline Companion...")
    companion = PipelineCompanion()
    
    # Show capabilities summary
    capabilities = companion.get_ultimate_capabilities_summary()
    print(f"\n✅ Pipeline Companion Ready!")
    print(f"🛠️ Total Tools Available: {capabilities['total_tools']}")
    
    # Check MCP server status
    mcp_status = capabilities['aws_mcp_enhancements']
    connected_servers = sum(1 for status in mcp_status.values() if status.get('status') == 'connected')
    print(f"📊 AWS MCP Servers: {connected_servers}/{len(mcp_status)} connected")
    
    if connected_servers > 0:
        print("🔥 Enhanced AWS capabilities active!")
    else:
        print("💡 MCP servers not available - using core capabilities")
    print()
    
    # Demo scenarios
    scenarios = [
        {
            "title": "🔍 Pipeline Analysis",
            "message": """I have a Glue job that processes customer data from S3, applies transformations, 
            and writes to a data warehouse. Can you analyze it and suggest comprehensive tests?""",
            "description": "Comprehensive pipeline analysis and test generation"
        },
        {
            "title": "⚡ Performance Optimization",
            "message": """My pipeline is running slow and costing too much. Help me optimize performance,
            reduce costs, and set up monitoring dashboards.""",
            "description": "Performance optimization and cost reduction"
        },
        {
            "title": "🩺 Intelligent Diagnosis",
            "message": """My Glue job is failing with memory errors. Analyze the issue, identify root causes,
            and provide specific recommendations to fix it.""",
            "description": "Failure analysis and intelligent recommendations"
        }
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"🎬 Scenario {i}: {scenario['title']}")
        print("-" * 50)
        print(f"📋 {scenario['description']}")
        print(f"\n👤 User: {scenario['message'][:100]}...")
        
        print(f"\n🤖 Pipeline Companion is analyzing...")
        time.sleep(1)  # Brief pause for effect
        
        try:
            response = companion.chat(scenario['message'])
            print(f"\n💡 Response:\n{response[:500]}...")
            if len(response) > 500:
                print("\n[Response truncated for demo - full analysis available in interactive mode]")
            
        except Exception as e:
            print(f"\n❌ Error in scenario {i}: {str(e)}")
            print("💡 This might be due to configuration - try interactive mode")
        
        if i < len(scenarios):
            print(f"\n{'='*50}")
            input("Press Enter to continue to next scenario...")
    
    print(f"\n{'='*50}")
    print("🎉 Demo completed! Pipeline Companion is ready for action!")
    print("\n💡 Try the interactive modes:")
    print("  • Web interface: python main.py --web")
    print("  • CLI mode: python main.py")


def run_analysis(pipeline_type: str, pipeline_name: str):
    """Run comprehensive pipeline analysis."""
    print(f"🔍 Analyzing {pipeline_type} pipeline: {pipeline_name}")
    print("=" * 50)
    
    companion = PipelineCompanion()
    
    print("🚀 Running comprehensive analysis...")
    result = companion.ultimate_pipeline_analysis(
        pipeline_type=pipeline_type,
        pipeline_identifier=pipeline_name
    )
    
    if result.get('status') == 'success':
        analysis = result['ultimate_analysis']
        print("\n✅ Analysis Completed!")
        print(f"📊 Components Analyzed: {len(analysis['analysis_components'])}")
        
        # Show key insights
        if 'ultimate_recommendations' in analysis:
            print("\n🎯 Key Recommendations:")
            for rec in analysis['ultimate_recommendations'][:3]:
                print(f"  • {rec}")
        
        print(f"\n💡 Full analysis results available")
    else:
        print(f"❌ Analysis failed: {result.get('error', 'Unknown error')}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Pipeline Companion - AI Agent for AWS Data Pipeline Testing",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
🚀 FEATURES:
  • AWS MCP servers for deep service insights
  • Comprehensive test generation and execution
  • Intelligent failure diagnosis and optimization
  • Web interface and CLI modes

🎯 EXAMPLES:
  python3 main.py                    # Interactive CLI mode
  python3 main.py --web              # Web interface mode
  python3 main.py --demo             # Run demo scenarios

"""
    )
    
    parser.add_argument('--web', action='store_true', help='Run in web interface mode')
    parser.add_argument('--port', type=int, default=8000, help='Port for web interface (default: 8000)')
    parser.add_argument('--demo', action='store_true', help='Run demo scenarios')

    args = parser.parse_args()

    mcp_manager = get_unified_mcp_manager()
    
    try:
        if args.demo:
            run_demo()
        elif args.web:
            run_web_mode()
        else:
            run_cli_mode()
            
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        print(f"❌ Error: {str(e)}")
        return 1
    
    mcp_manager._shutdown_servers()
    logger.info("All MCP servers shut down cleanly.")

    return 0


if __name__ == "__main__":
    exit(main())
