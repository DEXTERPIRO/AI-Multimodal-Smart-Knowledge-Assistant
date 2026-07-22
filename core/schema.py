"""Data schemas for Nexus AI Platform."""
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class MultimodalRequest:
    text_query: str = ""
    audio_path: Optional[str] = None
    image_path: Optional[str] = None

@dataclass
class MultimodalResponse:
    text_answer: str
    audio_path: Optional[str] = None
    retrieved_context: str = ""
    image_caption: Optional[str] = None
