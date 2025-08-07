#!/bin/bash
# EcoSat Quick Setup Script for Unix/Linux/macOS

echo "🛰️  EcoSat Project Setup"
echo "========================"

# Check Python version
echo "🐍 Checking Python version..."
python3 --version

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv ecosat_env

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source ecosat_env/bin/activate

# Install requirements
echo "📥 Installing Python packages..."
pip install --upgrade pip
pip install -r requirements.txt

# Run deployment
echo "🚀 Running EcoSat deployment..."
python3 deploy.py

echo "✅ Setup complete!"
echo "💡 To activate environment: source ecosat_env/bin/activate"
