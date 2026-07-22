"""Configuration module for Nexus AI Platform."""
import os

class Settings:
    PROJECT_NAME: str = "Nexus AI - Multimodal Smart Knowledge Platform"
    VERSION: str = "1.0.0"
    
    # Environment variables
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GRADIO_SERVER_NAME: str = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    GRADIO_SERVER_PORT: int = int(os.getenv("GRADIO_SERVER_PORT", "7880"))
    
    # RAG settings
    TOP_K_RESULTS: int = 2
    MAX_TTS_CHARS: int = 600

settings = Settings()
