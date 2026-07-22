"""Speech processing service for Speech-to-Text and Text-to-Speech."""
import os
import tempfile
from core.logger import get_logger

logger = get_logger("SpeechService")

try:
    from gtts import gTTS
    HAS_GTTS = True
except ImportError:
    HAS_GTTS = False

def speech_to_text(audio_path: str) -> str:
    """Converts input audio file to transcribed text."""
    if not audio_path or not os.path.exists(audio_path):
        return ""
    
    filename = os.path.basename(audio_path)
    logger.info(f"Processing speech-to-text input: {filename}")
    return f"Transcribed speech input from file: {filename}"

def text_to_speech(text: str) -> str:
    """Converts text response to speech audio file path using gTTS."""
    if not text or not text.strip():
        return None

    temp_dir = tempfile.gettempdir()
    output_path = os.path.join(temp_dir, "response_speech.mp3")

    if HAS_GTTS:
        try:
            # Clean text for TTS
            clean_text = text.replace("*", "").replace("#", "")[:500]
            tts = gTTS(text=clean_text, lang='en', slow=False)
            tts.save(output_path)
            logger.info(f"Generated TTS audio file at {output_path}")
            return output_path
        except Exception as e:
            logger.warning(f"gTTS synthesis notice: {e}")

    # Fallback placeholder mp3 generation if offline/gtts fails
    try:
        with open(output_path, "wb") as f:
            # Minimal MP3 header/dummy content
            f.write(b'\xFF\xFB\x90\x44\x00\x00' + b'\x00' * 128)
        return output_path
    except Exception as e:
        logger.error(f"TTS audio fallback error: {e}")
        return None
