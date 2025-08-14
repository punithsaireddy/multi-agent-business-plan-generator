"""Synthesis Node for combining all agent outputs into a business plan."""

from typing import Dict, Any
import json
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.utils.llm_wrapper import OllamaWrapper
from src.synthesis.pdf_generator import BusinessPlanPDFGenerator


class SynthesisNode:
    """Node responsible for synthesizing all agent outputs into a cohesive business plan."""
    
    def __init__(self, model_name: str = "llama3.2"):
        self.llm = OllamaWrapper(model_name)
        self.pdf_generator = BusinessPlanPDFGenerator()
        self.agent_role = """You are a senior business strategist and executive consultant with expertise in:
        - Business plan development and synthesis
        - Strategic analysis and recommendations
        - Executive communication and presentation
        - Risk assessment and mitigation strategies
        - Investment and funding strategies
        
        Your role is to synthesize complex analyses into clear, actionable business plans."""
    
    def synthesize_business_plan(self, business_idea: str, industry: str,
                               market_analysis: Dict[str, Any],
                               financial_analysis: Dict[str, Any],
                               product_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Synthesize all agent outputs into a comprehensive business plan."""
        try:
            # Create executive synthesis
            executive_synthesis = self._create_executive_synthesis(
                business_idea, industry, market_analysis, financial_analysis, product_strategy
            )
            
            # Identify key risks and mitigation strategies
            risk_analysis = self._analyze_risks_and_mitigation(
                business_idea, market_analysis, financial_analysis, product_strategy
            )
            
            # Generate implementation recommendations
            implementation_recommendations = self._generate_implementation_recommendations(
                business_idea, market_analysis, financial_analysis, product_strategy
            )
            
            # Create success metrics framework
            success_metrics = self._define_success_metrics(
                business_idea, market_analysis, financial_analysis, product_strategy
            )
            
            # Compile comprehensive business plan data
            business_plan_data = {
                "business_idea": business_idea,
                "industry": industry,
                "executive_synthesis": executive_synthesis,
                "market_analysis": market_analysis,
                "financial_analysis": financial_analysis,
                "product_strategy": product_strategy,
                "risk_analysis": risk_analysis,
                "implementation_recommendations": implementation_recommendations,
                "success_metrics": success_metrics,
                "synthesis_timestamp": datetime.now().isoformat(),
                "synthesized_by": "Synthesis Node"
            }
            
            return business_plan_data
            
        except Exception as e:
            return {
                "error": f"Business plan synthesis failed: {str(e)}",
                "agent": "Synthesis Node",
                "timestamp": datetime.now().isoformat()
            }
    
    def generate_business_plan_pdf(self, business_plan_data: Dict[str, Any],
                                 output_path: str = None) -> Dict[str, Any]:
        """Generate PDF business plan from synthesized data."""
        try:
            if not output_path:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                business_name = business_plan_data.get('business_idea', 'Business').replace(' ', '_')
                output_path = f"output/reports/{business_name}_BusinessPlan_{timestamp}.pdf"
            
            # Ensure output directory exists
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Generate PDF
            result = self.pdf_generator.generate_business_plan(business_plan_data, output_path)
            
            return {
                "pdf_generation_result": result,
                "output_path": output_path,
                "business_plan_data": business_plan_data,
                "timestamp": datetime.now().isoformat(),
                "agent": "Synthesis Node"
            }
            
        except Exception as e:
            return {
                "error": f"PDF generation failed: {str(e)}",
                "agent": "Synthesis Node",
                "timestamp": datetime.now().isoformat()
            }
    
    def _create_executive_synthesis(self, business_idea: str, industry: str,
                                  market_analysis: Dict[str, Any],
                                  financial_analysis: Dict[str, Any],
                                  product_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive executive synthesis."""
        try:
            # Extract key insights from each analysis
            market_summary = market_analysis.get('executive_summary', 'No market analysis available.')
            financial_summary = financial_analysis.get('executive_summary', 'No financial analysis available.')
            product_summary = product_strategy.get('executive_summary', 'No product strategy available.')
            
            prompt = f"""
            Create a comprehensive executive synthesis for this business plan:
            
            Business Idea: {business_idea}
            Industry: {industry}
            
            Key Analyses:
            1. Market Analysis Summary: {market_summary[:1000]}...
            2. Financial Analysis Summary: {financial_summary[:1000]}...
            3. Product Strategy Summary: {product_summary[:1000]}...
            
            Please provide:
            1. Business Opportunity Overview
            2. Strategic Positioning and Competitive Advantage
            3. Market Attractiveness Assessment
            4. Financial Viability and Growth Potential
            5. Product-Market Fit Analysis
            6. Key Success Factors
            7. Primary Challenges and Mitigation Strategies
            8. Investment Thesis and Value Proposition
            9. Overall Business Attractiveness Score (1-10 with justification)
            10. Executive Recommendation (Go/No-Go with reasoning)
            
            Synthesize insights across all three analyses to provide a holistic view.
            """
            
            synthesis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "executive_synthesis": synthesis,
                "market_insights": market_analysis,
                "financial_insights": financial_analysis,
                "product_insights": product_strategy,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "error": f"Executive synthesis failed: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def _analyze_risks_and_mitigation(self, business_idea: str,
                                    market_analysis: Dict[str, Any],
                                    financial_analysis: Dict[str, Any],
                                    product_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze risks and develop mitigation strategies."""
        try:
            prompt = f"""
            Conduct a comprehensive risk analysis for: {business_idea}
            
            Based on the following analyses:
            - Market Analysis: Available
            - Financial Analysis: Available  
            - Product Strategy: Available
            
            Please identify and analyze:
            1. Market Risks:
               - Competitive threats
               - Market adoption challenges
               - Economic factors
            2. Financial Risks:
               - Cash flow challenges
               - Funding difficulties
               - Revenue assumptions
            3. Operational Risks:
               - Execution challenges
               - Technology risks
               - Team and talent risks
            4. Strategic Risks:
               - Product-market fit
               - Competitive positioning
               - Regulatory changes
            
            For each risk category, provide:
            - Risk description and probability
            - Potential impact assessment
            - Mitigation strategies
            - Contingency plans
            - Early warning indicators
            
            Prioritize risks by impact and likelihood.
            """
            
            risk_analysis = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "risk_analysis": risk_analysis,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "error": f"Risk analysis failed: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def _generate_implementation_recommendations(self, business_idea: str,
                                               market_analysis: Dict[str, Any],
                                               financial_analysis: Dict[str, Any],
                                               product_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Generate actionable implementation recommendations."""
        try:
            prompt = f"""
            Generate actionable implementation recommendations for: {business_idea}
            
            Based on the comprehensive analysis completed, provide:
            
            1. Immediate Next Steps (First 30 days):
               - Critical actions to take
               - Key decisions to make
               - Resources to secure
            
            2. Short-term Implementation (3-6 months):
               - MVP development priorities
               - Market validation approach
               - Team building strategy
               - Initial funding approach
            
            3. Medium-term Scaling (6-18 months):
               - Growth strategy execution
               - Operational scaling
               - Market expansion
               - Additional funding rounds
            
            4. Long-term Vision (18+ months):
               - Strategic partnerships
               - Market leadership
               - Exit strategy preparation
            
            5. Critical Success Factors:
               - Key metrics to track
               - Milestone achievements
               - Decision checkpoints
            
            6. Resource Requirements:
               - Team composition
               - Technology stack
               - Funding timeline
               - Advisory support
            
            Focus on specific, actionable recommendations with clear timelines.
            """
            
            recommendations = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "implementation_recommendations": recommendations,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "error": f"Implementation recommendations failed: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def _define_success_metrics(self, business_idea: str,
                              market_analysis: Dict[str, Any],
                              financial_analysis: Dict[str, Any],
                              product_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Define comprehensive success metrics framework."""
        try:
            prompt = f"""
            Define a comprehensive success metrics framework for: {business_idea}
            
            Create metrics across these categories:
            
            1. Market Metrics:
               - Market share indicators
               - Customer acquisition metrics
               - Brand awareness measures
               - Competitive positioning
            
            2. Financial Metrics:
               - Revenue growth targets
               - Profitability milestones
               - Cash flow indicators
               - Unit economics
               - Return on investment
            
            3. Product Metrics:
               - User engagement metrics
               - Product adoption rates
               - Feature utilization
               - Customer satisfaction
               - Product-market fit indicators
            
            4. Operational Metrics:
               - Team productivity
               - Process efficiency
               - Quality measures
               - Customer support metrics
            
            5. Strategic Metrics:
               - Vision achievement
               - Partnership success
               - Innovation pipeline
               - Competitive advantage
            
            For each metric, specify:
            - Measurement method
            - Target values by timeline
            - Frequency of measurement
            - Responsibility for tracking
            - Action triggers for deviations
            
            Prioritize metrics by business stage and importance.
            """
            
            success_metrics = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "success_metrics": success_metrics,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "error": f"Success metrics definition failed: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def create_executive_summary(self, business_plan_data: Dict[str, Any]) -> str:
        """Create a concise executive summary of the entire business plan."""
        try:
            prompt = f"""
            Create a compelling executive summary for this business plan:
            
            Business: {business_plan_data.get('business_idea', 'N/A')}
            Industry: {business_plan_data.get('industry', 'N/A')}
            
            Key Components:
            - Executive Synthesis: {business_plan_data.get('executive_synthesis', {}).get('executive_synthesis', 'N/A')[:500]}...
            - Risk Analysis: Available
            - Implementation Plan: Available
            - Success Metrics: Available
            
            Create a 3-4 paragraph executive summary that:
            1. Clearly articulates the business opportunity
            2. Highlights key competitive advantages
            3. Summarizes financial projections and viability
            4. Outlines implementation strategy and timeline
            5. Presents compelling investment thesis
            
            Write in a professional, confident tone suitable for investors and stakeholders.
            """
            
            executive_summary = self.llm.generate_response(prompt, self.agent_role)
            return executive_summary
            
        except Exception as e:
            return f"Executive summary generation failed: {str(e)}"
