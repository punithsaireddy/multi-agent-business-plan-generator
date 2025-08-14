"""Workflow for the Multi-Agent Business Plan Generator."""

from typing import Dict, Any, List
import json
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.agents.market_analyst import MarketAnalystAgent
from src.agents.finance_expert import FinanceExpertAgent
from src.agents.product_manager import ProductManagerAgent
from src.synthesis.synthesis_node import SynthesisNode


class BusinessPlanWorkflowState:
    """State management for the business plan workflow."""
    
    def __init__(self):
        self.business_idea: str = ""
        self.industry: str = ""
        self.initial_investment: float = 100000
        self.market_analysis: Dict[str, Any] = {}
        self.financial_analysis: Dict[str, Any] = {}
        self.product_strategy: Dict[str, Any] = {}
        self.business_plan: Dict[str, Any] = {}
        self.pdf_path: str = ""
        self.workflow_status: str = "initialized"
        self.errors: List[str] = []
        self.messages: List[str] = []
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert state to dictionary."""
        return {
            "business_idea": self.business_idea,
            "industry": self.industry,
            "initial_investment": self.initial_investment,
            "market_analysis": self.market_analysis,
            "financial_analysis": self.financial_analysis,
            "product_strategy": self.product_strategy,
            "business_plan": self.business_plan,
            "pdf_path": self.pdf_path,
            "workflow_status": self.workflow_status,
            "errors": self.errors,
            "timestamp": datetime.now().isoformat()
        }
    
    def add_error(self, error: str):
        """Add error to the state."""
        self.errors.append(f"{datetime.now().isoformat()}: {error}")
    
    def add_message(self, message: str):
        """Add message to the state."""
        self.messages.append(message)


class BusinessPlanWorkflow:
    """Sequential workflow for generating business plans."""
    
    def __init__(self, model_name: str = "llama3.2"):
        self.model_name = model_name
        self.market_analyst = MarketAnalystAgent(model_name)
        self.finance_expert = FinanceExpertAgent(model_name)
        self.product_manager = ProductManagerAgent(model_name)
        self.synthesis_node = SynthesisNode(model_name)
    
    def _market_analysis_node(self, state: BusinessPlanWorkflowState) -> BusinessPlanWorkflowState:
        """Execute market analysis node."""
        try:
            print("🔍 Starting Market Analysis...")
            state.workflow_status = "market_analysis_in_progress"
            
            # Generate comprehensive market analysis
            market_summary = self.market_analyst.generate_market_summary(
                state.business_idea, state.industry
            )
            
            if "error" in market_summary:
                state.add_error(f"Market analysis failed: {market_summary['error']}")
                state.workflow_status = "market_analysis_failed"
            else:
                state.market_analysis = market_summary
                state.workflow_status = "market_analysis_completed"
                print("✅ Market Analysis completed successfully")
            
            state.add_message(f"Market analysis for {state.business_idea}")
            state.add_message("Market analysis completed")
            
            return state
            
        except Exception as e:
            error_msg = f"Market analysis node failed: {str(e)}"
            state.add_error(error_msg)
            state.workflow_status = "market_analysis_failed"
            print(f"❌ {error_msg}")
            return state
    
    def _financial_analysis_node(self, state: BusinessPlanWorkflowState) -> BusinessPlanWorkflowState:
        """Execute financial analysis node."""
        try:
            print("💰 Starting Financial Analysis...")
            state.workflow_status = "financial_analysis_in_progress"
            
            # Generate comprehensive financial analysis
            financial_summary = self.finance_expert.generate_financial_summary(
                state.business_idea, state.industry, state.initial_investment
            )
            
            if "error" in financial_summary:
                state.add_error(f"Financial analysis failed: {financial_summary['error']}")
                state.workflow_status = "financial_analysis_failed"
            else:
                state.financial_analysis = financial_summary
                state.workflow_status = "financial_analysis_completed"
                print("✅ Financial Analysis completed successfully")
            
            state.add_message(f"Financial analysis for {state.business_idea}")
            state.add_message("Financial analysis completed")
            
            return state
            
        except Exception as e:
            error_msg = f"Financial analysis node failed: {str(e)}"
            state.add_error(error_msg)
            state.workflow_status = "financial_analysis_failed"
            print(f"❌ {error_msg}")
            return state
    
    def _product_strategy_node(self, state: BusinessPlanWorkflowState) -> BusinessPlanWorkflowState:
        """Execute product strategy node."""
        try:
            print("🚀 Starting Product Strategy Development...")
            state.workflow_status = "product_strategy_in_progress"
            
            # Generate comprehensive product strategy
            product_summary = self.product_manager.generate_product_summary(
                state.business_idea, state.market_analysis, state.financial_analysis
            )
            
            if "error" in product_summary:
                state.add_error(f"Product strategy failed: {product_summary['error']}")
                state.workflow_status = "product_strategy_failed"
            else:
                state.product_strategy = product_summary
                state.workflow_status = "product_strategy_completed"
                print("✅ Product Strategy completed successfully")
            
            state.add_message(f"Product strategy for {state.business_idea}")
            state.add_message("Product strategy completed")
            
            return state
            
        except Exception as e:
            error_msg = f"Product strategy node failed: {str(e)}"
            state.add_error(error_msg)
            state.workflow_status = "product_strategy_failed"
            print(f"❌ {error_msg}")
            return state
    
    def _synthesis_node(self, state: BusinessPlanWorkflowState) -> BusinessPlanWorkflowState:
        """Execute synthesis node."""
        try:
            print("🔄 Starting Business Plan Synthesis...")
            state.workflow_status = "synthesis_in_progress"
            
            # Synthesize all analyses into business plan
            business_plan = self.synthesis_node.synthesize_business_plan(
                state.business_idea, state.industry,
                state.market_analysis, state.financial_analysis, state.product_strategy
            )
            
            if "error" in business_plan:
                state.add_error(f"Synthesis failed: {business_plan['error']}")
                state.workflow_status = "synthesis_failed"
            else:
                state.business_plan = business_plan
                state.workflow_status = "synthesis_completed"
                print("✅ Business Plan Synthesis completed successfully")
            
            state.add_message(f"Synthesizing business plan for {state.business_idea}")
            state.add_message("Business plan synthesis completed")
            
            return state
            
        except Exception as e:
            error_msg = f"Synthesis node failed: {str(e)}"
            state.add_error(error_msg)
            state.workflow_status = "synthesis_failed"
            print(f"❌ {error_msg}")
            return state
    
    def _pdf_generation_node(self, state: BusinessPlanWorkflowState) -> BusinessPlanWorkflowState:
        """Execute PDF generation node."""
        try:
            print("📄 Starting PDF Generation...")
            state.workflow_status = "pdf_generation_in_progress"
            
            # Generate PDF business plan
            pdf_result = self.synthesis_node.generate_business_plan_pdf(state.business_plan)
            
            if "error" in pdf_result:
                state.add_error(f"PDF generation failed: {pdf_result['error']}")
                state.workflow_status = "pdf_generation_failed"
            else:
                state.pdf_path = pdf_result.get("output_path", "")
                state.workflow_status = "completed"
                print(f"✅ PDF Generated successfully: {state.pdf_path}")
            
            state.add_message("Generate business plan PDF")
            state.add_message(f"Business plan PDF generated: {state.pdf_path}")
            
            return state
            
        except Exception as e:
            error_msg = f"PDF generation node failed: {str(e)}"
            state.add_error(error_msg)
            state.workflow_status = "pdf_generation_failed"
            print(f"❌ {error_msg}")
            return state
    
    def generate_business_plan(self, business_idea: str, industry: str, 
                             initial_investment: float = 100000) -> Dict[str, Any]:
        """Execute the complete business plan generation workflow."""
        try:
            print(f"🚀 Starting Business Plan Generation for: {business_idea}")
            print(f"📊 Industry: {industry}")
            print(f"💵 Initial Investment: ${initial_investment:,.2f}")
            print("=" * 60)
            
            # Initialize state
            state = BusinessPlanWorkflowState()
            state.business_idea = business_idea
            state.industry = industry
            state.initial_investment = initial_investment
            
            # Execute workflow sequentially
            state = self._market_analysis_node(state)
            if state.workflow_status != "market_analysis_completed":
                return state.to_dict()
            
            state = self._financial_analysis_node(state)
            if state.workflow_status != "financial_analysis_completed":
                return state.to_dict()
            
            state = self._product_strategy_node(state)
            if state.workflow_status != "product_strategy_completed":
                return state.to_dict()
            
            state = self._synthesis_node(state)
            if state.workflow_status != "synthesis_completed":
                return state.to_dict()
            
            state = self._pdf_generation_node(state)
            
            print("=" * 60)
            if state.workflow_status == "completed":
                print("🎉 Business Plan Generation Completed Successfully!")
                print(f"📄 PDF Available at: {state.pdf_path}")
            else:
                print("⚠️ Business Plan Generation Completed with Errors")
                print(f"Status: {state.workflow_status}")
                for error in state.errors:
                    print(f"   ❌ {error}")
            
            return state.to_dict()
            
        except Exception as e:
            error_msg = f"Workflow execution failed: {str(e)}"
            print(f"❌ {error_msg}")
            return {
                "error": error_msg,
                "workflow_status": "failed",
                "timestamp": datetime.now().isoformat()
            }
    
    def get_workflow_status(self, state: BusinessPlanWorkflowState) -> str:
        """Get current workflow status."""
        return state.workflow_status
    
    def validate_inputs(self, business_idea: str, industry: str, initial_investment: float) -> List[str]:
        """Validate workflow inputs."""
        errors = []
        
        if not business_idea or len(business_idea.strip()) < 10:
            errors.append("Business idea must be at least 10 characters long")
        
        if not industry or len(industry.strip()) < 3:
            errors.append("Industry must be specified and at least 3 characters long")
        
        if initial_investment <= 0:
            errors.append("Initial investment must be greater than 0")
        
        if initial_investment > 10000000:  # 10M limit for demo
            errors.append("Initial investment should be reasonable (max 10M for demo)")
        
        return errors


# Factory function to create workflow
def create_business_plan_workflow(model_name: str = "llama3.2") -> BusinessPlanWorkflow:
    """Create and return a BusinessPlanWorkflow instance."""
    return BusinessPlanWorkflow(model_name)
