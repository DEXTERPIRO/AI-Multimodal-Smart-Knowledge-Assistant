import os
import sys

# Ensure project directory is on Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gradio as gr
from services.speech_service import speech_to_text, text_to_speech
from services.vision_service import generate_image_caption, generate_image_from_prompt
from services.rag_service import MultimodalRAGRetriever
from services.llm_service import MultimodalLLMService

# Initialize backend services
rag_retriever = MultimodalRAGRetriever()
llm_service = MultimodalLLMService()

def process_query_pipeline(text_input: str, audio_input: str, image_input):
    """Unified handler for text, speech, vision, and multimodal RAG retrieval."""
    query = text_input.strip() if text_input else ""
    
    # Process speech input if text query is blank
    if not query and audio_input:
        transcribed_text = speech_to_text(audio_input)
        if transcribed_text:
            query = transcribed_text

    if not query and image_input is None:
        return "Please enter a prompt query, record speech input, or upload an image.", None, "No knowledge base context retrieved.", None

    caption_text = ""
    if image_input is not None:
        caption_text = generate_image_caption(image_input)

    if not query and caption_text:
        query = f"Describe and provide details about this uploaded image: {caption_text}"

    # Multimodal RAG retrieval across 7 domains
    retrieved_passages = rag_retriever.retrieve_context(query)
    context_display = "\n\n".join(retrieved_passages) if retrieved_passages else "No matching knowledge base passages found."

    # LLM Intelligent Response Generation
    response_text = llm_service.generate_response(
        query=query,
        context_passages=retrieved_passages,
        caption_info=caption_text if caption_text else None
    )

    # Text-to-Speech (gTTS)
    speech_output_path = text_to_speech(response_text)

    return response_text, speech_output_path, context_display, caption_text if caption_text else None

def handle_image_generation(prompt: str, style_preset: str = ""):
    """Generates an image from a text prompt with optional style preset."""
    if not prompt or not prompt.strip():
        return None, "Please enter a prompt description for image generation."
    
    full_prompt = f"{prompt}, {style_preset}" if style_preset else prompt
    img_path = generate_image_from_prompt(full_prompt)
    
    if img_path and os.path.exists(img_path):
        return img_path, f"Artwork successfully generated for prompt: '{full_prompt}'"
    else:
        return None, "Image generation pipeline failed. Please check network connection."

# NEON_OS Multimodal Synth Custom CSS
custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Space+Mono:wght@400;700&display=swap');

:root {
    --neon-pink: #FF69B4;
    --neon-blue: #87CEEB;
    --neon-purple: #DDA0DD;
    --cyber-bg: #0a011a;
}

* {
    font-family: 'Space Mono', monospace !important;
}

h1, h2, h3, .vapor-text, .nav-btn, .brand-badge {
    font-family: 'Orbitron', sans-serif !important;
}

body, .gradio-container {
    background-color: var(--cyber-bg) !important;
    background-image:
        linear-gradient(0deg, transparent 24%, rgba(255, 105, 180, 0.08) 25%, rgba(255, 105, 180, 0.08) 26%, transparent 27%, transparent 74%, rgba(255, 105, 180, 0.08) 75%, rgba(255, 105, 180, 0.08) 76%, transparent 77%, transparent),
        linear-gradient(90deg, transparent 24%, rgba(255, 105, 180, 0.08) 25%, rgba(255, 105, 180, 0.08) 26%, transparent 27%, transparent 74%, rgba(255, 105, 180, 0.08) 75%, rgba(255, 105, 180, 0.08) 76%, transparent 77%, transparent) !important;
    background-size: 50px 50px, 50px 50px !important;
    color: #ffffff !important;
    min-height: 100vh !important;
}

/* Header Container */
.header-card {
    background: rgba(10, 1, 26, 0.9);
    backdrop-filter: blur(12px);
    border: 2px solid var(--neon-pink);
    box-shadow: 6px 6px 0px var(--neon-blue);
    border-radius: 12px;
    padding: 32px;
    margin-bottom: 28px;
}

