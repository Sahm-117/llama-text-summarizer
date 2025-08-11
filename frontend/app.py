# LLaMA Text Summarizer - Streamlit Frontend
# Created by: Olamide (Sahm-117)
# Created on: 2025-08-11
# Purpose: User interface for AI text summarization service

import streamlit as st
import requests
import json
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="LLaMA Text Summarizer",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Configuration
BACKEND_URL = "http://localhost:8000"

def check_backend_health():
    """Check if the FastAPI backend is running and healthy"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        if response.status_code == 200:
            return True, response.json()
    except requests.exceptions.RequestException:
        pass
    return False, None

def summarize_text(text, model=None):
    """Send text to backend for summarization"""
    try:
        data = {"text": text}
        if model:
            data["model"] = model
            
        response = requests.post(
            f"{BACKEND_URL}/summarize/",
            data=data,
            timeout=120  # 2 minute timeout
        )
        
        if response.status_code == 200:
            return True, response.json()
        else:
            error_detail = "Unknown error"
            try:
                error_data = response.json()
                error_detail = error_data.get("detail", error_detail)
            except:
                error_detail = response.text
            return False, {"error": f"Server error ({response.status_code}): {error_detail}"}
            
    except requests.exceptions.Timeout:
        return False, {"error": "Request timeout. The text might be too long or the server is busy."}
    except requests.exceptions.RequestException as e:
        return False, {"error": f"Connection error: {str(e)}"}
    except Exception as e:
        return False, {"error": f"Unexpected error: {str(e)}"}

def main():
    # Header
    st.title("🦙 LLaMA Text Summarizer")
    st.markdown("**AI-powered text summarization using locally hosted LLaMA model**")
    
    # Created by watermark
    st.markdown("---")
    st.markdown("*Created by: Olamide (Sahm-117) | " + datetime.now().strftime("%Y-%m-%d") + "*")
    st.markdown("---")
    
    # Sidebar for system status and configuration
    with st.sidebar:
        st.header("⚙️ System Status")
        
        # Check backend health
        health_placeholder = st.empty()
        
        with st.spinner("Checking system status..."):
            is_healthy, health_data = check_backend_health()
        
        if is_healthy:
            health_placeholder.success("✅ Backend service is running")
            
            with st.expander("📊 Service Details"):
                st.json(health_data)
            
            # Model selection if multiple models available
            available_models = health_data.get("available_models", [])
            if available_models:
                selected_model = st.selectbox(
                    "🤖 Select Model:",
                    options=["default"] + available_models,
                    help="Choose which AI model to use for summarization"
                )
            else:
                selected_model = "default"
                st.warning("⚠️ No models found. Using default configuration.")
        else:
            health_placeholder.error("❌ Backend service is not available")
            selected_model = "default"
            st.error("Please ensure the FastAPI backend is running on port 8000")
            st.code("cd backend && python main.py")
        
        st.markdown("---")
        st.header("📋 Instructions")
        st.markdown("""
        1. **Enter text** in the main area
        2. **Click Summarize** to process
        3. **Review** the generated summary
        4. **Adjust model** if needed
        """)
        
        st.markdown("---")
        st.header("ℹ️ About")
        st.markdown("""
        This tool uses a locally hosted LLaMA model via Ollama to generate 
        text summaries. All processing happens on your local machine for 
        privacy and security.
        """)
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📝 Input Text")
        
        # Text input options
        input_method = st.radio(
            "Input method:",
            ["Type text", "Upload file"],
            horizontal=True
        )
        
        user_text = ""
        
        if input_method == "Type text":
            user_text = st.text_area(
                "Enter your text here:",
                height=300,
                placeholder="Paste or type the text you want to summarize...",
                help="Enter the text you want to summarize. Minimum 10 characters, maximum 10,000 characters."
            )
        else:
            uploaded_file = st.file_uploader(
                "Choose a text file",
                type=['txt', 'md'],
                help="Upload a .txt or .md file to summarize"
            )
            
            if uploaded_file is not None:
                try:
                    user_text = str(uploaded_file.read(), "utf-8")
                    st.text_area("File content preview:", value=user_text[:500] + "..." if len(user_text) > 500 else user_text, height=200, disabled=True)
                except Exception as e:
                    st.error(f"Error reading file: {str(e)}")
        
        # Character count
        if user_text:
            char_count = len(user_text)
            word_count = len(user_text.split())
            
            if char_count < 10:
                st.warning(f"⚠️ Text too short: {char_count} characters (minimum: 10)")
            elif char_count > 10000:
                st.error(f"❌ Text too long: {char_count} characters (maximum: 10,000)")
            else:
                st.info(f"📊 Characters: {char_count:,} | Words: {word_count:,}")
        
        # Summarize button
        summarize_button = st.button(
            "🚀 Summarize Text",
            type="primary",
            disabled=not user_text or len(user_text.strip()) < 10 or len(user_text) > 10000 or not is_healthy,
            use_container_width=True
        )
    
    with col2:
        st.header("📄 Summary")
        
        if summarize_button and user_text:
            summary_placeholder = st.empty()
            
            with summary_placeholder.container():
                st.info("🔄 Generating summary...")
                progress_bar = st.progress(0)
                
                # Simulate progress while waiting for response
                for i in range(10):
                    time.sleep(0.1)
                    progress_bar.progress((i + 1) * 10)
                
                # Get summary from backend
                model_param = selected_model if selected_model != "default" else None
                success, result = summarize_text(user_text, model_param)
                
                progress_bar.progress(100)
                
            summary_placeholder.empty()
            
            if success:
                st.success("✅ Summary generated successfully!")
                
                # Display summary
                summary_text = result.get("summary", "")
                st.markdown("### Summary:")
                st.markdown(f'<div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-left: 5px solid #1f77b4;">{summary_text}</div>', unsafe_allow_html=True)
                
                # Summary statistics
                with st.expander("📊 Summary Statistics"):
                    col_stat1, col_stat2 = st.columns(2)
                    
                    with col_stat1:
                        st.metric("Input Length", f"{result.get('input_length', 0):,} chars")
                        st.metric("Summary Length", f"{result.get('summary_length', 0):,} chars")
                    
                    with col_stat2:
                        compression_ratio = (1 - result.get('summary_length', 0) / result.get('input_length', 1)) * 100
                        st.metric("Compression", f"{compression_ratio:.1f}%")
                        st.metric("Model Used", result.get('model_used', 'Unknown'))
                
                # Copy to clipboard button
                if st.button("📋 Copy Summary", use_container_width=True):
                    st.code(summary_text, language=None)
                    st.success("Summary ready to copy!")
                
            else:
                st.error("❌ Error generating summary")
                st.error(result.get("error", "Unknown error occurred"))
                
                # Show troubleshooting tips
                with st.expander("🔧 Troubleshooting"):
                    st.markdown("""
                    **Common issues:**
                    - Backend service not running (start with `python backend/main.py`)
                    - Ollama service not running (start with `ollama serve`)
                    - No models available (download with `ollama pull llama2`)
                    - Text too long or short (10-10,000 characters)
                    """)
        
        elif not is_healthy:
            st.warning("⚠️ Cannot generate summary - backend service unavailable")
            st.markdown("""
            **To fix this:**
            1. Start the FastAPI backend: `python backend/main.py`
            2. Ensure Ollama is running: `ollama serve`
            3. Download a model: `ollama pull llama2`
            """)
        
        else:
            st.info("👈 Enter text in the left panel and click 'Summarize Text' to get started!")
    
    # Footer
    st.markdown("---")
    st.markdown("*This application runs entirely on your local machine for privacy and security.*")

if __name__ == "__main__":
    main()