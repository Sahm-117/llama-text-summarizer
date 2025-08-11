# LLaMA Text Summarizer - FastAPI Backend
# Created by: Olamide (Sahm-117)
# Created on: 2025-08-11
# Purpose: AI text summarization service using local LLaMA model via Ollama

from fastapi import FastAPI, Form, HTTPException
import requests
import json
from typing import Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="LLaMA Text Summarizer API",
    description="Text summarization service using local LLaMA model",
    version="1.0.0"
)

# Configuration
OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama2"  # Can be changed to gemma2:2b or other available models

def check_ollama_service():
    """Check if Ollama service is running"""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def get_available_models():
    """Get list of available models from Ollama"""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            data = response.json()
            models = [model.get("name", "") for model in data.get("models", [])]
            return models
    except requests.exceptions.RequestException:
        pass
    return []

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "LLaMA Text Summarizer API is running"}

@app.get("/health")
async def health_check():
    """Detailed health check including Ollama service status"""
    ollama_running = check_ollama_service()
    available_models = get_available_models() if ollama_running else []
    
    return {
        "status": "healthy" if ollama_running else "degraded",
        "ollama_service": "running" if ollama_running else "not running",
        "available_models": available_models,
        "default_model": DEFAULT_MODEL
    }

@app.post("/summarize/")
async def summarize_text(text: str = Form(...), model: Optional[str] = Form(None)):
    """
    Summarize input text using LLaMA model via Ollama
    
    Args:
        text: The text to summarize (required)
        model: Optional model name (defaults to DEFAULT_MODEL)
    
    Returns:
        JSON response with summary or error message
    """
    # Input validation
    if not text or len(text.strip()) < 10:
        raise HTTPException(
            status_code=400, 
            detail="Text must be at least 10 characters long"
        )
    
    if len(text) > 10000:  # Limit text length to prevent overload
        raise HTTPException(
            status_code=400, 
            detail="Text is too long. Maximum 10,000 characters allowed"
        )
    
    # Check Ollama service
    if not check_ollama_service():
        raise HTTPException(
            status_code=503, 
            detail="Ollama service is not running. Please start Ollama first."
        )
    
    # Determine which model to use
    selected_model = model if model else DEFAULT_MODEL
    available_models = get_available_models()
    
    if available_models and selected_model not in available_models:
        logger.warning(f"Model {selected_model} not found. Available models: {available_models}")
        # Use first available model if default not found
        if available_models:
            selected_model = available_models[0]
            logger.info(f"Using fallback model: {selected_model}")
        else:
            raise HTTPException(
                status_code=503,
                detail="No models available. Please pull a model first using 'ollama pull <model_name>'"
            )
    
    # Prepare request to Ollama
    ollama_request = {
        "model": selected_model,
        "prompt": f"Please provide a concise summary of the following text. Focus on the main points and key information:\n\n{text.strip()}",
        "stream": False,
        "options": {
            "temperature": 0.3,  # Lower temperature for more consistent summaries
            "top_p": 0.9,
            "max_tokens": 500   # Limit summary length
        }
    }
    
    try:
        logger.info(f"Sending request to Ollama with model: {selected_model}")
        
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json=ollama_request,
            timeout=60  # 60 second timeout
        )
        
        if response.status_code != 200:
            logger.error(f"Ollama API error: {response.status_code} - {response.text}")
            raise HTTPException(
                status_code=response.status_code,
                detail=f"Error from Ollama API: {response.text}"
            )
        
        result = response.json()
        summary = result.get("response", "").strip()
        
        if not summary:
            raise HTTPException(
                status_code=500,
                detail="Model returned empty response"
            )
        
        logger.info("Successfully generated summary")
        
        return {
            "summary": summary,
            "model_used": selected_model,
            "input_length": len(text),
            "summary_length": len(summary),
            "status": "success"
        }
        
    except requests.exceptions.Timeout:
        logger.error("Ollama API timeout")
        raise HTTPException(
            status_code=504,
            detail="Model response timeout. The text might be too long or the model is overloaded."
        )
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Request error: {str(e)}")
        raise HTTPException(
            status_code=503,
            detail="Error communicating with Ollama service"
        )
    
    except json.JSONDecodeError:
        logger.error("Invalid JSON response from Ollama")
        raise HTTPException(
            status_code=502,
            detail="Invalid response from Ollama service"
        )
    
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )

if __name__ == "__main__":
    import uvicorn
    print("Starting LLaMA Text Summarizer API...")
    print(f"Ollama service check: {'✓' if check_ollama_service() else '✗'}")
    print(f"Available models: {get_available_models()}")
    uvicorn.run(app, host="0.0.0.0", port=8000)