#!/bin/bash

# Task Manager Backend Setup Script

echo "================================"
echo "Task Manager Backend Setup"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "Error: Python is not installed or not in PATH"
    exit 1
fi

echo "✓ Python is installed"

# Check if virtual environment exists
if [ ! -d "py-env" ]; then
    echo "Creating virtual environment..."
    python -m venv py-env
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source py-env/bin/activate

# Install/upgrade dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirement.txt

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    echo "⚠ Please update .env with your database credentials"
fi

echo ""
echo "================================"
echo "Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Update .env file with your PostgreSQL credentials"
echo "2. Run: docker-compose up -d (to start PostgreSQL)"
echo "3. Run: python main.py (to start the server)"
echo "4. Visit: http://localhost:8000/docs"
echo ""
