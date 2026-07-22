import os
import datetime
import requests
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def get_realtime_date_api() -> str:
    """Fetches real-time live date from free TimeAPI REST endpoint with system fallback."""
    try:
        resp = requests.get("https://timeapi.io/api/Time/current/zone?timeZone=UTC", timeout=3)
        if resp.status_code == 200:
            data = resp.json()
            year = data.get("year")
            month = data.get("month")
            day = data.get("day")
            if year and month and day:
                dt = datetime.date(year, month, day)
                return dt.strftime("%B %d, %Y")
    except Exception as e:
        print(f"Time API notice: {e}")
    return datetime.datetime.now().strftime("%B %d, %Y")

# Helper to load .env file if present
def load_env_file():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env_path = os.path.join(base_dir, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    if k.strip() not in os.environ:
                        os.environ[k.strip()] = v.strip()

load_env_file()

try:
    import google.generativeai as genai
    HAS_GEMINI = True
except ImportError:
    HAS_GEMINI = False

class MultimodalLLMService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY", "")
        self.model = None
        if self.api_key and HAS_GEMINI:
            try:
                genai.configure(api_key=self.api_key)
                for model_name in ['gemini-3.5-flash', 'gemini-flash-latest', 'gemini-2.0-flash', 'gemini-1.5-flash']:
                    try:
                        self.model = genai.GenerativeModel(model_name)
                        break
                    except Exception:
                        continue
            except Exception as e:
                print(f"Gemini config notice: {e}")
                self.model = None

    def generate_response(self, query: str, context_passages: list = None, caption_info: str = None) -> str:
        """Synthesizes intelligent response across multi-domain knowledge bases."""
        context_str = "\n---\n".join(context_passages) if context_passages else "No specific domain context retrieved."
        current_live_date = get_realtime_date_api()
        
        prompt = f"""You are a Universal AI Multimodal Assistant capable of answering ANY question accurately on any topic, subject, or domain (including Science, History, Technology, Sports, Mathematics, Arts, General Knowledge, and specialized domains).
Current Live Date: {current_live_date}.

User Query: {query}
Retrieved Knowledge Base Context:
{context_str}

{"Image Context Caption: " + caption_info if caption_info else ""}

Instructions:
1. Provide a direct, highly accurate, clear, and comprehensive answer to the user's question.
2. Answer any topic or question asked by the user with high precision.
3. If Knowledge Base Context is present, integrate relevant details into your response."""

        if self.model:
            try:
                response = self.model.generate_content(prompt)
                if response and response.text:
                    return response.text.strip()
            except Exception as e:
                print(f"Gemini API fallback ({e})")

        # Universal fallback response
        if context_passages:
            summary = "\n\n".join([p.strip() for p in context_passages])
            return f"**AI Multimodal Assistant Response:**\n\n{summary}"
        else:
            return f"**AI Multimodal Assistant Response:**\n\nRegarding '{query}': Our AI system processes general knowledge and specialized domain data to provide comprehensive, accurate answers."
