# 🦙 LLaMA Text Summarizer

**Created by**: Olamide (Sahm-117)  
**Created on**: 2025-08-11  
**Purpose**: Learning project - AI text summarization using locally hosted LLaMA model via Ollama

A full-stack AI application that uses the LLaMA model (via Ollama) to summarize text. Features a **FastAPI backend** and a **Streamlit frontend** with a clean, user-friendly interface.

## 🏗️ Architecture

- **Backend**: FastAPI with comprehensive error handling and model fallback
- **Frontend**: Streamlit with modern UI and real-time status monitoring  
- **AI Model**: Local LLaMA/Gemma model via Ollama (privacy-focused)
- **Architecture**: Clean separation of concerns with REST API

## ✨ Features

### Backend (FastAPI)
- ✅ Health check endpoints with model discovery
- ✅ Input validation and sanitization  
- ✅ Comprehensive error handling with meaningful messages
- ✅ Model fallback system (if specified model unavailable)
- ✅ Request timeout handling and rate limiting
- ✅ Detailed logging and monitoring
- ✅ OpenAPI documentation (auto-generated)

### Frontend (Streamlit)
- ✅ Modern, responsive UI with sidebar configuration
- ✅ Real-time backend health monitoring
- ✅ Multiple input methods (typing or file upload)
- ✅ Character/word counting with validation
- ✅ Model selection (when multiple models available)
- ✅ Summary statistics and compression ratio
- ✅ Progress indicators and loading states
- ✅ Copy-to-clipboard functionality
- ✅ Built-in troubleshooting guide

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ 
- [Ollama](https://ollama.com) installed and running

### 1. Clone and Setup
```bash
git clone <your-repo-url>
cd llama-text-summarizer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup Ollama and Model
```bash
# Start Ollama service (if not already running)
ollama serve

# Download a model (choose one based on your system resources)
ollama pull llama2        # ~3.8GB, better quality
# OR
ollama pull gemma2:2b     # ~1.6GB, faster, good for testing
```

### 3. Start the Application

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
# Server will run on http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend  
streamlit run app.py
# UI will open in browser at http://localhost:8501
```

### 4. Using the Application
1. Open http://localhost:8501 in your browser
2. Check that the system status shows "✅ Backend service is running" 
3. Enter or upload text (10-10,000 characters)
4. Select a model (if multiple available)
5. Click "🚀 Summarize Text" 
6. Review the generated summary and statistics

## 📁 Project Structure

```
llama-text-summarizer/
│
├── backend/
│   └── main.py              # FastAPI server with AI integration
├── frontend/  
│   └── app.py               # Streamlit UI application
├── venv/                    # Virtual environment
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── cleanup.sh              # Resource cleanup script
```

## 🔧 Configuration

### Backend Configuration
Edit `backend/main.py` to modify:
- `OLLAMA_BASE_URL`: Ollama service URL (default: http://localhost:11434)
- `DEFAULT_MODEL`: Default model name (default: llama2)
- Request timeouts, text length limits, model parameters

### Model Selection
The application automatically detects available models and provides fallback options:
- If specified model unavailable → uses first available model
- If no models available → shows helpful error message
- Supports any Ollama-compatible model

## 🛠️ API Documentation

### Backend Endpoints

**GET /** - Basic health check  
**GET /health** - Detailed system status including available models  
**POST /summarize/** - Main text summarization endpoint

#### Summarize Endpoint
```bash
curl -X POST "http://localhost:8000/summarize/" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "text=Your text to summarize here&model=llama2"
```

**Response:**
```json
{
  "summary": "Generated summary text...",
  "model_used": "llama2",
  "input_length": 1245,
  "summary_length": 287,
  "status": "success"
}
```

## 🔍 Troubleshooting

### Common Issues

**❌ Backend service not available**
```bash
cd backend && python main.py
```

**❌ Ollama service not running**
```bash
ollama serve
```

**❌ No models available**
```bash
# Download a model
ollama pull llama2
# OR for faster testing
ollama pull gemma2:2b
```

**❌ Model response timeout**
- Try a smaller model (gemma2:2b)
- Reduce input text length
- Check system resources (RAM/CPU)

**❌ Connection errors**
- Verify ports 8000 and 8501 are available
- Check firewall settings
- Ensure all services started in correct order

### Performance Tips
- **For testing**: Use `gemma2:2b` (smaller, faster)
- **For quality**: Use `llama2` or `llama3` (larger, better results) 
- **Memory usage**: Monitor RAM usage with larger models
- **Response time**: Longer texts take more time to process

## 🧹 Cleanup

Run the cleanup script to remove all installed components:
```bash
./cleanup.sh
```

This will:
- Stop all services (Ollama, FastAPI, Streamlit)
- Remove the virtual environment
- Uninstall Ollama (optional)
- Remove downloaded models

## ⚠️ Important Notes

- **Privacy**: All processing happens locally on your machine
- **Resource usage**: LLaMA models require significant RAM (4GB+ recommended)
- **Internet**: Only required for initial setup and model downloads
- **Security**: No data is sent to external services

## 🛡️ Security Features

- Input validation and sanitization
- Request rate limiting
- Timeout handling to prevent resource exhaustion
- No external API calls during operation
- Local-only processing for data privacy

## 📊 Performance Metrics

Typical performance on M1/M2 MacBook:
- **llama2**: 3-8 tokens/second, high quality summaries
- **gemma2:2b**: 8-15 tokens/second, good quality summaries

Memory usage:
- **llama2**: ~4-6GB RAM
- **gemma2:2b**: ~2-3GB RAM

## 🤝 Contributing

This is a learning/demonstration project. Feel free to:
- Experiment with different models
- Modify the UI/UX
- Add new features (batch processing, different output formats)
- Optimize performance

---

*Created as a technical assessment/learning project. All code includes proper error handling, logging, and security considerations.*