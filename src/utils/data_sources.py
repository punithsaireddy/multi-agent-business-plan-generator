"""Data sources integration for market research and financial data."""

import yfinance as yf
import requests
import pandas as pd
from typing import Dict, List, Any, Optional
import json
from datetime import datetime, timedelta
import time


class MarketDataCollector:
    """Collects market research data from various free sources."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def get_industry_overview(self, industry: str) -> Dict[str, Any]:
        """Get industry overview data."""
        try:
            # Simulate industry data collection (in real implementation, you'd use APIs)
            industry_data = {
                "industry": industry,
                "market_size": f"${self._generate_market_size(industry)}B",
                "growth_rate": f"{self._generate_growth_rate()}%",
                "key_trends": self._get_industry_trends(industry),
                "competition_level": self._assess_competition(industry),
                "market_maturity": self._assess_market_maturity(industry),
                "timestamp": datetime.now().isoformat()
            }
            return industry_data
        except Exception as e:
            return {"error": f"Failed to get industry overview: {str(e)}"}
    
    def get_stock_data(self, ticker: str, period: str = "1y") -> Dict[str, Any]:
        """Get stock data using yfinance."""
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period=period)
            info = stock.info
            
            return {
                "ticker": ticker,
                "current_price": info.get("currentPrice", "N/A"),
                "market_cap": info.get("marketCap", "N/A"),
                "pe_ratio": info.get("trailingPE", "N/A"),
                "revenue": info.get("totalRevenue", "N/A"),
                "profit_margin": info.get("profitMargins", "N/A"),
                "price_data": hist.to_dict(),
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": f"Failed to get stock data: {str(e)}"}
    
    def get_economic_indicators(self) -> Dict[str, Any]:
        """Get basic economic indicators."""
        try:
            # In a real implementation, you'd fetch from economic APIs
            return {
                "gdp_growth": "2.3%",
                "inflation_rate": "3.1%",
                "unemployment_rate": "3.8%",
                "interest_rate": "5.25%",
                "consumer_confidence": "78.2",
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": f"Failed to get economic indicators: {str(e)}"}
    
    def search_news(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant news articles."""
        try:
            # Simulate news search (in real implementation, use NewsAPI or similar)
            news_items = []
            for i in range(max_results):
                news_items.append({
                    "title": f"News about {query} - Article {i+1}",
                    "summary": f"Recent developments in {query} showing significant trends...",
                    "source": "Industry News",
                    "date": (datetime.now() - timedelta(days=i)).isoformat(),
                    "relevance_score": 0.8 - (i * 0.1)
                })
            return news_items
        except Exception as e:
            return [{"error": f"Failed to search news: {str(e)}"}]
    
    def _generate_market_size(self, industry: str) -> float:
        """Generate realistic market size based on industry."""
        industry_sizes = {
            "technology": 150.0,
            "healthcare": 120.0,
            "finance": 200.0,
            "retail": 180.0,
            "manufacturing": 100.0,
            "energy": 90.0,
            "automotive": 85.0,
            "food": 75.0
        }
        return industry_sizes.get(industry.lower(), 50.0)
    
    def _generate_growth_rate(self) -> float:
        """Generate realistic growth rate."""
        import random
        return round(random.uniform(2.5, 15.0), 1)
    
    def _get_industry_trends(self, industry: str) -> List[str]:
        """Get key trends for an industry."""
        trends_map = {
            "technology": ["AI adoption", "Cloud migration", "Digital transformation", "Cybersecurity focus"],
            "healthcare": ["Telemedicine growth", "Personalized medicine", "Digital health", "AI diagnostics"],
            "finance": ["Digital banking", "Cryptocurrency adoption", "RegTech", "Open banking"],
            "retail": ["E-commerce growth", "Omnichannel experience", "Sustainability focus", "AR/VR shopping"],
            "manufacturing": ["Industry 4.0", "Automation", "Supply chain resilience", "Sustainability"]
        }
        return trends_map.get(industry.lower(), ["Market consolidation", "Digital adoption", "Regulatory changes"])
    
    def _assess_competition(self, industry: str) -> str:
        """Assess competition level in industry."""
        high_competition = ["technology", "retail", "finance"]
        medium_competition = ["healthcare", "manufacturing", "automotive"]
        
        if industry.lower() in high_competition:
            return "High"
        elif industry.lower() in medium_competition:
            return "Medium"
        else:
            return "Low to Medium"
    
    def _assess_market_maturity(self, industry: str) -> str:
        """Assess market maturity."""
        mature_markets = ["automotive", "manufacturing", "energy"]
        emerging_markets = ["technology", "healthcare"]
        
        if industry.lower() in mature_markets:
            return "Mature"
        elif industry.lower() in emerging_markets:
            return "Growing"
        else:
            return "Stable"


class FinancialDataCollector:
    """Collects financial and economic data for projections."""
    
    def __init__(self):
        self.market_collector = MarketDataCollector()
    
    def get_market_benchmarks(self, industry: str) -> Dict[str, Any]:
        """Get financial benchmarks for an industry."""
        try:
            # Industry-specific financial benchmarks
            benchmarks = {
                "technology": {
                    "avg_gross_margin": 0.65,
                    "avg_operating_margin": 0.15,
                    "avg_revenue_growth": 0.18,
                    "avg_pe_ratio": 25.0,
                    "avg_debt_to_equity": 0.3
                },
                "healthcare": {
                    "avg_gross_margin": 0.70,
                    "avg_operating_margin": 0.12,
                    "avg_revenue_growth": 0.08,
                    "avg_pe_ratio": 18.0,
                    "avg_debt_to_equity": 0.4
                },
                "retail": {
                    "avg_gross_margin": 0.35,
                    "avg_operating_margin": 0.05,
                    "avg_revenue_growth": 0.06,
                    "avg_pe_ratio": 15.0,
                    "avg_debt_to_equity": 0.5
                }
            }
            
            default_benchmarks = {
                "avg_gross_margin": 0.45,
                "avg_operating_margin": 0.08,
                "avg_revenue_growth": 0.10,
                "avg_pe_ratio": 20.0,
                "avg_debt_to_equity": 0.4
            }
            
            return benchmarks.get(industry.lower(), default_benchmarks)
        
        except Exception as e:
            return {"error": f"Failed to get market benchmarks: {str(e)}"}
    
    def get_funding_landscape(self, industry: str) -> Dict[str, Any]:
        """Get funding landscape information."""
        try:
            return {
                "avg_seed_funding": "$1.2M",
                "avg_series_a": "$8.5M",
                "avg_series_b": "$25M",
                "top_investors": ["Sequoia Capital", "Andreessen Horowitz", "Tiger Global"],
                "funding_trends": "Increased focus on sustainable and tech-enabled solutions",
                "investment_climate": "Cautious but optimistic",
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": f"Failed to get funding landscape: {str(e)}"}


# Factory function to create data collectors
def create_market_data_collector() -> MarketDataCollector:
    """Create and return a MarketDataCollector instance."""
    return MarketDataCollector()


def create_financial_data_collector() -> FinancialDataCollector:
    """Create and return a FinancialDataCollector instance."""
    return FinancialDataCollector()
