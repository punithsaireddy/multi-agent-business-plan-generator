"""Command-line demo script for the Multi-Agent Business Plan Generator."""

import sys
import os
import json
from datetime import datetime

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.workflow.business_plan_workflow import create_business_plan_workflow
from src.utils.llm_wrapper import get_available_models


def print_banner():
    """Print application banner."""
    print("=" * 80)
    print("🚀 MULTI-AGENT BUSINESS PLAN GENERATOR")
    print("   Powered by LangGraph, LangChain, and Ollama")
    print("=" * 80)
    print()


def check_ollama_setup():
    """Check if Ollama is properly set up."""
    print("🔍 Checking Ollama setup...")
    
    available_models = get_available_models()
    if not available_models:
        print("❌ Error: No Ollama models found!")
        print("\n📋 Setup Instructions:")
        print("1. Install Ollama from https://ollama.ai")
        print("2. Run: ollama pull llama3.2")
        print("3. Start Ollama: ollama serve")
        print("4. Re-run this demo")
        return False
    
    print(f"✅ Found {len(available_models)} available models:")
    for i, model in enumerate(available_models, 1):
        print(f"   {i}. {model}")
    print()
    return True


def get_user_input():
    """Get business idea and industry from user."""
    print("📝 BUSINESS IDEA INPUT")
    print("-" * 40)
    
    # Get business idea
    print("Please describe your business idea in detail:")
    business_idea = input("> ").strip()
    
    while len(business_idea) < 20:
        print("❌ Please provide a more detailed description (at least 20 characters):")
        business_idea = input("> ").strip()
    
    print()
    
    # Get industry
    industries = [
        "Technology", "Healthcare", "Finance", "Retail", "Manufacturing",
        "Energy", "Automotive", "Food & Beverage", "Education", "Real Estate"
    ]
    
    print("Select your industry:")
    for i, industry in enumerate(industries, 1):
        print(f"   {i}. {industry}")
    
    while True:
        try:
            choice = int(input("Enter choice (1-10): ").strip())
            if 1 <= choice <= len(industries):
                industry = industries[choice - 1]
                break
            else:
                print("❌ Please enter a number between 1 and 10")
        except ValueError:
            print("❌ Please enter a valid number")
    
    print()
    
    # Get initial investment
    print("Enter initial investment amount ($):")
    while True:
        try:
            investment_str = input("$ ").strip().replace(",", "")
            initial_investment = float(investment_str)
            if initial_investment > 0:
                break
            else:
                print("❌ Investment amount must be greater than 0")
        except ValueError:
            print("❌ Please enter a valid number")
    
    return business_idea, industry, initial_investment


def select_model():
    """Let user select which model to use."""
    available_models = get_available_models()
    
    if len(available_models) == 1:
        model = available_models[0]
        print(f"🤖 Using model: {model}")
        return model
    
    print("🤖 Select AI model:")
    for i, model in enumerate(available_models, 1):
        print(f"   {i}. {model}")
    
    while True:
        try:
            choice = int(input(f"Enter choice (1-{len(available_models)}): ").strip())
            if 1 <= choice <= len(available_models):
                model = available_models[choice - 1]
                break
            else:
                print(f"❌ Please enter a number between 1 and {len(available_models)}")
        except ValueError:
            print("❌ Please enter a valid number")
    
    print(f"✅ Selected model: {model}")
    print()
    return model


def run_demo():
    """Run the complete demo."""
    print_banner()
    
    # Check setup
    if not check_ollama_setup():
        return
    
    # Get user inputs
    business_idea, industry, initial_investment = get_user_input()
    model = select_model()
    
    # Display summary
    print("📋 GENERATION SUMMARY")
    print("-" * 40)
    print(f"Business Idea: {business_idea[:100]}{'...' if len(business_idea) > 100 else ''}")
    print(f"Industry: {industry}")
    print(f"Initial Investment: ${initial_investment:,.2f}")
    print(f"AI Model: {model}")
    print()
    
    # Confirm generation
    confirm = input("Proceed with business plan generation? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ Generation cancelled.")
        return
    
    print("\n🚀 Starting business plan generation...")
    print("=" * 60)
    
    try:
        # Create workflow and generate plan
        workflow = create_business_plan_workflow(model)
        result = workflow.generate_business_plan(business_idea, industry, initial_investment)
        
        print("=" * 60)
        
        # Check results
        if "error" in result:
            print(f"❌ Generation failed: {result['error']}")
            return
        
        # Display results summary
        print("📊 GENERATION RESULTS")
        print("-" * 40)
        print(f"Status: {result.get('workflow_status', 'Unknown')}")
        
        if result.get('errors'):
            print(f"Warnings: {len(result['errors'])}")
            for error in result['errors']:
                print(f"   ⚠️ {error}")
        
        # PDF path
        pdf_path = result.get('pdf_path', '')
        if pdf_path and os.path.exists(pdf_path):
            print(f"📄 PDF Generated: {pdf_path}")
        else:
            print("📄 PDF: Not generated")
        
        # Save JSON results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_path = f"output/reports/business_plan_data_{timestamp}.json"
        os.makedirs(os.path.dirname(json_path), exist_ok=True)
        
        with open(json_path, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"📊 JSON Data: {json_path}")
        
        print("\n🎉 Business plan generation completed successfully!")
        
        # Show executive summary if available
        if result.get('business_plan', {}).get('executive_synthesis'):
            print("\n📋 EXECUTIVE SUMMARY")
            print("-" * 40)
            exec_summary = result['business_plan']['executive_synthesis'].get('executive_synthesis', '')
            # Truncate for console display
            if len(exec_summary) > 500:
                exec_summary = exec_summary[:500] + "..."
            print(exec_summary)
        
        print(f"\n📁 All files saved in: output/reports/")
        print("💡 Tip: Run 'streamlit run app.py' for a better viewing experience!")
        
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        print("\n💡 Troubleshooting tips:")
        print("1. Ensure Ollama is running: ollama serve")
        print("2. Check model is available: ollama list")
        print("3. Try a different model if available")


def main():
    """Main function."""
    try:
        run_demo()
    except KeyboardInterrupt:
        print("\n\n❌ Demo interrupted by user.")
    except Exception as e:
        print(f"\n❌ Demo failed: {str(e)}")


if __name__ == "__main__":
    main()
