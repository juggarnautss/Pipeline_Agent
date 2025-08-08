"""
Web interface for Pipeline Companion using FastAPI.
"""

import json
from typing import Dict, Any, List
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
import uvicorn

from agents.orchestrator import AgentOrchestrator as PipelineCompanion
from utils.logger import setup_logger

logger = setup_logger(__name__)

# Initialize the Pipeline Companion agent
companion = PipelineCompanion()

# FastAPI app
app = FastAPI(
    title="Pipeline Companion",
    description="AI Agent for Autonomous AWS Data Pipeline Testing",
    version="0.1.0"
)

# Pydantic models for API
class ChatMessage(BaseModel):
    message: str

class PipelineAnalysisRequest(BaseModel):
    pipeline_type: str
    pipeline_name: str
    include_runs: bool = True

class TestGenerationRequest(BaseModel):
    pipeline_analysis: Dict[str, Any]
    test_types: List[str] = ["transformation", "data_quality", "performance", "edge_cases", "negative"]

class TestExecutionRequest(BaseModel):
    test_suite: Dict[str, Any]
    execution_config: Dict[str, Any] = None

# Store for background tasks and results
task_results = {}

@app.get("/", response_class=HTMLResponse)
async def home():
    """Serve the main web interface."""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Pipeline Companion 🤖</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                flex-direction: column;
            }
            
            .header {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                padding: 1rem 2rem;
                border-bottom: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .header h1 {
                color: white;
                font-size: 2rem;
                font-weight: 300;
            }
            
            .header p {
                color: rgba(255, 255, 255, 0.8);
                margin-top: 0.5rem;
            }
            
            .container {
                flex: 1;
                display: flex;
                max-width: 1200px;
                margin: 2rem auto;
                gap: 2rem;
                padding: 0 2rem;
                width: 100%;
            }
            
            .chat-panel, .info-panel {
                background: rgba(255, 255, 255, 0.95);
                border-radius: 15px;
                padding: 2rem;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                backdrop-filter: blur(10px);
            }
            
            .chat-panel {
                flex: 2;
                display: flex;
                flex-direction: column;
            }
            
            .info-panel {
                flex: 1;
            }
            
            .chat-messages {
                flex: 1;
                overflow-y: auto;
                margin-bottom: 1rem;
                padding: 1rem;
                background: #f8f9fa;
                border-radius: 10px;
                min-height: 400px;
                max-height: 500px;
            }
            
            .message {
                margin-bottom: 1rem;
                padding: 1rem;
                border-radius: 10px;
                max-width: 80%;
            }
            
            .user-message {
                background: #007bff;
                color: white;
                margin-left: auto;
            }
            
            .bot-message {
                background: #e9ecef;
                color: #333;
            }
            
            .chat-input {
                display: flex;
                gap: 1rem;
            }
            
            .chat-input input {
                flex: 1;
                padding: 1rem;
                border: 2px solid #e9ecef;
                border-radius: 10px;
                font-size: 1rem;
                outline: none;
                transition: border-color 0.3s;
            }
            
            .chat-input input:focus {
                border-color: #007bff;
            }
            
            .chat-input button {
                padding: 1rem 2rem;
                background: #007bff;
                color: white;
                border: none;
                border-radius: 10px;
                cursor: pointer;
                font-size: 1rem;
                transition: background-color 0.3s;
            }
            
            .chat-input button:hover {
                background: #0056b3;
            }
            
            .feature-card {
                background: #f8f9fa;
                padding: 1.5rem;
                border-radius: 10px;
                margin-bottom: 1rem;
                border-left: 4px solid #007bff;
            }
            
            .feature-card h3 {
                color: #333;
                margin-bottom: 0.5rem;
                font-size: 1.1rem;
            }
            
            .feature-card p {
                color: #666;
                font-size: 0.9rem;
                line-height: 1.4;
            }
            
            .quick-actions {
                display: flex;
                flex-direction: column;
                gap: 0.5rem;
                margin-top: 1rem;
            }
            
            .quick-action {
                padding: 0.8rem;
                background: #e9ecef;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                text-align: left;
                transition: background-color 0.3s;
                font-size: 0.9rem;
            }
            
            .quick-action:hover {
                background: #dee2e6;
            }
            
            .loading {
                display: none;
                text-align: center;
                color: #666;
                font-style: italic;
            }
            
            @media (max-width: 768px) {
                .container {
                    flex-direction: column;
                    margin: 1rem auto;
                    padding: 0 1rem;
                }
                
                .header {
                    padding: 1rem;
                }
                
                .header h1 {
                    font-size: 1.5rem;
                }
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🤖 Pipeline Companion</h1>
            <p>Your AI assistant for autonomous AWS data pipeline testing</p>
        </div>
        
        <div class="container">
            <div class="chat-panel">
                <h2>💬 Chat with Pipeline Companion</h2>
                <div class="chat-messages" id="chatMessages">
                    <div class="message bot-message">
                        <strong>Pipeline Companion:</strong> Hi there! 👋 I'm your AI assistant for AWS data pipeline testing. 
                        I can help you analyze Glue jobs, Lambda functions, and Step Functions, then generate and execute comprehensive test suites.
                        <br><br>
                        What would you like to test today?
                    </div>
                </div>
                <div class="loading" id="loading">🤔 Pipeline Companion is thinking...</div>
                <div class="chat-input">
                    <input type="text" id="messageInput" placeholder="Ask me about your pipelines..." onkeypress="handleKeyPress(event)">
                    <button onclick="sendMessage()">Send</button>
                </div>
            </div>
            
            <div class="info-panel">
                <h2>🚀 What I Can Do</h2>
                
                <div class="feature-card">
                    <h3>🔍 Pipeline Analysis</h3>
                    <p>Analyze AWS Glue jobs, Lambda functions, and Step Functions to understand their structure and logic.</p>
                </div>
                
                <div class="feature-card">
                    <h3>🧪 Test Generation</h3>
                    <p>Create comprehensive test scenarios including transformation, data quality, performance, and edge cases.</p>
                </div>
                
                <div class="feature-card">
                    <h3>⚡ Test Execution</h3>
                    <p>Execute tests in isolated AWS environments with detailed monitoring and reporting.</p>
                </div>
                
                <div class="feature-card">
                    <h3>🩺 Smart Diagnostics</h3>
                    <p>Analyze failures, identify root causes, and suggest specific fixes and improvements.</p>
                </div>
                
                <h3>💡 Quick Actions</h3>
                <div class="quick-actions">
                    <button class="quick-action" onclick="sendQuickMessage('Analyze my Glue job called data-processor')">
                        Analyze a Glue job
                    </button>
                    <button class="quick-action" onclick="sendQuickMessage('Generate tests for my Lambda function')">
                        Generate Lambda tests
                    </button>
                    <button class="quick-action" onclick="sendQuickMessage('Check the status of my Step Function')">
                        Check Step Function status
                    </button>
                    <button class="quick-action" onclick="sendQuickMessage('Help me test schema changes')">
                        Test schema changes
                    </button>
                    <button class="quick-action" onclick="sendQuickMessage('What are best practices for pipeline testing?')">
                        Get testing best practices
                    </button>
                </div>
            </div>
        </div>
        
        <script>
            function handleKeyPress(event) {
                if (event.key === 'Enter') {
                    sendMessage();
                }
            }
            
            function sendQuickMessage(message) {
                document.getElementById('messageInput').value = message;
                sendMessage();
            }
            
            async function sendMessage() {
                const input = document.getElementById('messageInput');
                const message = input.value.trim();
                
                if (!message) return;
                
                // Add user message to chat
                addMessage(message, 'user');
                input.value = '';
                
                // Show loading
                document.getElementById('loading').style.display = 'block';
                
                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({ message: message })
                    });
                    
                    const data = await response.json();
                    
                    // Hide loading
                    document.getElementById('loading').style.display = 'none';
                    
                    if (response.ok) {
                        addMessage(data.response, 'bot');
                    } else {
                        addMessage('Sorry, I encountered an error: ' + data.detail, 'bot');
                    }
                } catch (error) {
                    document.getElementById('loading').style.display = 'none';
                    addMessage('Sorry, I had trouble connecting. Please try again.', 'bot');
                }
            }
            
            function addMessage(text, sender) {
                const messagesDiv = document.getElementById('chatMessages');
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${sender}-message`;
                
                if (sender === 'user') {
                    messageDiv.innerHTML = `<strong>You:</strong> ${text}`;
                } else {
                    messageDiv.innerHTML = `<strong>Pipeline Companion:</strong> ${text.replace(/\\n/g, '<br>')}`;
                }
                
                messagesDiv.appendChild(messageDiv);
                messagesDiv.scrollTop = messagesDiv.scrollHeight;
            }
        </script>
    </body>
    </html>
    """

@app.post("/chat")
async def chat(message: ChatMessage):
    """Chat endpoint for conversational interface."""
    try:
        logger.info(f"Received chat message: {message.message[:100]}...")
        
        # Use the Pipeline Companion agent to process the message
        response = companion.chat(message.message)
        
        return {"response": response}
        
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze")
async def analyze_pipeline(request: PipelineAnalysisRequest):
    """Analyze a specific pipeline."""
    try:
        logger.info(f"Analyzing {request.pipeline_type} pipeline: {request.pipeline_name}")
        
        result = companion._analyze_pipeline(
            request.pipeline_type,
            request.pipeline_name,
            include_runs=request.include_runs
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Analysis error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-tests")
async def generate_tests(request: TestGenerationRequest):
    """Generate test cases based on pipeline analysis."""
    try:
        logger.info("Generating test cases")
        
        result = companion._generate_tests(
            request.pipeline_analysis,
            request.test_types
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Test generation error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/execute-tests")
async def execute_tests(request: TestExecutionRequest, background_tasks: BackgroundTasks):
    """Execute test suite (background task)."""
    try:
        logger.info("Starting test execution")
        
        # Generate task ID
        import uuid
        task_id = str(uuid.uuid4())
        
        # Store initial task status
        task_results[task_id] = {
            "status": "running",
            "started_at": "now",
            "progress": 0
        }
        
        # Add background task
        background_tasks.add_task(
            execute_tests_background,
            task_id,
            request.test_suite,
            request.execution_config
        )
        
        return {"task_id": task_id, "status": "started"}
        
    except Exception as e:
        logger.error(f"Test execution error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/test-status/{task_id}")
async def get_test_status(task_id: str):
    """Get status of test execution."""
    if task_id not in task_results:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task_results[task_id]

@app.get("/pipeline-status/{pipeline_type}/{pipeline_name}")
async def get_pipeline_status(pipeline_type: str, pipeline_name: str):
    """Get current status of a pipeline."""
    try:
        result = companion._get_pipeline_status(pipeline_type, pipeline_name)
        return result
        
    except Exception as e:
        logger.error(f"Status check error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

async def execute_tests_background(task_id: str, test_suite: Dict[str, Any], execution_config: Dict[str, Any]):
    """Background task for test execution."""
    try:
        # Update status
        task_results[task_id]["status"] = "executing"
        task_results[task_id]["progress"] = 10
        
        # Execute tests
        result = companion._execute_tests(test_suite, execution_config)
        
        # Update final status
        task_results[task_id].update({
            "status": "completed",
            "progress": 100,
            "result": result,
            "completed_at": "now"
        })
        
    except Exception as e:
        task_results[task_id].update({
            "status": "failed",
            "error": str(e),
            "completed_at": "now"
        })

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Pipeline Companion"}

if __name__ == "__main__":
    logger.info("Starting Pipeline Companion web interface")
    uvicorn.run(app, host="0.0.0.0", port=8000)