.vapor-text {
    text-transform: uppercase;
    background: linear-gradient(180deg, var(--neon-blue) 0%, var(--neon-pink) 50%, var(--neon-purple) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 0 10px rgba(255, 105, 180, 0.4));
}

.brand-badge {
    display: inline-block;
    border: 2px solid var(--neon-blue);
    color: var(--neon-blue);
    font-size: 0.75rem;
    font-weight: 700;
    padding: 4px 12px;
    box-shadow: 3px 3px 0px var(--neon-pink);
    margin-bottom: 12px;
    text-transform: uppercase;
}

.stats-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 20px;
    padding-top: 20px;
    border-top: 1px solid rgba(135, 206, 235, 0.3);
}

.stat-item {
    display: flex;
    align-items: center;
    background: rgba(10, 1, 26, 0.8);
    border: 1px solid var(--neon-blue);
    padding: 6px 14px;
    font-size: 0.78rem;
    color: var(--neon-blue);
    box-shadow: 2px 2px 0px var(--neon-pink);
}

.status-dot {
    width: 8px;
    height: 8px;
    background: #00ff66;
    border-radius: 50%;
    margin-right: 8px;
    box-shadow: 0 0 8px #00ff66;
}

/* Pixel Box Cards */
.pixel-box {
    border: 2px solid var(--neon-blue);
    box-shadow: 5px 5px 0px var(--neon-pink);
    background: rgba(10, 1, 26, 0.85);
    backdrop-filter: blur(10px);
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
    transition: all 0.3s ease;
}

.pixel-box:hover {
    transform: translate(-3px, -3px);
    box-shadow: 8px 8px 0px var(--neon-blue);
    border-color: var(--neon-pink);
}

/* Eliminate Outer Double Borders & Dull Grey Container Blocks */
div[class*="block"], div[class*="form"], div[class*="wrap"], div[class*="gap"], fieldset {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin-bottom: 16px !important;
}

/* Single-Bordered Input Fields */
textarea, input[type="text"], .input-container {
    background: rgba(5, 1, 15, 0.95) !important;
    color: #ffffff !important;
    border: 2px solid var(--neon-blue) !important;
    box-shadow: 3px 3px 0px var(--neon-pink) !important;
    border-radius: 8px !important;
    padding: 14px !important;
    font-size: 0.9rem !important;
}

textarea::placeholder, input[type="text"]::placeholder {
    color: #87CEEB !important;
    opacity: 0.7 !important;
}

textarea:focus, input[type="text"]:focus {
    border-color: var(--neon-pink) !important;
    box-shadow: 4px 4px 0px var(--neon-blue) !important;
}

/* Labels */
label span, .gr-form label {
    color: var(--neon-blue) !important;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    margin-bottom: 8px !important;
}

/* Global Button Override - Eliminate Dull Grey Buttons */
button, .gr-button {
    background: rgba(10, 1, 26, 0.9) !important;
    border: 2px solid var(--neon-blue) !important;
    color: var(--neon-blue) !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    box-shadow: 3px 3px 0px var(--neon-pink) !important;
    transition: all 0.2s ease !important;
}

button:hover, .gr-button:hover {
    background: var(--neon-blue) !important;
    color: #0a011a !important;
    transform: translate(-2px, -2px) !important;
    box-shadow: 5px 5px 0px var(--neon-pink) !important;
}

