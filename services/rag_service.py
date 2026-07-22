"""Multimodal RAG Knowledge Base Retrieval Service."""
import os
import re
from typing import List
from core.logger import get_logger

logger = get_logger("RAGService")

class MultimodalRAGRetriever:
    def __init__(self, kb_path: str = None):
        if kb_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            kb_path = os.path.join(base_dir, "data", "multimodal_kb.txt")
        self.kb_path = kb_path
        self.passages = self._load_passages()

    def _load_passages(self) -> List[str]:
        if os.path.exists(self.kb_path):
            try:
                with open(self.kb_path, "r", encoding="utf-8") as f:
                    content = f.read()
                raw_passages = [p.strip() for p in content.split("\n\n") if p.strip()]
                if raw_passages:
                    return raw_passages
            except Exception as e:
                logger.warning(f"Could not read knowledge base file: {e}")
        
        # Default fallback passages across the 7 domains
        return [
            "[Domain: College] College and university institutions offer higher education undergraduate and postgraduate degree programs, research opportunities, structured semester schedules, state-of-the-art laboratory infrastructure, and comprehensive campus library facilities.",
            "[Domain: Tourism] Tourism involves travel for recreation, leisure, cultural immersion, or business purposes. Popular travel options include ecotourism, heritage trails, scenic itineraries, and guided city excursions.",
            "[Domain: Healthcare] Healthcare services encompass primary medical care, preventative wellness screening, specialized treatments, emergency diagnostics, and modern telemedicine services.",
            "[Domain: Agriculture] Agriculture involves crop cultivation, precision farming technologies, livestock management, organic soil enrichment, and sustainable water irrigation systems.",
            "[Domain: Library] Libraries serve as knowledge repositories offering access to physical book collections, digital e-books, scholarly research journals, and archival documents.",
            "[Domain: Museums] Museums collect, preserve, exhibit, and interpret objects of artistic, historical, cultural, or scientific significance.",
            "[Domain: Historical Monuments] Historical monuments are heritage sites, architectural wonders, ancient forts, and UNESCO World Heritage structures preserved to commemorate cultural heritage."
        ]

    def retrieve_context(self, query: str, top_k: int = 2) -> List[str]:
        """Retrieves top matching context passages for a given query."""
        if not query or not query.strip():
            return []

        query_terms = set(re.findall(r'[a-zA-Z]+|\d+', query.lower()))
        scored_passages = []

        for passage in self.passages:
            passage_lower = passage.lower()
            score = sum(1 for term in query_terms if term in passage_lower and len(term) >= 2)
            scored_passages.append((score, passage))

        scored_passages.sort(key=lambda x: x[0], reverse=True)
        matching = [passage for score, passage in scored_passages if score > 0]
        
        if matching:
            return matching[:top_k]
        return []
