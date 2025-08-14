"""Finance Expert Agent for creating financial projections and analysis."""

from typing import Dict, Any, List, Tuple
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.utils.llm_wrapper import OllamaWrapper
from src.utils.data_sources import FinancialDataCollector


class FinanceExpertAgent:
    """Agent specialized in financial modeling and projections."""
    
    def __init__(self, model_name: str = "llama3.2"):
        self.llm = OllamaWrapper(model_name)
        self.data_collector = FinancialDataCollector()
        self.agent_role = """You are a senior financial analyst and CFO with expertise in:
        - Financial modeling and projections
        - Startup and business valuation
        - Investment analysis and funding strategies
        - Risk assessment and mitigation
        - Cash flow management
        - Financial planning and budgeting
        
        Your responses should be quantitative, realistic, and based on industry benchmarks."""
    
    def create_financial_projections(self, business_idea: str, industry: str, 
                                   initial_investment: float = 100000) -> Dict[str, Any]:
        """Create 5-year financial projections."""
        try:
            # Get industry benchmarks
            benchmarks = self.data_collector.get_market_benchmarks(industry)
            
            # Generate revenue projections
            revenue_projections = self._generate_revenue_projections(
                business_idea, industry, initial_investment, benchmarks
            )
            
            # Generate expense projections
            expense_projections = self._generate_expense_projections(
                revenue_projections, benchmarks
            )
            
            # Calculate key metrics
            financial_metrics = self._calculate_financial_metrics(
                revenue_projections, expense_projections
            )
            
            # Generate analysis
            prompt = f"""
            Analyze these 5-year financial projections for: {business_idea}
            Industry: {industry}
            Initial Investment: ${initial_investment:,.2f}
            
            Revenue Projections: {json.dumps(revenue_projections, indent=2)}
            Expense Projections: {json.dumps(expense_projections, indent=2)}
            Key Metrics: {json.dumps(financial_metrics, indent=2)}
            Industry Benchmarks: {json.dumps(benchmarks, indent=2)}
            
            Please provide:
            1. Financial Projections Summary
            2. Key Assumptions Analysis
            3. Revenue Growth Strategy
            4. Cost Structure Optimization
            5. Profitability Timeline
            6. Cash Flow Analysis
            7. Break-even Analysis
            8. Investment Requirements
            9. Financial Risk Assessment
            10. Recommendations for Financial Management
            
            Focus on realistic projections and actionable financial insights.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "financial_analysis": analysis,
                "revenue_projections": revenue_projections,
                "expense_projections": expense_projections,
                "financial_metrics": financial_metrics,
                "industry_benchmarks": benchmarks,
                "initial_investment": initial_investment,
                "timestamp": datetime.now().isoformat(),
                "agent": "Finance Expert"
            }
            
        except Exception as e:
            return {
                "error": f"Financial projections failed: {str(e)}",
                "agent": "Finance Expert",
                "timestamp": datetime.now().isoformat()
            }
    
    def analyze_funding_requirements(self, business_idea: str, industry: str,
                                   financial_projections: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze funding requirements and strategies."""
        try:
            funding_landscape = self.data_collector.get_funding_landscape(industry)
            
            prompt = f"""
            Analyze funding requirements for: {business_idea}
            Industry: {industry}
            
            Financial Projections: {json.dumps(financial_projections.get('financial_metrics', {}), indent=2)}
            Funding Landscape: {json.dumps(funding_landscape, indent=2)}
            
            Please provide:
            1. Total Funding Requirements by Stage
            2. Funding Timeline and Milestones
            3. Recommended Funding Sources:
               - Bootstrap potential
               - Angel investment
               - Venture capital
               - Alternative funding
            4. Valuation Estimates by Stage
            5. Equity Dilution Analysis
            6. Use of Funds Breakdown
            7. Investor Pitch Highlights
            8. Financial Milestones for Fundraising
            9. Risk Factors for Investors
            10. Exit Strategy Considerations
            
            Provide specific recommendations for funding strategy.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "funding_analysis": analysis,
                "funding_landscape": funding_landscape,
                "financial_projections": financial_projections,
                "timestamp": datetime.now().isoformat(),
                "agent": "Finance Expert"
            }
            
        except Exception as e:
            return {
                "error": f"Funding analysis failed: {str(e)}",
                "agent": "Finance Expert",
                "timestamp": datetime.now().isoformat()
            }
    
    def create_business_valuation(self, business_idea: str, financial_projections: Dict[str, Any],
                                industry: str) -> Dict[str, Any]:
        """Create business valuation analysis."""
        try:
            benchmarks = self.data_collector.get_market_benchmarks(industry)
            
            # Calculate valuation estimates
            valuation_estimates = self._calculate_valuation_estimates(
                financial_projections, benchmarks
            )
            
            prompt = f"""
            Create a business valuation analysis for: {business_idea}
            Industry: {industry}
            
            Financial Projections: {json.dumps(financial_projections.get('financial_metrics', {}), indent=2)}
            Valuation Estimates: {json.dumps(valuation_estimates, indent=2)}
            Industry Benchmarks: {json.dumps(benchmarks, indent=2)}
            
            Please provide:
            1. Valuation Methodology Overview
            2. DCF Analysis Summary
            3. Market Multiple Analysis
            4. Comparable Company Analysis
            5. Revenue Multiple Approach
            6. Asset-Based Valuation
            7. Risk-Adjusted Valuation
            8. Valuation Range and Scenarios
            9. Key Value Drivers
            10. Valuation Risks and Limitations
            
            Provide realistic valuation ranges and key assumptions.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "valuation_analysis": analysis,
                "valuation_estimates": valuation_estimates,
                "financial_projections": financial_projections,
                "industry_benchmarks": benchmarks,
                "timestamp": datetime.now().isoformat(),
                "agent": "Finance Expert"
            }
            
        except Exception as e:
            return {
                "error": f"Valuation analysis failed: {str(e)}",
                "agent": "Finance Expert",
                "timestamp": datetime.now().isoformat()
            }
    
    def _generate_revenue_projections(self, business_idea: str, industry: str,
                                    initial_investment: float, benchmarks: Dict[str, Any]) -> Dict[str, Any]:
        """Generate 5-year revenue projections."""
        try:
            # Base revenue calculation
            year1_revenue = initial_investment * 0.5  # Conservative start
            growth_rate = benchmarks.get('avg_revenue_growth', 0.15)
            
            projections = {}
            for year in range(1, 6):
                if year == 1:
                    revenue = year1_revenue
                else:
                    # Decreasing growth rate over time
                    adjusted_growth = growth_rate * (0.9 ** (year - 2))
                    revenue = projections[f"year_{year-1}"] * (1 + adjusted_growth)
                
                projections[f"year_{year}"] = round(revenue, 2)
            
            return projections
            
        except Exception as e:
            return {"error": f"Revenue projection failed: {str(e)}"}
    
    def _generate_expense_projections(self, revenue_projections: Dict[str, Any],
                                    benchmarks: Dict[str, Any]) -> Dict[str, Any]:
        """Generate expense projections based on revenue."""
        try:
            gross_margin = benchmarks.get('avg_gross_margin', 0.45)
            operating_margin = benchmarks.get('avg_operating_margin', 0.08)
            
            projections = {}
            for year_key, revenue in revenue_projections.items():
                if isinstance(revenue, (int, float)):
                    cogs = revenue * (1 - gross_margin)
                    operating_expenses = revenue * (gross_margin - operating_margin)
                    
                    projections[year_key] = {
                        "cogs": round(cogs, 2),
                        "operating_expenses": round(operating_expenses, 2),
                        "total_expenses": round(cogs + operating_expenses, 2)
                    }
            
            return projections
            
        except Exception as e:
            return {"error": f"Expense projection failed: {str(e)}"}
    
    def _calculate_financial_metrics(self, revenue_projections: Dict[str, Any],
                                   expense_projections: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate key financial metrics."""
        try:
            metrics = {}
            
            for year_key in revenue_projections.keys():
                if year_key.startswith("year_"):
                    revenue = revenue_projections[year_key]
                    expenses = expense_projections[year_key]["total_expenses"]
                    
                    gross_profit = revenue - expense_projections[year_key]["cogs"]
                    net_profit = revenue - expenses
                    
                    metrics[year_key] = {
                        "revenue": revenue,
                        "gross_profit": round(gross_profit, 2),
                        "net_profit": round(net_profit, 2),
                        "gross_margin": round((gross_profit / revenue) * 100, 1) if revenue > 0 else 0,
                        "net_margin": round((net_profit / revenue) * 100, 1) if revenue > 0 else 0
                    }
            
            return metrics
            
        except Exception as e:
            return {"error": f"Metrics calculation failed: {str(e)}"}
    
    def _calculate_valuation_estimates(self, financial_projections: Dict[str, Any],
                                     benchmarks: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate business valuation estimates."""
        try:
            metrics = financial_projections.get('financial_metrics', {})
            pe_ratio = benchmarks.get('avg_pe_ratio', 20.0)
            
            # Get Year 5 projections for terminal value
            year5_metrics = metrics.get('year_5', {})
            year5_revenue = year5_metrics.get('revenue', 0)
            year5_profit = year5_metrics.get('net_profit', 0)
            
            # Revenue multiple valuation (conservative 2x revenue)
            revenue_multiple_valuation = year5_revenue * 2
            
            # Earnings multiple valuation
            earnings_multiple_valuation = year5_profit * pe_ratio if year5_profit > 0 else 0
            
            # DCF approximation (simplified)
            total_cash_flows = sum([
                metrics.get(f'year_{i}', {}).get('net_profit', 0) for i in range(1, 6)
            ])
            dcf_valuation = total_cash_flows * 0.8  # Discount factor approximation
            
            return {
                "revenue_multiple": round(revenue_multiple_valuation, 2),
                "earnings_multiple": round(earnings_multiple_valuation, 2),
                "dcf_estimate": round(dcf_valuation, 2),
                "valuation_range": {
                    "low": round(min(revenue_multiple_valuation, dcf_valuation) * 0.7, 2),
                    "high": round(max(revenue_multiple_valuation, earnings_multiple_valuation) * 1.3, 2)
                }
            }
            
        except Exception as e:
            return {"error": f"Valuation calculation failed: {str(e)}"}
    
    def generate_financial_summary(self, business_idea: str, industry: str,
                                 initial_investment: float = 100000) -> Dict[str, Any]:
        """Generate comprehensive financial analysis summary."""
        try:
            # Generate all financial analyses
            projections = self.create_financial_projections(business_idea, industry, initial_investment)
            funding_analysis = self.analyze_funding_requirements(business_idea, industry, projections)
            valuation = self.create_business_valuation(business_idea, projections, industry)
            
            # Generate executive summary
            prompt = f"""
            Create a financial executive summary for: {business_idea}
            
            Key Financial Insights:
            1. Projections: {projections.get('financial_analysis', 'N/A')[:500]}...
            2. Funding: {funding_analysis.get('funding_analysis', 'N/A')[:500]}...
            3. Valuation: {valuation.get('valuation_analysis', 'N/A')[:500]}...
            
            Provide a 2-3 paragraph executive summary covering:
            - Financial viability and growth potential
            - Investment requirements and timeline
            - Expected returns and valuation
            - Key financial risks and mitigation strategies
            - Overall financial attractiveness (1-10 scale)
            """
            
            executive_summary = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "executive_summary": executive_summary,
                "financial_projections": projections,
                "funding_analysis": funding_analysis,
                "valuation_analysis": valuation,
                "timestamp": datetime.now().isoformat(),
                "agent": "Finance Expert"
            }
            
        except Exception as e:
            return {
                "error": f"Financial summary generation failed: {str(e)}",
                "agent": "Finance Expert",
                "timestamp": datetime.now().isoformat()
            }
