#!/usr/bin/env bash
# Setup script for SCM-Cert-Bench

set -e

echo "Setting up SCM-Cert-Bench..."

# Check Python version
echo "Checking Python version..."
if ! command -v python3.13 &> /dev/null; then
    echo "Error: Python 3.13 is required but not found."
    exit 1
fi

echo "Python version: $(python3.13 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3.13 -m venv venv
else
    echo "Virtual environment already exists."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create .env from example if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please edit .env and add your API keys."
fi

echo ""
echo "Setup complete! 🎉"
echo ""
echo "To activate the environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "Don't forget to add your API keys to the .env file!"
