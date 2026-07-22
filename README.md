# ⚡ NEON_OS: Multimodal Intelligence Operating System v2.4

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://python.org)
[![Gradio 6.0](https://img.shields.io/badge/Gradio-6.0-orange?style=for-the-badge&logo=gradio)](https://gradio.app)
[![Gemini 3.5 Flash](https://img.shields.io/badge/LLM-Gemini%203.5%20Flash-purple?style=for-the-badge&logo=google)](https://ai.google.dev)
[![STT / TTS](https://img.shields.io/badge/Audio-Whisper%20%2F%20gTTS-green?style=for-the-badge)](https://github.com/openai/whisper)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

An aesthetic, multi-agent **Multimodal Intelligence Operating System** supporting **Speech-to-Text**, **Text-to-Speech**, **Vision Core Analysis**, **AI Art Synthesis**, and **Multimodal RAG Knowledge Retrieval** powered by **Gemini 3.5 Flash** and real-time **Free REST Time API**.

---

## 🚀 Key Functional Modules

### 🎤 Module 1 – Text & Speech Processing
* **Text Input**: Interactive query interface for universal knowledge reasoning.
* **Speech Input (STT)**: Real-time microphone recording and audio transcription using Speech-to-Text (`Whisper`).
* **Text Response**: High-precision answer synthesis using **Gemini 3.5 Flash** (`gemini-3.5-flash`).
* **Speech Response (TTS)**: Automatic conversion of text answers into spoken audio files using Google Text-to-Speech (`gTTS`).

### 👁️ Module 2 – Vision & Artwork Synthesis
* **Image Upload**: Upload visual context files (`.png`, `.jpg`, `.webp`) for multimodal analysis.
* **Image Captioning**: Computer vision captioning engine generating semantic descriptions and metadata.
* **AI Image Generation**: Generates 4K photorealistic artwork and digital concepts from natural language prompts (`PIL Synthesis Engine`).

### 🌐 Module 3 – Universal Knowledge & Real-Time REST Integration
* **Free REST Time API**: Live dynamic real-time date injection via `https://timeapi.io/api/Time/current/zone?timeZone=UTC`.
* **Universal Knowledge Synthesis**: Answers questions accurately across any subject or domain including Mathematics, Science, Technology, Sports, World History, and 7 specialized Knowledge Base Repositories.

---

## 🏛️ Knowledge Base Domain Vaults

1. **College & Academics**: Degrees, semester schedules, admissions, labs, and library facilities.
2. **Tourism & Travel**: Ecotourism, heritage trails, itineraries, and culinary travel destinations.
3. **Healthcare**: Primary care, wellness diagnostics, telemedicine, and electronic medical records.
4. **Agriculture & Agritech**: Precision farming, crop monitoring, livestock, and organic soil enrichment.
5. **Library & Archives**: Digital e-books, physical book collections, research journals, and cataloging.
6. **Museums & Culture**: Art galleries, artifact preservation, exhibition curation, and guided tours.
7. **Historical Monuments**: UNESCO World Heritage sites, ancient forts, architectural conservation.
---

## ⚡ Quick Start Guide

### 🚀 One-Click Windows Launch
Simply double-click `run.bat`!
```cmd
run.bat
```
> `run.bat` automatically sets up the Python virtual environment (`venv`), installs all required dependencies, and opens `http://127.0.0.1:7880` in your default browser.

### 🐧 Linux / macOS Launch
```bash
chmod +x run.sh
./run.sh
```

---

## ⚙️ Manual Setup Instructions

### 1. Clone & Setup Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Configuration (`.env`)
Create or edit `.env` in the project root directory:
```env
# Google Gemini API Key for cloud LLM reasoning (Gemini 3.5 Flash)
GEMINI_API_KEY=your_gemini_api_key_here

# Gradio Interface Host Settings
GRADIO_SERVER_NAME=127.0.0.1
GRADIO_SERVER_PORT=7880
```

### 4. Launch Application
```bash
python app.py
```
Open `http://127.0.0.1:7880` in your web browser.

---

## 🧪 Unit Test Verification

To run the automated pipeline test suite:
```bash
python -m unittest tests/test_pipeline.py
```
Expected output:
```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.304s

OK
```

---

## 📁 Project Directory Map

```text
for 1/
├── app.py                     # Main Gradio NEON_OS Cyber Application
├── run.bat                    # One-click Windows quiet starter script
├── run.sh                     # One-click Linux/macOS quiet starter script
├── requirements.txt           # Python package dependencies
├── .env                       # Environment variables & API key settings
├── .env.example               # Template configuration file
├── README.md                  # Complete project documentation
├── data/
│   └── multimodal_kb.txt      # Multi-domain RAG knowledge base dataset
├── services/
│   ├── speech_service.py      # Speech-to-Text (STT) & Text-to-Speech (TTS)
│   ├── vision_service.py      # Image captioning & 4K artwork synthesis
│   ├── rag_service.py         # Knowledge base passage retriever
│   └── llm_service.py         # Gemini 3.5 Flash synthesis engine & TimeAPI
├── core/
│   └── logger.py              # Application logger module
└── tests/
    └── test_pipeline.py       # Automated unit test suite
```

---

## 🛡️ License

Distributed under the **MIT License**. Free for research, commercial, and personal use.
