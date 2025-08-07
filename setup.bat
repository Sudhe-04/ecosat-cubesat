@echo off
REM EcoSat Quick Setup Script for Windows

echo 🛰️  EcoSat Project Setup
echo ========================

REM Check Python version
echo 🐍 Checking Python version...
python --version

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv ecosat_env

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call ecosat_env\Scripts\activate.bat

REM Install requirements
echo 📥 Installing Python packages...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Run deployment
echo 🚀 Running EcoSat deployment...
python deploy.py

echo ✅ Setup complete!
echo 💡 To activate environment: ecosat_env\Scripts\activate.bat
pause
