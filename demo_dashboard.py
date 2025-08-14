"""Quick demo script for the Interactive Dashboard features."""

import json
import os
from datetime import datetime


def create_sample_business_plan():
    """Create a sample business plan for dashboard demonstration."""
    sample_data = {
        "business_idea": "AI-Powered Food Delivery Service connecting local restaurants with customers using smart routing algorithms",
        "industry": "Technology",
        "initial_investment": 250000,
        "timestamp": datetime.now().isoformat(),
        "business_plan": {
            "executive_synthesis": {
                "executive_synthesis": "This innovative food delivery service leverages AI to optimize delivery routes and match customer preferences with local restaurants. The business shows strong growth potential with projected 5-year revenue of $2.4M and break-even by Year 2."
            }
        },
        "market_analysis": {
            "executive_summary": "The food delivery market is experiencing 15% annual growth with increasing demand for faster, more efficient services. Our AI-powered approach provides competitive advantages in delivery time and customer satisfaction.",
            "market_opportunity": {
                "analysis": "Total addressable market of $150B with local market opportunity of $500M. Key growth drivers include urbanization, busy lifestyles, and technology adoption."
            }
        },
        "financial_analysis": {
            "executive_summary": "Strong financial projections show sustainable growth with improving margins. Initial investment of $250K generates 860% ROI over 5 years.",
            "financial_projections": {
                "financial_analysis": "Detailed financial modeling shows path to profitability by Year 2 with accelerating growth thereafter.",
                "financial_metrics": {
                    "year_1": {
                        "revenue": 125000,
                        "gross_profit": 75000,
                        "net_profit": -25000,
                        "gross_margin": 60.0,
                        "net_margin": -20.0
                    },
                    "year_2": {
                        "revenue": 285000,
                        "gross_profit": 199500,
                        "net_profit": 42750,
                        "gross_margin": 70.0,
                        "net_margin": 15.0
                    },
                    "year_3": {
                        "revenue": 520000,
                        "gross_profit": 390000,
                        "net_profit": 156000,
                        "gross_margin": 75.0,
                        "net_margin": 30.0
                    },
                    "year_4": {
                        "revenue": 875000,
                        "gross_profit": 700000,
                        "net_profit": 350000,
                        "gross_margin": 80.0,
                        "net_margin": 40.0
                    },
                    "year_5": {
                        "revenue": 1350000,
                        "gross_profit": 1147500,
                        "net_profit": 607500,
                        "gross_margin": 85.0,
                        "net_margin": 45.0
                    }
                }
            },
            "funding_analysis": {
                "funding_analysis": "Seed funding of $250K covers initial development and first-year operations. Series A of $1M planned for Year 2 expansion."
            },
            "valuation_analysis": {
                "valuation_analysis": "Current valuation estimated at $2.5M with projected Year 5 valuation of $15-20M based on revenue multiples."
            }
        },
        "product_strategy": {
            "executive_summary": "Product roadmap focuses on AI algorithm development, mobile app excellence, and restaurant partner integration for superior user experience.",
            "product_strategy": {
                "product_strategy": "Three-phase approach: MVP (core delivery), Growth (AI optimization), Scale (market expansion and advanced features)."
            }
        }
    }
    
    return sample_data


def save_sample_data():
    """Save sample data for dashboard testing."""
    # Ensure output directory exists
    os.makedirs("output/reports", exist_ok=True)
    
    # Create sample data
    sample_data = create_sample_business_plan()
    
    # Save to file
    filename = f"business_plan_data_sample_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join("output/reports", filename)
    
    with open(filepath, 'w') as f:
        json.dump(sample_data, f, indent=2)
    
    return filepath


def main():
    """Main demo function."""
    print("🚀 INTERACTIVE DASHBOARD DEMO")
    print("=" * 50)
    
    # Create sample data
    print("📊 Creating sample business plan data...")
    filepath = save_sample_data()
    print(f"✅ Sample data saved to: {filepath}")
    
    print("\n📈 DASHBOARD FEATURES:")
    print("-" * 30)
    print("🎯 KPI Dashboard - Performance indicators with gauges")
    print("📊 Revenue Charts - Multi-year financial projections")  
    print("🥧 Pie Charts - Revenue and profit distributions")
    print("💰 Funding Analysis - Investment requirements")
    print("📈 Market Share - Growth projections")
    print("📋 Data Tables - Exportable financial data")
    print("💾 Export Options - Download charts and data")
    
    print("\n🚀 HOW TO USE:")
    print("-" * 20)
    print("1. Run: streamlit run dashboard_app.py")
    print("2. Open: http://localhost:8501")
    print("3. Select 'Live Demo Data' in sidebar")
    print(f"4. Choose: {os.path.basename(filepath)}")
    print("5. Explore interactive charts and graphs!")
    
    print("\n✨ DASHBOARD BENEFITS:")
    print("-" * 25)
    print("• Visual financial analysis with interactive charts")
    print("• Real-time KPI monitoring with gauges and metrics")
    print("• Multiple chart types: line, bar, pie, scatter")
    print("• Export capabilities for presentations")
    print("• Comprehensive financial data tables")
    print("• Professional business analytics")
    
    print("\n💡 TIP: Generate a real business plan first using:")
    print("   streamlit run app.py")
    print("   Then view it in the dashboard for full experience!")
    
    print(f"\n📁 Sample data location: {filepath}")


if __name__ == "__main__":
    main()
