"""Dedicated Dashboard Application for Business Plan Analytics."""

import streamlit as st
import json
import os
from datetime import datetime
import sys
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.dashboard.financial_dashboard import create_financial_dashboard


def main():
    """Main dashboard application."""
    st.set_page_config(
        page_title="Business Plan Analytics Dashboard",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .sidebar .sidebar-content {
        background-color: #262730;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-header">📊 Business Plan Analytics Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("### Interactive Financial Analysis & Reporting")
    
    # Sidebar for data loading
    with st.sidebar:
        st.header("📁 Data Input")
        
        # Option to load existing business plan data
        data_source = st.radio(
            "Select Data Source",
            ["Upload JSON File", "Sample Data", "Live Demo Data"]
        )
        
        business_plan_data = None
        
        if data_source == "Upload JSON File":
            uploaded_file = st.file_uploader("Choose a business plan JSON file", type="json")
            if uploaded_file is not None:
                try:
                    business_plan_data = json.load(uploaded_file)
                    st.success("✅ Data loaded successfully!")
                except Exception as e:
                    st.error(f"❌ Error loading file: {str(e)}")
        
        elif data_source == "Sample Data":
            business_plan_data = load_sample_data()
            st.success("✅ Sample data loaded!")
        
        elif data_source == "Live Demo Data":
            demo_files = get_demo_files()
            if demo_files:
                selected_file = st.selectbox("Select Demo File", demo_files)
                if selected_file:
                    try:
                        with open(os.path.join("output/reports", selected_file), 'r') as f:
                            business_plan_data = json.load(f)
                        st.success("✅ Demo data loaded!")
                    except Exception as e:
                        st.error(f"❌ Error loading demo file: {str(e)}")
            else:
                st.info("No demo files found. Generate a business plan first.")
        
        # Dashboard configuration
        st.header("⚙️ Dashboard Settings")
        
        show_kpi = st.checkbox("Show KPI Dashboard", value=True)
        show_revenue = st.checkbox("Show Revenue Projections", value=True)
        show_pie_charts = st.checkbox("Show Distribution Charts", value=True)
        show_funding = st.checkbox("Show Funding Analysis", value=True)
        show_market = st.checkbox("Show Market Projections", value=True)
        
        # Export options
        st.header("💾 Export Options")
        if st.button("🔄 Refresh Dashboard"):
            st.rerun()
    
    # Main dashboard content
    if business_plan_data:
        create_comprehensive_dashboard(
            business_plan_data, 
            show_kpi, show_revenue, show_pie_charts, 
            show_funding, show_market
        )
    else:
        show_welcome_screen()


def create_comprehensive_dashboard(data, show_kpi, show_revenue, show_pie_charts, show_funding, show_market):
    """Create the comprehensive dashboard layout."""
    dashboard = create_financial_dashboard()
    
    # Extract financial data
    financial_analysis = data.get('financial_analysis', {})
    financial_projections = financial_analysis.get('financial_projections', {})
    financial_metrics = financial_projections.get('financial_metrics', {})
    
    if not financial_metrics:
        st.error("❌ No financial data found in the uploaded file")
        return
    
    # Business overview section
    st.header("🏢 Business Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Business Idea",
            value=data.get('business_idea', 'N/A')[:20] + "..." if len(data.get('business_idea', '')) > 20 else data.get('business_idea', 'N/A')
        )
    
    with col2:
        st.metric(
            label="Industry",
            value=data.get('industry', 'N/A')
        )
    
    with col3:
        total_revenue = sum([financial_metrics.get(f'year_{i}', {}).get('revenue', 0) for i in range(1, 6)])
        st.metric(
            label="5-Year Revenue",
            value=f"${total_revenue:,.0f}"
        )
    
    with col4:
        final_profit = financial_metrics.get('year_5', {}).get('net_profit', 0)
        st.metric(
            label="Year 5 Profit",
            value=f"${final_profit:,.0f}",
            delta=f"{financial_metrics.get('year_5', {}).get('net_margin', 0):.1f}% margin"
        )
    
    st.divider()
    
    # KPI Dashboard
    if show_kpi:
        st.header("🎯 Key Performance Indicators")
        kpi_chart = dashboard.create_kpi_dashboard(financial_projections)
        st.plotly_chart(kpi_chart, use_container_width=True)
        st.divider()
    
    # Revenue and Projections
    if show_revenue:
        st.header("📈 Financial Projections Analysis")
        revenue_chart = dashboard.create_revenue_projection_chart(financial_metrics)
        st.plotly_chart(revenue_chart, use_container_width=True)
        
        # Additional revenue insights
        create_revenue_insights(financial_metrics)
        st.divider()
    
    # Distribution Charts
    if show_pie_charts:
        st.header("🥧 Financial Distribution Analysis")
        pie_charts = dashboard.create_financial_metrics_pie_charts(financial_metrics)
        
        # Display pie charts in a grid
        num_charts = len(pie_charts)
        if num_charts > 0:
            cols = st.columns(min(3, num_charts))
            for i, chart in enumerate(pie_charts):
                with cols[i % 3]:
                    st.plotly_chart(chart, use_container_width=True)
        st.divider()
    
    # Funding and Market Analysis
    col_left, col_right = st.columns(2)
    
    with col_left:
        if show_funding:
            st.header("💰 Funding Analysis")
            funding_chart = dashboard.create_funding_requirements_chart({})
            st.plotly_chart(funding_chart, use_container_width=True)
    
    with col_right:
        if show_market:
            st.header("📊 Market Projections")
            market_chart = dashboard.create_market_share_projection({})
            st.plotly_chart(market_chart, use_container_width=True)
    
    # Detailed Financial Table
    st.header("📋 Detailed Financial Data")
    create_enhanced_financial_table(financial_metrics)
    
    # Analytics Summary
    st.header("📊 Financial Analytics Summary")
    create_analytics_summary(financial_metrics, data)


def create_revenue_insights(financial_metrics):
    """Create additional revenue insights."""
    st.subheader("📊 Revenue Insights")
    
    col1, col2, col3 = st.columns(3)
    
    # Calculate insights
    revenues = [financial_metrics.get(f'year_{i}', {}).get('revenue', 0) for i in range(1, 6)]
    
    with col1:
        # Growth rate calculation
        growth_rates = []
        for i in range(1, len(revenues)):
            if revenues[i-1] > 0:
                growth_rate = ((revenues[i] - revenues[i-1]) / revenues[i-1]) * 100
                growth_rates.append(growth_rate)
        
        avg_growth = sum(growth_rates) / len(growth_rates) if growth_rates else 0
        st.metric(
            label="Average Growth Rate",
            value=f"{avg_growth:.1f}%"
        )
    
    with col2:
        # Peak revenue year
        peak_revenue = max(revenues) if revenues else 0
        peak_year = revenues.index(peak_revenue) + 1 if revenues else 0
        st.metric(
            label="Peak Revenue Year",
            value=f"Year {peak_year}",
            delta=f"${peak_revenue:,.0f}"
        )
    
    with col3:
        # Revenue volatility
        revenue_std = pd.Series(revenues).std() if revenues else 0
        revenue_mean = pd.Series(revenues).mean() if revenues else 0
        volatility = (revenue_std / revenue_mean * 100) if revenue_mean > 0 else 0
        st.metric(
            label="Revenue Volatility",
            value=f"{volatility:.1f}%"
        )


def create_enhanced_financial_table(financial_metrics):
    """Create an enhanced financial data table."""
    if not financial_metrics:
        st.warning("No financial data available")
        return
    
    # Prepare comprehensive data
    data_rows = []
    
    for year in range(1, 6):
        year_key = f"year_{year}"
        if year_key in financial_metrics:
            year_data = financial_metrics[year_key]
            
            row = {
                'Year': year,
                'Revenue': year_data.get('revenue', 0),
                'Gross Profit': year_data.get('gross_profit', 0),
                'Net Profit': year_data.get('net_profit', 0),
                'Gross Margin (%)': year_data.get('gross_margin', 0),
                'Net Margin (%)': year_data.get('net_margin', 0)
            }
            
            # Calculate additional metrics
            if year > 1:
                prev_year_key = f"year_{year-1}"
                if prev_year_key in financial_metrics:
                    prev_revenue = financial_metrics[prev_year_key].get('revenue', 0)
                    if prev_revenue > 0:
                        growth_rate = ((row['Revenue'] - prev_revenue) / prev_revenue) * 100
                        row['Growth Rate (%)'] = growth_rate
                    else:
                        row['Growth Rate (%)'] = 0
                else:
                    row['Growth Rate (%)'] = 0
            else:
                row['Growth Rate (%)'] = 0
            
            data_rows.append(row)
    
    if data_rows:
        df = pd.DataFrame(data_rows)
        
        # Format the dataframe for better display
        df_display = df.copy()
        df_display['Revenue'] = df_display['Revenue'].apply(lambda x: f"${x:,.0f}")
        df_display['Gross Profit'] = df_display['Gross Profit'].apply(lambda x: f"${x:,.0f}")
        df_display['Net Profit'] = df_display['Net Profit'].apply(lambda x: f"${x:,.0f}")
        df_display['Gross Margin (%)'] = df_display['Gross Margin (%)'].apply(lambda x: f"{x:.1f}%")
        df_display['Net Margin (%)'] = df_display['Net Margin (%)'].apply(lambda x: f"{x:.1f}%")
        df_display['Growth Rate (%)'] = df_display['Growth Rate (%)'].apply(lambda x: f"{x:.1f}%")
        
        st.dataframe(df_display, use_container_width=True)
        
        # Download options
        col1, col2 = st.columns(2)
        
        with col1:
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"financial_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            try:
                import xlsxwriter
                excel_buffer = io.BytesIO()
                with pd.ExcelWriter(excel_buffer, engine='xlsxwriter') as writer:
                    df.to_excel(writer, sheet_name='Financial_Data', index=False)
                
                st.download_button(
                    label="📊 Download Excel",
                    data=excel_buffer.getvalue(),
                    file_name=f"financial_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            except ImportError:
                st.info("💡 Install xlsxwriter for Excel export: pip install xlsxwriter")


def create_analytics_summary(financial_metrics, data):
    """Create analytics summary with key insights."""
    if not financial_metrics:
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Growth Analysis")
        
        # Revenue analysis
        revenues = [financial_metrics.get(f'year_{i}', {}).get('revenue', 0) for i in range(1, 6)]
        total_revenue = sum(revenues)
        
        st.write(f"**Total 5-Year Revenue:** ${total_revenue:,.0f}")
        
        if len(revenues) >= 2:
            cagr = ((revenues[-1] / revenues[0]) ** (1/4) - 1) * 100 if revenues[0] > 0 else 0
            st.write(f"**Revenue CAGR:** {cagr:.1f}%")
        
        # Profitability analysis
        profits = [financial_metrics.get(f'year_{i}', {}).get('net_profit', 0) for i in range(1, 6)]
        profitable_years = sum(1 for p in profits if p > 0)
        st.write(f"**Profitable Years:** {profitable_years}/5")
        
        breakeven_year = next((i+1 for i, p in enumerate(profits) if p > 0), "Not achieved")
        st.write(f"**Break-even Year:** {breakeven_year}")
    
    with col2:
        st.subheader("💰 Investment Analysis")
        
        initial_investment = data.get('initial_investment', 100000)
        total_profit = sum([financial_metrics.get(f'year_{i}', {}).get('net_profit', 0) for i in range(1, 6)])
        
        roi = (total_profit / initial_investment) * 100 if initial_investment > 0 else 0
        st.write(f"**5-Year ROI:** {roi:.1f}%")
        
        payback_period = calculate_payback_period(profits, initial_investment)
        st.write(f"**Payback Period:** {payback_period}")
        
        # Risk assessment
        profit_margins = [financial_metrics.get(f'year_{i}', {}).get('net_margin', 0) for i in range(1, 6)]
        margin_volatility = pd.Series(profit_margins).std() if profit_margins else 0
        
        risk_level = "Low" if margin_volatility < 5 else "Medium" if margin_volatility < 10 else "High"
        st.write(f"**Risk Level:** {risk_level} (margin volatility: {margin_volatility:.1f}%)")


def calculate_payback_period(profits, initial_investment):
    """Calculate payback period in years."""
    cumulative_profit = 0
    for i, profit in enumerate(profits):
        cumulative_profit += profit
        if cumulative_profit >= initial_investment:
            return f"{i+1} years"
    return "Beyond 5 years"


def load_sample_data():
    """Load sample business plan data for demonstration."""
    return {
        "business_idea": "AI-powered food delivery service",
        "industry": "Technology",
        "initial_investment": 150000,
        "financial_analysis": {
            "financial_projections": {
                "financial_metrics": {
                    "year_1": {"revenue": 75000, "gross_profit": 48750, "net_profit": 15000, "gross_margin": 65.0, "net_margin": 20.0},
                    "year_2": {"revenue": 125000, "gross_profit": 81250, "net_profit": 31250, "gross_margin": 65.0, "net_margin": 25.0},
                    "year_3": {"revenue": 200000, "gross_profit": 130000, "net_profit": 60000, "gross_margin": 65.0, "net_margin": 30.0},
                    "year_4": {"revenue": 320000, "gross_profit": 208000, "net_profit": 112000, "gross_margin": 65.0, "net_margin": 35.0},
                    "year_5": {"revenue": 500000, "gross_profit": 325000, "net_profit": 200000, "gross_margin": 65.0, "net_margin": 40.0}
                }
            }
        }
    }


def get_demo_files():
    """Get list of available demo files."""
    reports_dir = "output/reports"
    if not os.path.exists(reports_dir):
        return []
    
    demo_files = []
    for file in os.listdir(reports_dir):
        if file.endswith('.json') and 'business_plan_data' in file:
            demo_files.append(file)
    
    return demo_files


def show_welcome_screen():
    """Show welcome screen when no data is loaded."""
    st.info("👋 Welcome to the Business Plan Analytics Dashboard!")
    
    st.markdown("""
    ### 🚀 Getting Started
    
    1. **Upload Data**: Use the sidebar to upload a business plan JSON file
    2. **Try Sample Data**: Load sample data to explore dashboard features
    3. **View Demo Files**: Select from previously generated business plans
    
    ### 📊 Dashboard Features
    
    - **Interactive KPI Dashboard** - Key performance indicators with gauges and metrics
    - **Revenue Projections** - Multi-chart analysis of financial growth
    - **Distribution Charts** - Pie charts showing financial breakdowns
    - **Funding Analysis** - Investment requirements and equity dilution
    - **Market Projections** - Market share and growth visualizations
    - **Detailed Tables** - Comprehensive financial data with export options
    
    ### 💡 Tips
    
    - Use the sidebar checkboxes to customize which sections to display
    - All charts are interactive - hover, zoom, and pan for detailed views
    - Export individual charts or download complete datasets
    - Refresh the dashboard after making configuration changes
    """)


if __name__ == "__main__":
    import io
    main()
