"""Unit test suite for Nexus AI Multimodal Platform."""
import os
import unittest
from services.rag_service import MultimodalRAGRetriever
from services.vision_service import generate_image_caption
from services.speech_service import text_to_speech

class TestNexusPipeline(unittest.TestCase):
    
    def test_rag_retrieval(self):
        retriever = MultimodalRAGRetriever()
        results = retriever.retrieve_context("college and library")
        self.assertTrue(len(results) > 0)

    def test_image_captioning(self):
        caption = generate_image_caption(None)
        self.assertIn("No image provided", caption)

    def test_tts(self):
        audio_path = text_to_speech("Test audio synthesis")
        if audio_path:
            self.assertTrue(os.path.exists(audio_path))

if __name__ == "__main__":
    unittest.main()
