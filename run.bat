@echo off
echo ====================================================
echo Starting AI Multimodal Smart Knowledge Assistant...
echo ====================================================

if not exist venv (
    echo Creating Python Virtual Environment...
    python -m venv venv
    echo Activating Virtual Environment...
    call venv\Scripts\activate.bat
    echo Installing Dependencies...
    pip install --quiet --disable-pip-version-check -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

echo Launching Application...
python app.py

pause
