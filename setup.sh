#!/bin/bash

echo "Multi-Agent Business Plan Generator - Setup Script"
echo "=================================================="

echo ""
echo "1. Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "2. Testing setup..."
python test_setup.py

echo ""
echo "3. Setup complete!"
echo ""
echo "Next steps:"
echo "- Make sure Ollama is installed and running"
echo "- Run: ollama pull llama3.2"
echo "- Run: streamlit run app.py (for web interface)"
echo "- Or run: python demo.py (for command line)"
