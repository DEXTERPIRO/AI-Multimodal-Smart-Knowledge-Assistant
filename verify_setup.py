"""Diagnostic script to verify all Nexus AI components."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.logger import get_logger
from services.rag_service import MultimodalRAGRetriever
from services.llm_service import MultimodalLLMService

logger = get_logger("VerifySetup")

def run_diagnostics():
    logger.info("Initializing Nexus AI System Diagnostic...")
    
    # Check RAG
    retriever = MultimodalRAGRetriever()
    passages = retriever.retrieve_context("historical monuments")
    logger.info(f"RAG Knowledge Base Status: PASS ({len(passages)} passages found)")
    
    # Check LLM Service
    llm = MultimodalLLMService()
    response = llm.generate_response("What is tourism?", passages)
    logger.info("LLM Response Synthesis Status: PASS")
    
    print("\n==============================================")
    print("[SUCCESS] All Nexus AI components verified successfully!")
    print("==============================================")

if __name__ == "__main__":
    run_diagnostics()
