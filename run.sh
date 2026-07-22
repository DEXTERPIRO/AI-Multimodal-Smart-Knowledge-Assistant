#!/bin/bash
echo "===================================================="
echo "Starting AI Multimodal Smart Knowledge Assistant..."
echo "===================================================="

if [ ! -d "venv" ]; then
    echo "Creating Python Virtual Environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing Dependencies..."
    pip install --quiet --disable-pip-version-check -r requirements.txt
else
    source venv/bin/activate
fi

echo "Launching Application..."
python app.py
