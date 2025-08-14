"""Source package for the Multi-Agent Business Plan Generator."""

# Main components
from src.workflow.business_plan_workflow import create_business_plan_workflow
from src.agents.market_analyst import MarketAnalystAgent
from src.agents.finance_expert import FinanceExpertAgent
from src.agents.product_manager import ProductManagerAgent
from src.synthesis.synthesis_node import SynthesisNode
from src.dashboard.financial_dashboard import create_financial_dashboard

__version__ = "1.2.0"

__all__ = [
    'create_business_plan_workflow',
    'MarketAnalystAgent',
    'FinanceExpertAgent',
    'ProductManagerAgent',
    'SynthesisNode',
    'create_financial_dashboard'
]
