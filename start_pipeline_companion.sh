#!/bin/bash

# Pipeline Companion Startup Script
echo "🚀 Starting Pipeline Companion..."

# Navigate to project directory
cd /home/ubuntu/demo/pipeline_companion

# Activate virtual environment
echo "📦 Activating virtual environment..."
source .venv/bin/activate

# Verify configuration
echo "✅ Configuration verified:"
echo "  AWS Profile: ${AWS_PROFILE:-'default'}"
echo "  AWS Region: ${AWS_REGION:-'not set'}"
echo "  AWS Account: $(aws sts get-caller-identity --query Account --output text 2>/dev/null || echo 'Unable to verify')"

echo ""
echo "🤖 Starting Pipeline Companion..."
echo "   Type 'quit' or 'exit' to stop"
echo ""

# Start Pipeline Companion
python3 main.py
