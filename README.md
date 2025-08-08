# 🤖 Pipeline Companion

**AI Agent for Autonomous AWS Data Pipeline Testing**

Pipeline Companion is an intelligent testing framework that autonomously understands pipeline logic, profiles data, and learns from past executions to generate diverse test scenarios, execute test cases, and validate transformations, performance, and data integrity.

## Features

###  **Pipeline Analysis**
- **AWS Glue Jobs**: Analyze job scripts, data catalog integration, and execution patterns
- **Lambda Functions**: Understand function logic, dependencies, and performance characteristics  
- **Step Functions**: Parse state machine definitions and execution flows
- **Automatic Discovery**: Extract data sources, transformations, and targets

###  **Intelligent Test Generation**
- **Transformation Tests**: Validate data processing logic and output accuracy
- **Data Quality Tests**: Check null handling, type validation, and duplicate detection
- **Performance Tests**: Assess scalability with large datasets and concurrent loads
- **Edge Case Tests**: Handle empty datasets, single records, and boundary conditions
- **Negative Tests**: Validate error handling and graceful failures
- **Schema Change Tests**: Ensure compatibility with evolving data structures

###  **Automated Test Execution**
- **Isolated Environments**: Execute tests in dedicated AWS resources
- **Real-time Monitoring**: Track test progress and collect detailed metrics
- **Parallel Execution**: Run multiple test scenarios simultaneously
- **Resource Management**: Automatic setup and cleanup of test infrastructure

###  **Smart Diagnostics**
- **Failure Analysis**: Identify root causes of test failures
- **Performance Insights**: Detect bottlenecks and optimization opportunities
- **Actionable Recommendations**: Suggest specific fixes and improvements
- **Learning System**: Adapt testing strategies based on historical results

##  Installation

### Prerequisites
- Python 3.8+
- AWS CLI configured with appropriate permissions
- Access to AWS Bedrock (Claude 3.7 Sonnet)
- uv package manager (for fast dependency management)

### Quick Setup
```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Navigate to project directory
cd /home/ubuntu/pipeline_companion

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt

# Configure environment variables
cp .env.template .env
# Edit .env file with your AWS configuration

# Verify everything works
python3 test_setup.py
```

##  Quick Start

### 1. Interactive CLI Mode
```bash
python3 main.py
```
Start chatting with Pipeline Companion in natural language:
```
You: Analyze my Glue job called customer-data-processor
🤖 Pipeline Companion: I'll analyze your Glue job and provide insights...
```

### 2. Web Interface
```bash
python3 main.py --web
```
Open your browser to `http://localhost:8000` for a beautiful web interface.

```

Required environment variables:
```bash
# AWS Configuration
AWS_PROFILE=your-aws-profile-name
AWS_REGION=your-preferred-aws-region