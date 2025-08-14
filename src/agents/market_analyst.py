"""Market Analyst Agent for gathering and analyzing market research data."""

from typing import Dict, Any, List
import json
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.utils.llm_wrapper import OllamaWrapper
from src.utils.data_sources import MarketDataCollector


class MarketAnalystAgent:
    """Agent specialized in market research and competitive analysis."""
    
    def __init__(self, model_name: str = "llama3.2"):
        self.llm = OllamaWrapper(model_name)
        self.data_collector = MarketDataCollector()
        self.agent_role = """You are a senior market research analyst with expertise in:
        - Industry analysis and market sizing
        - Competitive landscape assessment
        - Market trends identification
        - Consumer behavior analysis
        - SWOT analysis
        
        Your responses should be data-driven, analytical, and actionable."""
    
    def analyze_market_opportunity(self, business_idea: str, target_industry: str) -> Dict[str, Any]:
        """Analyze market opportunity for a given business idea."""
        try:
            # Gather market data
            industry_data = self.data_collector.get_industry_overview(target_industry)
            economic_indicators = self.data_collector.get_economic_indicators()
            news_data = self.data_collector.search_news(f"{target_industry} market trends")
            
            # Create analysis prompt
            prompt = f"""
            Analyze the market opportunity for this business idea: {business_idea}
            Target Industry: {target_industry}
            
            Market Data Available:
            - Industry Overview: {json.dumps(industry_data, indent=2)}
            - Economic Indicators: {json.dumps(economic_indicators, indent=2)}
            - Recent News: {json.dumps(news_data[:3], indent=2)}
            
            Please provide a comprehensive market opportunity analysis including:
            1. Market Size and Growth Potential
            2. Target Market Segments
            3. Market Entry Barriers
            4. Key Success Factors
            5. Market Risks and Challenges
            6. Competitive Intensity Assessment
            
            Format your response as a structured analysis with clear sections and actionable insights.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "analysis": analysis,
                "market_data": industry_data,
                "economic_context": economic_indicators,
                "news_insights": news_data[:3],
                "timestamp": datetime.now().isoformat(),
                "agent": "Market Analyst"
            }
            
        except Exception as e:
            return {
                "error": f"Market analysis failed: {str(e)}",
                "agent": "Market Analyst",
                "timestamp": datetime.now().isoformat()
            }
    
    def conduct_competitive_analysis(self, business_idea: str, competitors: List[str] = None) -> Dict[str, Any]:
        """Conduct competitive landscape analysis."""
        try:
            if not competitors:
                competitors = self._identify_competitors(business_idea)
            
            # Gather competitive data
            competitive_data = []
            for competitor in competitors[:5]:  # Limit to top 5
                try:
                    stock_data = self.data_collector.get_stock_data(competitor)
                    competitive_data.append({
                        "company": competitor,
                        "financial_data": stock_data
                    })
                except:
                    competitive_data.append({
                        "company": competitor,
                        "financial_data": "Data not available"
                    })
            
            prompt = f"""
            Conduct a competitive analysis for this business idea: {business_idea}
            
            Identified Competitors: {competitors}
            Competitive Data: {json.dumps(competitive_data, indent=2)}
            
            Please provide:
            1. Competitive Landscape Overview
            2. Direct vs Indirect Competitors
            3. Competitive Positioning Analysis
            4. Competitor Strengths and Weaknesses
            5. Market Share Distribution (estimated)
            6. Competitive Gaps and Opportunities
            7. Differentiation Strategies
            
            Focus on actionable insights for market entry and positioning.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "competitive_analysis": analysis,
                "competitors": competitors,
                "competitive_data": competitive_data,
                "timestamp": datetime.now().isoformat(),
                "agent": "Market Analyst"
            }
            
        except Exception as e:
            return {
                "error": f"Competitive analysis failed: {str(e)}",
                "agent": "Market Analyst",
                "timestamp": datetime.now().isoformat()
            }
    
    def identify_target_segments(self, business_idea: str, industry: str) -> Dict[str, Any]:
        """Identify and analyze target market segments."""
        try:
            prompt = f"""
            Identify and analyze target market segments for: {business_idea}
            Industry: {industry}
            
            Please provide:
            1. Primary Target Segments (3-5 segments)
            2. Segment Characteristics:
               - Demographics
               - Psychographics
               - Behavioral patterns
               - Pain points
               - Buying behavior
            3. Segment Sizing and Potential
            4. Segment Accessibility
            5. Value Proposition for Each Segment
            6. Go-to-Market Strategy per Segment
            
            Prioritize segments based on attractiveness and accessibility.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "segmentation_analysis": analysis,
                "business_idea": business_idea,
                "industry": industry,
                "timestamp": datetime.now().isoformat(),
                "agent": "Market Analyst"
            }
            
        except Exception as e:
            return {
                "error": f"Segmentation analysis failed: {str(e)}",
                "agent": "Market Analyst",
                "timestamp": datetime.now().isoformat()
            }
    
    def analyze_market_trends(self, industry: str) -> Dict[str, Any]:
        """Analyze current and emerging market trends."""
        try:
            industry_data = self.data_collector.get_industry_overview(industry)
            news_data = self.data_collector.search_news(f"{industry} trends 2024")
            
            prompt = f"""
            Analyze market trends for the {industry} industry.
            
            Available Data:
            - Industry Overview: {json.dumps(industry_data, indent=2)}
            - Recent News: {json.dumps(news_data, indent=2)}
            
            Please provide:
            1. Current Market Trends (3-5 key trends)
            2. Emerging Trends (next 2-3 years)
            3. Technology Disruptions
            4. Regulatory Changes Impact
            5. Consumer Behavior Shifts
            6. Investment and Funding Trends
            7. Implications for New Businesses
            
            Focus on trends that create opportunities for new market entrants.
            """
            
            analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "trends_analysis": analysis,
                "industry_data": industry_data,
                "news_insights": news_data,
                "timestamp": datetime.now().isoformat(),
                "agent": "Market Analyst"
            }
            
        except Exception as e:
            return {
                "error": f"Trends analysis failed: {str(e)}",
                "agent": "Market Analyst",
                "timestamp": datetime.now().isoformat()
            }
    
    def _identify_competitors(self, business_idea: str) -> List[str]:
        """Identify potential competitors based on business idea."""
        # In a real implementation, this would use ML/NLP to identify competitors
        # For now, return some generic examples
        return [
            "AAPL", "GOOGL", "MSFT", "AMZN", "META"  # Tech giants as example competitors
        ]
    
    def generate_market_summary(self, business_idea: str, industry: str) -> Dict[str, Any]:
        """Generate comprehensive market research summary."""
        try:
            # Collect all analyses
            market_opportunity = self.analyze_market_opportunity(business_idea, industry)
            competitive_analysis = self.conduct_competitive_analysis(business_idea)
            target_segments = self.identify_target_segments(business_idea, industry)
            market_trends = self.analyze_market_trends(industry)
            
            # Generate executive summary
            prompt = f"""
            Create an executive summary of market research for: {business_idea}
            
            Based on the following analyses:
            1. Market Opportunity: {market_opportunity.get('analysis', 'N/A')}
            2. Competitive Landscape: {competitive_analysis.get('competitive_analysis', 'N/A')}
            3. Target Segments: {target_segments.get('segmentation_analysis', 'N/A')}
            4. Market Trends: {market_trends.get('trends_analysis', 'N/A')}
            
            Provide a 2-3 paragraph executive summary highlighting:
            - Key market opportunity
            - Primary competitive challenges
            - Most attractive target segments
            - Critical success factors
            - Overall market attractiveness score (1-10)
            """
            
            executive_summary = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "executive_summary": executive_summary,
                "market_opportunity": market_opportunity,
                "competitive_analysis": competitive_analysis,
                "target_segments": target_segments,
                "market_trends": market_trends,
                "timestamp": datetime.now().isoformat(),
                "agent": "Market Analyst"
            }
            
        except Exception as e:
            return {
                "error": f"Market summary generation failed: {str(e)}",
                "agent": "Market Analyst",
                "timestamp": datetime.now().isoformat()
            }
