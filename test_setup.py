"""Test script to validate the setup of the Multi-Agent Business Plan Generator."""

import sys
import os
import traceback

def test_imports():
    """Test if all required packages can be imported."""
    print("🔍 Testing package imports...")
    
    required_packages = [
        ('langchain', 'langchain'),
        ('langgraph', 'langgraph'),
        ('requests', 'requests'),
        ('pandas', 'pandas'),
        ('numpy', 'numpy'),
        ('matplotlib', 'matplotlib'),
        ('reportlab', 'reportlab'),
        ('streamlit', 'streamlit'),
        ('yfinance', 'yfinance')
    ]
    
    missing_packages = []
    
    for package_name, import_name in required_packages:
        try:
            __import__(import_name)
            print(f"  ✅ {package_name}")
        except ImportError as e:
            print(f"  ❌ {package_name}: {str(e)}")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("✅ All packages imported successfully!")
        return True


def test_ollama_connection():
    """Test connection to Ollama."""
    print("\n🔍 Testing Ollama connection...")
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        
        if response.status_code == 200:
            models = response.json().get("models", [])
            if models:
                print("✅ Ollama is running and has models:")
                for model in models[:3]:  # Show first 3 models
                    print(f"  - {model['name']}")
                return True
            else:
                print("⚠️ Ollama is running but no models found")
                print("Run: ollama pull llama3.2")
                return False
        else:
            print(f"❌ Ollama responded with status: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama")
        print("Ensure Ollama is running: ollama serve")
        return False
    except Exception as e:
        print(f"❌ Error testing Ollama: {str(e)}")
        return False


def test_project_structure():
    """Test if project structure is correct."""
    print("\n🔍 Testing project structure...")
    
    required_files = [
        'config.py',
        'llm_wrapper.py', 
        'data_sources.py',
        'app.py',
        'demo.py',
        'agents/market_analyst.py',
        'agents/finance_expert.py',
        'agents/product_manager.py',
        'synthesis/synthesis_node.py',
        'synthesis/pdf_generator.py',
        'workflow/business_plan_workflow.py'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path}")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n❌ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("✅ All required files found!")
        return True


def test_output_directories():
    """Test if output directories exist or can be created."""
    print("\n🔍 Testing output directories...")
    
    directories = [
        'output',
        'output/charts',
        'output/reports',
        'templates'
    ]
    
    for directory in directories:
        try:
            os.makedirs(directory, exist_ok=True)
            print(f"  ✅ {directory}")
        except Exception as e:
            print(f"  ❌ {directory}: {str(e)}")
            return False
    
    print("✅ All output directories ready!")
    return True


def test_basic_functionality():
    """Test basic functionality of core components."""
    print("\n🔍 Testing basic functionality...")
    
    try:
        # Test LLM wrapper
        from llm_wrapper import OllamaWrapper, get_available_models
        
        models = get_available_models()
        if not models:
            print("  ⚠️ No models available for testing")
            return False
        
        print(f"  ✅ LLM wrapper - found {len(models)} models")
        
        # Test data sources
        from data_sources import MarketDataCollector, FinancialDataCollector
        
        market_collector = MarketDataCollector()
        financial_collector = FinancialDataCollector()
        print("  ✅ Data collectors initialized")
        
        # Test a simple data collection
        industry_data = market_collector.get_industry_overview("technology")
        if "industry" in industry_data:
            print("  ✅ Market data collection working")
        else:
            print("  ⚠️ Market data collection returned unexpected format")
        
        # Test agents (just initialization)
        from agents.market_analyst import MarketAnalystAgent
        from agents.finance_expert import FinanceExpertAgent
        from agents.product_manager import ProductManagerAgent
        
        if models:
            market_agent = MarketAnalystAgent(models[0])
            finance_agent = FinanceExpertAgent(models[0])
            product_agent = ProductManagerAgent(models[0])
            print("  ✅ All agents initialized successfully")
        
        print("✅ Basic functionality test passed!")
        return True
        
    except Exception as e:
        print(f"  ❌ Functionality test failed: {str(e)}")
        traceback.print_exc()
        return False


def run_comprehensive_test():
    """Run all tests."""
    print("🚀 MULTI-AGENT BUSINESS PLAN GENERATOR - SETUP TEST")
    print("=" * 60)
    
    tests = [
        ("Package Imports", test_imports),
        ("Ollama Connection", test_ollama_connection),
        ("Project Structure", test_project_structure),
        ("Output Directories", test_output_directories),
        ("Basic Functionality", test_basic_functionality)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with error: {str(e)}")
            results.append((test_name, False))
    
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS")
    print("-" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print("-" * 60)
    print(f"Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Run: streamlit run app.py")
        print("2. Or run: python demo.py")
    else:
        print("\n⚠️ Some tests failed. Please fix the issues above.")
        
        if not results[1][1]:  # Ollama test failed
            print("\n💡 Quick fix for Ollama:")
            print("1. Install: https://ollama.ai")
            print("2. Run: ollama serve")
            print("3. Run: ollama pull llama3.2")
    
    return passed == total


if __name__ == "__main__":
    success = run_comprehensive_test()
    sys.exit(0 if success else 1)