/* Primary Action Buttons */
.action-btn button, .primary-btn button {
    background: linear-gradient(135deg, #FF69B4 0%, #87CEEB 100%) !important;
    border: 2px solid #ffffff !important;
    color: #0a011a !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 900 !important;
    font-size: 0.95rem !important;
    border-radius: 8px !important;
    padding: 14px 28px !important;
    box-shadow: 4px 4px 0px #DDA0DD !important;
    letter-spacing: 1px !important;
}

.action-btn button:hover, .primary-btn button:hover {
    background: var(--neon-pink) !important;
    color: #ffffff !important;
    transform: translate(-2px, -2px) !important;
    box-shadow: 6px 6px 0px var(--neon-blue) !important;
}

.clear-btn button {
    background: rgba(255, 105, 180, 0.15) !important;
    border: 2px solid var(--neon-pink) !important;
    color: var(--neon-pink) !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    box-shadow: 3px 3px 0px var(--neon-blue) !important;
}

.clear-btn button:hover {
    background: var(--neon-pink) !important;
    color: #0a011a !important;
}

.preset-chip button {
    background: rgba(10, 1, 26, 0.9) !important;
    border: 2px solid var(--neon-purple) !important;
    color: var(--neon-purple) !important;
    border-radius: 8px !important;
    font-size: 0.82rem !important;
    padding: 8px 16px !important;
    box-shadow: 3px 3px 0px var(--neon-blue) !important;
    transition: all 0.2s ease !important;
}

.preset-chip button:hover {
    background: var(--neon-purple) !important;
    color: #0a011a !important;
    transform: translate(-2px, -2px) !important;
}

/* Radio Choice Styling */
div[class*="radio"] label, fieldset label {
    background: rgba(10, 1, 26, 0.9) !important;
    border: 2px solid var(--neon-blue) !important;
    color: var(--neon-blue) !important;
    box-shadow: 3px 3px 0px var(--neon-pink) !important;
    border-radius: 8px !important;
    padding: 8px 14px !important;
}

/* Tabs Styling */
button[role="tab"] {
    font-family: 'Orbitron', sans-serif !important;
    color: var(--neon-blue) !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    background: transparent !important;
    border: none !important;
    padding: 10px 20px !important;
}

button[role="tab"][aria-selected="true"], button[role="tab"].selected {
    color: var(--neon-pink) !important;
    border-bottom: 3px solid var(--neon-pink) !important;
    background: rgba(255, 105, 180, 0.1) !important;
}

/* Accordion Inspectors Fix */
.accordion, div[class*="accordion"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin-top: 12px !important;
}

details {
    background: rgba(10, 1, 26, 0.9) !important;
    border: 2px solid var(--neon-blue) !important;
    box-shadow: 3px 3px 0px var(--neon-pink) !important;
    border-radius: 8px !important;
    overflow: hidden !important;
}

summary, .label-wrap {
    background: rgba(10, 1, 26, 0.95) !important;
    border: none !important;
    box-shadow: none !important;
    color: var(--neon-pink) !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    padding: 12px 16px !important;
    cursor: pointer !important;
}

details[open] summary {
    border-bottom: 1px solid rgba(135, 206, 235, 0.3) !important;
}

details .block, details div[class*="block"] {
    padding: 12px !important;
    background: transparent !important;
}

/* Terminal Console Box */
.terminal-box {
    background: #000000;
    border: 3px solid var(--neon-pink);
    box-shadow: 6px 6px 0px var(--neon-blue);
    padding: 20px;
    border-radius: 8px;
}

.terminal-header {
    display: flex;
    gap: 8px;
    margin-bottom: 12px;
}

.dot-red { width: 12px; height: 12px; background: #ff5f56; border-radius: 50%; }
.dot-yellow { width: 12px; height: 12px; background: #ffbd2e; border-radius: 50%; }
.dot-green { width: 12px; height: 12px; background: #27c93f; border-radius: 50%; }
"""

with gr.Blocks(title="NEON_OS // MULTIMODAL_OS") as demo:
    gr.HTML("""
        <div class="header-card">
            <div class="brand-badge">NEON_OS v2.4 // OPERATING SYSTEM</div>
            <div class="header-title vapor-text">MULTIMODAL INTELLIGENCE</div>
            <div class="header-desc">
                Aesthetic multi-agent synthesis operating system supporting Speech-to-Text, Text-to-Speech, 
                Vision Core Analysis, AI Art Synth, and Multimodal RAG Retrieval across 7 knowledge vaults.
            </div>
            <div class="stats-bar">
                <div class="stat-item"><span class="status-dot"></span> STATUS: ONLINE</div>
                <div class="stat-item">VAULTS: 7 DOMAINS</div>
                <div class="stat-item">SPEECH: WHISPER / GTTS</div>
                <div class="stat-item">CORE: GEMINI LLM</div>
            </div>
        </div>
    """)

    with gr.Tabs():
        with gr.TabItem("01. ASK_VOICE"):
            gr.Markdown("##### PRESET SYSTEM TEMPLATES")
            with gr.Row():
                chip1 = gr.Button("Historical Monuments & UNESCO Sites", elem_classes=["preset-chip"])
                chip2 = gr.Button("College Degrees & Campus Labs", elem_classes=["preset-chip"])
                chip3 = gr.Button("Telemedicine & Primary Care", elem_classes=["preset-chip"])
                chip4 = gr.Button("Precision Agriculture & Farming", elem_classes=["preset-chip"])

            with gr.Row():
                with gr.Column(scale=1):
                    gr.Markdown("### 01. INPUT DATA")
                    text_input = gr.Textbox(
                        label="Text Prompt / Query",
                        placeholder="Submit questions via text query or microphone voice...",
                        lines=3
                    )
                    audio_input = gr.Audio(
                        label="Voice Input (Microphone or Audio File)",
                        sources=["microphone", "upload"],
                        type="filepath"
                    )
                    image_input = gr.Image(
                        label="Visual Context Upload (Optional)",
                        type="filepath"
                    )
                    with gr.Row():
                        submit_btn = gr.Button("BOOT_SYSTEM.EXE", elem_classes=["action-btn"])
                        clear_btn = gr.Button("CLEAR_INPUTS.LOG", elem_classes=["clear-btn"])

                with gr.Column(scale=1):
                    gr.Markdown("### 02. SYNTHESIZED RESPONSE")
                    text_output = gr.Textbox(label="LLM Synthesis Response", lines=6)
                    audio_output = gr.Audio(label="Audio Output (Text-to-Speech)", type="filepath", autoplay=False)
                    
                    with gr.Accordion("RAG Knowledge Vault Inspector", open=False):
                        context_output = gr.Textbox(label="Matched Passages", lines=5)
                    
                    with gr.Accordion("Vision Core Caption Inspector", open=False):
                        caption_output = gr.Textbox(label="Generated Image Caption", lines=3)

            # Template Chip Handlers
            chip1.click(fn=lambda: "What historical monuments, UNESCO sites, and ancient architectural conservation details are documented?", outputs=text_input)
            chip2.click(fn=lambda: "Explain college undergraduate degrees, semester schedules, and campus library facilities.", outputs=text_input)
            chip3.click(fn=lambda: "What primary medical care, preventative diagnostics, and telemedicine services are available?", outputs=text_input)
            chip4.click(fn=lambda: "How does precision farming, organic soil enrichment, and crop monitoring work?", outputs=text_input)

            submit_btn.click(
                fn=process_query_pipeline,
                inputs=[text_input, audio_input, image_input],
                outputs=[text_output, audio_output, context_output, caption_output]
            )
            clear_btn.click(
                fn=lambda: ("", None, None, "", None, "", ""),
                inputs=None,
                outputs=[text_input, audio_input, image_input, text_output, audio_output, context_output, caption_output]
            )

        with gr.TabItem("02. ART_SYNTH"):
            gr.Markdown("### 03. ART_SYNTH ENGINE")
            gr.Markdown("Generative dynamic artwork from descriptive text prompts.")
            
            with gr.Row():
                style_chip1 = gr.Button("Ancient Taj Mahal Sunset", elem_classes=["preset-chip"])
                style_chip2 = gr.Button("Smart Agriculture Drone View", elem_classes=["preset-chip"])
                style_chip3 = gr.Button("University Glass Library", elem_classes=["preset-chip"])

            with gr.Row():
                with gr.Column(scale=1):
                    prompt_input = gr.Textbox(
                        label="Prompt Description",
                        placeholder="e.g., Ancient historical monument surrounded by lush green gardens, photorealistic, 4k",
                        lines=3
                    )
                    style_preset = gr.Radio(
                        choices=["Photorealistic 4K", "Digital Concept Art", "Architectural Render", "Fine Art Painting"],
                        value="Photorealistic 4K",
                        label="Style Preset"
                    )
                    gen_btn = gr.Button("SYNTHESIZE_ART.EXE", elem_classes=["action-btn"])
                    gen_status = gr.Markdown("")
                with gr.Column(scale=1):
                    gen_image_output = gr.Image(label="Generated Output Artwork")

            style_chip1.click(fn=lambda: "Ancient Taj Mahal reflecting in calm waters at golden sunset hour", outputs=prompt_input)
            style_chip2.click(fn=lambda: "Autonomous smart agriculture crop drone inspecting lush vertical farm", outputs=prompt_input)
            style_chip3.click(fn=lambda: "Modern glass university campus library surrounded by glowing autumn trees at dusk", outputs=prompt_input)

            gen_btn.click(
                fn=handle_image_generation,
                inputs=[prompt_input, style_preset],
                outputs=[gen_image_output, gen_status]
            )

        with gr.TabItem("03. SYSTEM_CONSOLE"):
            gr.HTML("""
            <div class="terminal-box">
                <div class="terminal-header">
                    <div class="dot-red"></div>
                    <div class="dot-yellow"></div>
                    <div class="dot-green"></div>
                    <span style="margin-left: 12px; font-size: 0.75rem; color: #FF69B4; font-weight: bold;">SYSTEM_LOG_OUTPUT:8080</span>
                </div>
                <div style="font-family: 'Space Mono', monospace; color: #00ff66; font-size: 0.88rem; line-height: 1.8;">
                    <p>[SYS_BOOT] initializing multimodal knowledge synthesizer...</p>
                    <p>[NETWORK] connecting to decentralized inference nodes...</p>
                    <p>[AUTH] user identified as ADMIN_RETRO_TECH</p>
                    <p>[AGENT_01] ready for voice synthesis</p>
                    <p>[AGENT_02] vision provider GEMINI initialized (LATENCY: 7.7s)</p>
                    <p>[AGENT_03] diffusion provider POLLINATIONS ready</p>
                </div>
            </div>

            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-top: 24px;">
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#FF69B4;">01. EDUCATION</span>
                    <h3 style="color: #87CEEB; margin: 6px 0;">College</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">Degrees, semester schedules, admissions, academic research, and campus laboratory facilities.</p>
                </div>
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#87CEEB;">02. TRAVEL</span>
                    <h3 style="color: #FF69B4; margin: 6px 0;">Tourism</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">Leisure travel, ecotourism, heritage trails, regional culinary experiences, and destination itineraries.</p>
                </div>
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#DDA0DD;">03. WELLNESS</span>
                    <h3 style="color: #DDA0DD; margin: 6px 0;">Healthcare</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">Primary medical care, preventative wellness, diagnostics, and modern telemedicine services.</p>
                </div>
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#87CEEB;">04. FARMING</span>
                    <h3 style="color: #87CEEB; margin: 6px 0;">Agriculture</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">Crop cultivation, precision farming technologies, livestock management, organic soil, and irrigation systems.</p>
                </div>
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#FF69B4;">05. ARCHIVE</span>
                    <h3 style="color: #FF69B4; margin: 6px 0;">Library</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">Digital e-books, physical book collections, research journals, and catalog classification tools.</p>
                </div>
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#DDA0DD;">06. CULTURE</span>
                    <h3 style="color: #DDA0DD; margin: 6px 0;">Museums</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">Art galleries, artifact preservation, exhibition curation, and guided educational tours.</p>
                </div>
                <div class="pixel-box">
                    <span style="font-family:'Orbitron'; font-size:0.75rem; color:#87CEEB;">07. HERITAGE</span>
                    <h3 style="color: #87CEEB; margin: 6px 0;">Historical Monuments</h3>
                    <p style="color: #cbd5e1; font-size: 0.88rem;">UNESCO World Heritage sites, ancient forts, architectural conservation, and heritage tourism.</p>
                </div>
            </div>
            """)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", css=custom_css, inbrowser=True)
