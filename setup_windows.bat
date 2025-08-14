@echo off
echo Multi-Agent Business Plan Generator - Windows Setup
echo ================================================

echo.
echo 1. Installing Python dependencies...
pip install -r requirements.txt

echo.
echo 2. Testing setup...
python test_setup.py

echo.
echo 3. Setup complete!
echo.
echo Next steps:
echo - Make sure Ollama is installed and running
echo - Run: ollama pull llama3.2
echo - Run: streamlit run app.py (for main interface)
echo - Run: streamlit run dashboard_app.py (for analytics dashboard)
echo - Or run: python demo.py (for command line)

pause
