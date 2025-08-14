"""Streamlit application for the Multi-Agent Business Plan Generator."""

import streamlit as st
import json
import os
from datetime import datetime
import sys
import plotly.express as px
import plotly.graph_objects as go

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.workflow.business_plan_workflow import create_business_plan_workflow
from src.utils.llm_wrapper import get_available_models
from src.utils.config import AVAILABLE_MODELS, DEFAULT_MODEL
from src.dashboard.financial_dashboard import create_financial_dashboard


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="Multi-Agent Business Plan Generator",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Header
    st.title("🚀 Multi-Agent Business Plan Generator")
    st.markdown("### Powered by LangGraph, LangChain, and Ollama")
    st.markdown("Generate comprehensive business plans using AI agents specialized in market analysis, financial projections, and product strategy.")
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Model selection
        available_models = get_available_models()
        if not available_models:
            st.error("❌ No Ollama models found. Please install and run Ollama with a model.")
            st.info("Install Ollama from https://ollama.ai and run: `ollama pull llama3.2`")
            return
        
        selected_model = st.selectbox(
            "Select LLM Model",
            options=available_models,
            index=0 if available_models else 0,
            help="Choose the Ollama model to use for all agents"
        )
        
        # Model info
        st.info(f"🤖 Using model: **{selected_model}**")
        
        # Advanced settings
        with st.expander("🔧 Advanced Settings"):
            initial_investment = st.number_input(
                "Initial Investment ($)",
                min_value=1000,
                max_value=10000000,
                value=100000,
                step=10000,
                help="Starting capital for financial projections"
            )
            
            generate_pdf = st.checkbox(
                "Generate PDF Report",
                value=True,
                help="Create a PDF business plan document"
            )
        
        # Instructions
        st.markdown("---")
        st.markdown("### 📋 Instructions")
        st.markdown("""
        1. Enter your business idea
        2. Select the industry
        3. Click 'Generate Business Plan'
        4. Wait for AI agents to analyze
        5. Download your business plan
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📝 Business Idea Input")
        
        # Business idea input
        business_idea = st.text_area(
            "Describe your business idea",
            height=120,
            placeholder="Example: A mobile app that connects local farmers directly with consumers, allowing people to buy fresh produce at better prices while supporting local agriculture...",
            help="Provide a detailed description of your business concept"
        )
        
        # Industry selection
        industries = [
            "Technology", "Healthcare", "Finance", "Retail", "Manufacturing",
            "Energy", "Automotive", "Food & Beverage", "Education", "Real Estate",
            "Entertainment", "Transportation", "Agriculture", "Consulting", "Other"
        ]
        
        industry = st.selectbox(
            "Select Industry",
            options=industries,
            help="Choose the primary industry for your business"
        )
        
        # Generate button
        generate_button = st.button(
            "🚀 Generate Business Plan",
            type="primary",
            use_container_width=True
        )
    
    with col2:
        st.header("🎯 What You'll Get")
        st.markdown("""
        **Market Analysis** 📊
        - Market size and growth
        - Competitive landscape
        - Target segments
        - Market trends
        
        **Financial Projections** 💰
        - 5-year revenue projections
        - Funding requirements
        - Business valuation
        - Financial metrics
        
        **Product Strategy** 🚀
        - Product roadmap
        - MVP specification
        - Go-to-market strategy
        - Success metrics
        
        **Synthesis Report** 📄
        - Executive summary
        - Risk analysis
        - Implementation plan
        - Professional PDF
        """)
    
    # Generation process
    if generate_button:
        if not business_idea.strip():
            st.error("❌ Please enter a business idea")
            return
        
        if len(business_idea.strip()) < 20:
            st.error("❌ Please provide a more detailed business idea (at least 20 characters)")
            return
        
        # Validate inputs
        workflow = create_business_plan_workflow(selected_model)
        validation_errors = workflow.validate_inputs(business_idea, industry, initial_investment)
        
        if validation_errors:
            for error in validation_errors:
                st.error(f"❌ {error}")
            return
        
        # Show progress
        progress_container = st.container()
        with progress_container:
            st.success("✅ Input validation passed. Starting business plan generation...")
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Initialize session state for progress tracking
            if 'workflow_progress' not in st.session_state:
                st.session_state.workflow_progress = 0
            
            try:
                # Update progress as we go
                status_text.text("🔍 Initializing agents...")
                progress_bar.progress(10)
                
                # Execute workflow
                status_text.text("🔍 Market Analyst working...")
                progress_bar.progress(25)
                
                # Run the actual workflow
                result = workflow.generate_business_plan(
                    business_idea=business_idea,
                    industry=industry,
                    initial_investment=initial_investment
                )
                
                progress_bar.progress(100)
                status_text.text("✅ Business plan generation completed!")
                
                # Display results
                display_results(result, generate_pdf)
                
            except Exception as e:
                st.error(f"❌ Error generating business plan: {str(e)}")
                st.info("Please check that Ollama is running and the selected model is available.")


def display_results(result: dict, generate_pdf: bool = True):
    """Display the generated business plan results."""
    if "error" in result:
        st.error(f"❌ Generation failed: {result['error']}")
        return
    
    st.success("🎉 Business Plan Generated Successfully!")
    
    # Show completion status
    status = result.get('workflow_status', 'unknown')
    if status == 'completed':
        st.success(f"✅ Status: {status}")
    else:
        st.warning(f"⚠️ Status: {status}")
    
    # Display errors if any
    if result.get('errors'):
        with st.expander("⚠️ Warnings and Errors"):
            for error in result['errors']:
                st.warning(error)
    
    # Tabs for different sections
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📋 Executive Summary",
        "📊 Market Analysis", 
        "💰 Financial Analysis",
        "📈 Interactive Dashboard",
        "🚀 Product Strategy",
        "📄 Final Report"
    ])
    
    with tab1:
        st.header("Executive Summary")
        if result.get('business_plan', {}).get('executive_synthesis'):
            executive_summary = result['business_plan']['executive_synthesis'].get('executive_synthesis', 'No summary available')
            st.markdown(executive_summary)
        else:
            st.info("Executive summary not available")
    
    with tab2:
        st.header("Market Analysis")
        market_analysis = result.get('market_analysis', {})
        
        if market_analysis.get('executive_summary'):
            st.subheader("Market Summary")
            st.markdown(market_analysis['executive_summary'])
        
        # Market opportunity
        if market_analysis.get('market_opportunity'):
            with st.expander("🎯 Market Opportunity"):
                st.markdown(market_analysis['market_opportunity'].get('analysis', 'No analysis available'))
        
        # Competitive analysis
        if market_analysis.get('competitive_analysis'):
            with st.expander("🏆 Competitive Analysis"):
                st.markdown(market_analysis['competitive_analysis'].get('competitive_analysis', 'No analysis available'))
    
    with tab3:
        st.header("Financial Analysis")
        financial_analysis = result.get('financial_analysis', {})
        
        if financial_analysis.get('executive_summary'):
            st.subheader("Financial Summary")
            st.markdown(financial_analysis['executive_summary'])
        
        # Financial projections
        if financial_analysis.get('financial_projections'):
            with st.expander("📈 Financial Projections"):
                projections = financial_analysis['financial_projections']
                st.markdown(projections.get('financial_analysis', 'No projections available'))
                
                # Show financial metrics table if available
                if projections.get('financial_metrics'):
                    display_financial_metrics(projections['financial_metrics'])
        
        # Funding analysis
        if financial_analysis.get('funding_analysis'):
            with st.expander("💵 Funding Analysis"):
                st.markdown(financial_analysis['funding_analysis'].get('funding_analysis', 'No analysis available'))
    
    with tab4:
        st.header("📈 Interactive Financial Dashboard")
        create_interactive_dashboard(result)
    
    with tab5:
        st.header("Product Strategy")
        product_strategy = result.get('product_strategy', {})
        
        if product_strategy.get('executive_summary'):
            st.subheader("Product Summary")
            st.markdown(product_strategy['executive_summary'])
        
        # Product strategy details
        if product_strategy.get('product_strategy'):
            with st.expander("🎯 Product Strategy"):
                st.markdown(product_strategy['product_strategy'].get('product_strategy', 'No strategy available'))
        
        # Product roadmap
        if product_strategy.get('product_roadmap'):
            with st.expander("🗺️ Product Roadmap"):
                st.markdown(product_strategy['product_roadmap'].get('product_roadmap', 'No roadmap available'))
    
    with tab6:
        st.header("Complete Business Plan")
        
        # PDF download
        pdf_path = result.get('pdf_path', '')
        if pdf_path and os.path.exists(pdf_path):
            st.success(f"📄 PDF Generated: {pdf_path}")
            
            # Provide download button
            try:
                with open(pdf_path, "rb") as pdf_file:
                    pdf_bytes = pdf_file.read()
                
                st.download_button(
                    label="📥 Download Business Plan PDF",
                    data=pdf_bytes,
                    file_name=f"business_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                    mime="application/pdf",
                    type="primary"
                )
            except Exception as e:
                st.error(f"Error reading PDF file: {str(e)}")
        else:
            st.info("PDF generation was not completed or file not found.")
        
        # Raw data download
        with st.expander("📊 Download Raw Data (JSON)"):
            st.json(result)
            
            json_data = json.dumps(result, indent=2)
            st.download_button(
                label="📥 Download JSON Data",
                data=json_data,
                file_name=f"business_plan_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )


def create_interactive_dashboard(result: dict):
    """Create interactive financial dashboard with charts and graphs."""
    dashboard = create_financial_dashboard()
    
    # Get financial data
    financial_analysis = result.get('financial_analysis', {})
    financial_projections = financial_analysis.get('financial_projections', {})
    financial_metrics = financial_projections.get('financial_metrics', {})
    
    if not financial_metrics:
        st.warning("⚠️ No financial data available for dashboard")
        return
    
    # Main Financial Dashboard
    st.subheader("🎯 Financial KPI Dashboard")
    kpi_chart = dashboard.create_kpi_dashboard(financial_projections)
    st.plotly_chart(kpi_chart, use_container_width=True)
    
    # Revenue Projections
    st.subheader("📈 Revenue & Profit Projections")
    revenue_chart = dashboard.create_revenue_projection_chart(financial_metrics)
    st.plotly_chart(revenue_chart, use_container_width=True)
    
    # Pie Charts Section
    st.subheader("🥧 Financial Distribution Analysis")
    col1, col2 = st.columns(2)
    
    pie_charts = dashboard.create_financial_metrics_pie_charts(financial_metrics)
    
    for i, chart in enumerate(pie_charts[:4]):  # Show up to 4 pie charts
        if i % 2 == 0:
            with col1:
                st.plotly_chart(chart, use_container_width=True)
        else:
            with col2:
                st.plotly_chart(chart, use_container_width=True)
    
    # Additional Charts
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("💰 Funding Requirements")
        funding_chart = dashboard.create_funding_requirements_chart({})
        st.plotly_chart(funding_chart, use_container_width=True)
    
    with col4:
        st.subheader("📊 Market Share Projection")
        market_chart = dashboard.create_market_share_projection({})
        st.plotly_chart(market_chart, use_container_width=True)
    
    # Interactive Data Table
    st.subheader("📋 Financial Data Table")
    display_financial_metrics(financial_metrics)
    
    # Download Charts
    st.subheader("💾 Export Dashboard")
    col5, col6, col7 = st.columns(3)
    
    with col5:
        if st.button("📊 Download KPI Chart"):
            try:
                kpi_chart.write_html("output/charts/kpi_dashboard.html")
                st.success("KPI chart saved to output/charts/")
            except Exception as e:
                st.error(f"Error saving chart: {str(e)}")
    
    with col6:
        if st.button("📈 Download Revenue Chart"):
            try:
                revenue_chart.write_html("output/charts/revenue_projections.html")
                st.success("Revenue chart saved to output/charts/")
            except Exception as e:
                st.error(f"Error saving chart: {str(e)}")
    
    with col7:
        if st.button("📄 Download All Charts"):
            try:
                os.makedirs("output/charts", exist_ok=True)
                kpi_chart.write_html("output/charts/kpi_dashboard.html")
                revenue_chart.write_html("output/charts/revenue_projections.html")
                
                for i, chart in enumerate(pie_charts):
                    chart.write_html(f"output/charts/pie_chart_{i+1}.html")
                
                st.success("All charts saved to output/charts/")
            except Exception as e:
                st.error(f"Error saving charts: {str(e)}")


def display_financial_metrics(financial_metrics: dict):
    """Display financial metrics in a table format."""
    if not financial_metrics:
        return
    
    st.subheader("Financial Projections Table")
    
    # Prepare data for table
    years = []
    revenues = []
    gross_profits = []
    net_profits = []
    gross_margins = []
    net_margins = []
    
    for year in range(1, 6):
        year_key = f"year_{year}"
        if year_key in financial_metrics:
            years.append(f"Year {year}")
            revenues.append(f"${financial_metrics[year_key].get('revenue', 0):,.0f}")
            gross_profits.append(f"${financial_metrics[year_key].get('gross_profit', 0):,.0f}")
            net_profits.append(f"${financial_metrics[year_key].get('net_profit', 0):,.0f}")
            gross_margins.append(f"{financial_metrics[year_key].get('gross_margin', 0):.1f}%")
            net_margins.append(f"{financial_metrics[year_key].get('net_margin', 0):.1f}%")
    
    if years:
        import pandas as pd
        
        df = pd.DataFrame({
            'Year': years,
            'Revenue': revenues,
            'Gross Profit': gross_profits,
            'Net Profit': net_profits,
            'Gross Margin': gross_margins,
            'Net Margin': net_margins
        })
        
        st.dataframe(df, use_container_width=True)
        
        # Add download button for CSV
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Financial Data (CSV)",
            data=csv,
            file_name=f"financial_projections_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )


if __name__ == "__main__":
    main()
