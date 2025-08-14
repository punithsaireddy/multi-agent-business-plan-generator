"""Product Manager Agent for creating product roadmaps and strategies."""

from typing import Dict, Any, List
import json
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.utils.llm_wrapper import OllamaWrapper


class ProductManagerAgent:
    """Agent specialized in product strategy and roadmap development."""
    
    def __init__(self, model_name: str = "llama3.2"):
        self.llm = OllamaWrapper(model_name)
        self.agent_role = """You are a senior product manager with expertise in:
        - Product strategy and vision
        - Product roadmap development
        - Feature prioritization and planning
        - Go-to-market strategy
        - User experience and product design
        - Agile and lean product development
        - Product-market fit analysis
        
        Your responses should be strategic, user-focused, and execution-oriented."""
    
    def develop_product_strategy(self, business_idea: str, market_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Develop comprehensive product strategy."""
        try:
            # Extract market insights
            target_segments = market_analysis.get('target_segments', {})
            competitive_analysis = market_analysis.get('competitive_analysis', {})
            market_trends = market_analysis.get('market_trends', {})
            
            prompt = f"""
            Develop a comprehensive product strategy for: {business_idea}
            
            Market Context:
            - Target Segments: {json.dumps(target_segments, indent=2)[:1000]}...
            - Competitive Landscape: {json.dumps(competitive_analysis, indent=2)[:1000]}...
            - Market Trends: {json.dumps(market_trends, indent=2)[:1000]}...
            
            Please provide:
            1. Product Vision and Mission
            2. Value Proposition and Positioning
            3. Target User Personas (detailed)
            4. Core Product Features and Benefits
            5. Product Differentiation Strategy
            6. Product-Market Fit Assessment
            7. Pricing Strategy Framework
            8. Distribution and Channel Strategy
            9. Success Metrics and KPIs
            10. Risk Assessment and Mitigation
            
            Focus on creating a compelling and executable product strategy.
            """
            
            strategy = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "product_strategy": strategy,
                "market_context": {
                    "target_segments": target_segments,
                    "competitive_analysis": competitive_analysis,
                    "market_trends": market_trends
                },
                "timestamp": datetime.now().isoformat(),
                "agent": "Product Manager"
            }
            
        except Exception as e:
            return {
                "error": f"Product strategy development failed: {str(e)}",
                "agent": "Product Manager",
                "timestamp": datetime.now().isoformat()
            }
    
    def create_product_roadmap(self, business_idea: str, product_strategy: Dict[str, Any],
                             financial_projections: Dict[str, Any]) -> Dict[str, Any]:
        """Create detailed product roadmap."""
        try:
            # Generate roadmap phases
            roadmap_phases = self._generate_roadmap_phases()
            
            prompt = f"""
            Create a detailed product roadmap for: {business_idea}
            
            Product Strategy Context: {json.dumps(product_strategy.get('product_strategy', ''), indent=2)[:1000]}...
            Financial Timeline: {json.dumps(financial_projections.get('financial_metrics', {}), indent=2)}
            
            Roadmap Phases: {json.dumps(roadmap_phases, indent=2)}
            
            Please provide:
            1. 18-Month Product Roadmap Overview
            2. Phase-by-Phase Development Plan:
               - MVP Phase (Months 1-3)
               - Growth Phase (Months 4-9)
               - Scale Phase (Months 10-18)
            3. Feature Prioritization Matrix
            4. Technical Requirements per Phase
            5. Resource Requirements and Team Structure
            6. Milestone and Deliverable Timeline
            7. Risk and Dependency Management
            8. Go-to-Market Timeline per Phase
            9. User Feedback Integration Plan
            10. Success Metrics per Phase
            
            Ensure the roadmap is realistic and aligned with financial projections.
            """
            
            roadmap = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "product_roadmap": roadmap,
                "roadmap_phases": roadmap_phases,
                "product_strategy": product_strategy,
                "financial_context": financial_projections,
                "timestamp": datetime.now().isoformat(),
                "agent": "Product Manager"
            }
            
        except Exception as e:
            return {
                "error": f"Product roadmap creation failed: {str(e)}",
                "agent": "Product Manager",
                "timestamp": datetime.now().isoformat()
            }
    
    def develop_mvp_specification(self, business_idea: str, product_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Develop detailed MVP specification."""
        try:
            prompt = f"""
            Develop a detailed MVP specification for: {business_idea}
            
            Product Strategy: {json.dumps(product_strategy.get('product_strategy', ''), indent=2)[:1000]}...
            
            Please provide:
            1. MVP Vision and Objectives
            2. Core User Stories and Use Cases
            3. Essential Features List (prioritized)
            4. User Experience Flow
            5. Technical Architecture Overview
            6. Platform and Technology Stack
            7. Third-party Integrations Required
            8. Data and Analytics Requirements
            9. Security and Compliance Considerations
            10. Testing and Quality Assurance Plan
            11. Launch Criteria and Success Metrics
            12. Development Timeline (3-month plan)
            
            Focus on delivering maximum value with minimum viable features.
            """
            
            mvp_spec = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "mvp_specification": mvp_spec,
                "product_strategy": product_strategy,
                "timestamp": datetime.now().isoformat(),
                "agent": "Product Manager"
            }
            
        except Exception as e:
            return {
                "error": f"MVP specification failed: {str(e)}",
                "agent": "Product Manager",
                "timestamp": datetime.now().isoformat()
            }
    
    def create_go_to_market_strategy(self, business_idea: str, product_strategy: Dict[str, Any],
                                   market_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive go-to-market strategy."""
        try:
            prompt = f"""
            Create a comprehensive go-to-market strategy for: {business_idea}
            
            Product Strategy: {json.dumps(product_strategy.get('product_strategy', ''), indent=2)[:500]}...
            Market Analysis: {json.dumps(market_analysis.get('executive_summary', ''), indent=2)[:500]}...
            
            Please provide:
            1. Launch Strategy Overview
            2. Target Market and Customer Segments
            3. Value Proposition and Messaging
            4. Pricing and Packaging Strategy
            5. Sales and Distribution Channels
            6. Marketing and Promotion Plan:
               - Digital marketing strategy
               - Content marketing approach
               - Partnership opportunities
               - PR and media strategy
            7. Customer Acquisition Strategy
            8. Customer Success and Retention Plan
            9. Launch Timeline and Milestones
            10. Success Metrics and KPIs
            11. Budget and Resource Requirements
            12. Risk Mitigation and Contingency Plans
            
            Ensure the strategy is actionable and measurable.
            """
            
            gtm_strategy = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "go_to_market_strategy": gtm_strategy,
                "product_strategy": product_strategy,
                "market_analysis": market_analysis,
                "timestamp": datetime.now().isoformat(),
                "agent": "Product Manager"
            }
            
        except Exception as e:
            return {
                "error": f"Go-to-market strategy failed: {str(e)}",
                "agent": "Product Manager",
                "timestamp": datetime.now().isoformat()
            }
    
    def analyze_competitive_positioning(self, business_idea: str, competitive_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze competitive positioning and differentiation."""
        try:
            prompt = f"""
            Analyze competitive positioning for: {business_idea}
            
            Competitive Analysis: {json.dumps(competitive_analysis, indent=2)[:1500]}...
            
            Please provide:
            1. Competitive Landscape Map
            2. Feature Comparison Matrix
            3. Positioning Strategy
            4. Differentiation Opportunities
            5. Competitive Advantages to Build
            6. Competitive Threats and Responses
            7. Blue Ocean Opportunities
            8. Market Positioning Statement
            9. Competitive Monitoring Strategy
            10. Response Strategy for Competitive Moves
            
            Focus on identifying unique positioning opportunities.
            """
            
            positioning = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "competitive_positioning": positioning,
                "competitive_analysis": competitive_analysis,
                "timestamp": datetime.now().isoformat(),
                "agent": "Product Manager"
            }
            
        except Exception as e:
            return {
                "error": f"Competitive positioning analysis failed: {str(e)}",
                "agent": "Product Manager",
                "timestamp": datetime.now().isoformat()
            }
    
    def _generate_roadmap_phases(self) -> Dict[str, Any]:
        """Generate structured roadmap phases."""
        return {
            "mvp_phase": {
                "duration": "Months 1-3",
                "objectives": ["Validate core hypothesis", "Build MVP", "Initial user acquisition"],
                "key_deliverables": ["Core features", "Basic UX", "Initial user base"]
            },
            "growth_phase": {
                "duration": "Months 4-9", 
                "objectives": ["Achieve product-market fit", "Scale user base", "Optimize features"],
                "key_deliverables": ["Enhanced features", "Mobile app", "User analytics"]
            },
            "scale_phase": {
                "duration": "Months 10-18",
                "objectives": ["Scale operations", "Expand market reach", "Prepare for Series A"],
                "key_deliverables": ["Advanced features", "API platform", "Enterprise features"]
            }
        }
    
    def generate_product_summary(self, business_idea: str, market_analysis: Dict[str, Any],
                               financial_projections: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive product strategy summary."""
        try:
            # Generate all product analyses
            product_strategy = self.develop_product_strategy(business_idea, market_analysis)
            product_roadmap = self.create_product_roadmap(business_idea, product_strategy, financial_projections)
            mvp_spec = self.develop_mvp_specification(business_idea, product_strategy)
            gtm_strategy = self.create_go_to_market_strategy(business_idea, product_strategy, market_analysis)
            
            # Generate executive summary
            prompt = f"""
            Create a product strategy executive summary for: {business_idea}
            
            Key Product Insights:
            1. Strategy: {product_strategy.get('product_strategy', 'N/A')[:500]}...
            2. Roadmap: {product_roadmap.get('product_roadmap', 'N/A')[:500]}...
            3. MVP: {mvp_spec.get('mvp_specification', 'N/A')[:500]}...
            4. Go-to-Market: {gtm_strategy.get('go_to_market_strategy', 'N/A')[:500]}...
            
            Provide a 2-3 paragraph executive summary highlighting:
            - Product vision and value proposition
            - Key differentiators and competitive advantages
            - Development timeline and milestones
            - Go-to-market approach and success metrics
            - Overall product viability score (1-10)
            """
            
            executive_summary = self.llm.generate_response(prompt, self.agent_role)
            
            return {
                "executive_summary": executive_summary,
                "product_strategy": product_strategy,
                "product_roadmap": product_roadmap,
                "mvp_specification": mvp_spec,
                "go_to_market_strategy": gtm_strategy,
                "timestamp": datetime.now().isoformat(),
                "agent": "Product Manager"
            }
            
        except Exception as e:
            return {
                "error": f"Product summary generation failed: {str(e)}",
                "agent": "Product Manager",
                "timestamp": datetime.now().isoformat()
            }
