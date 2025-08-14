"""Interactive Financial Dashboard with charts and visualizations."""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import streamlit as st
from typing import Dict, Any, List
from datetime import datetime, timedelta
import json


class FinancialDashboard:
    """Interactive financial dashboard with comprehensive visualizations."""
    
    def __init__(self):
        self.colors = {
            'primary': '#3498db',
            'secondary': '#2ecc71', 
            'accent': '#e74c3c',
            'warning': '#f39c12',
            'info': '#9b59b6',
            'success': '#27ae60',
            'background': '#ecf0f1'
        }
    
    def create_revenue_projection_chart(self, financial_metrics: Dict[str, Any]) -> go.Figure:
        """Create interactive revenue projection chart."""
        if not financial_metrics:
            return self._create_empty_chart("No financial data available")
        
        # Extract revenue data
        years = []
        revenues = []
        gross_profits = []
        net_profits = []
        
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics:
                years.append(f"Year {year}")
                revenues.append(financial_metrics[year_key].get('revenue', 0))
                gross_profits.append(financial_metrics[year_key].get('gross_profit', 0))
                net_profits.append(financial_metrics[year_key].get('net_profit', 0))
        
        if not years:
            return self._create_empty_chart("No revenue data available")
        
        # Create subplot figure
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Revenue Growth Projection', 'Profit Analysis', 
                          'Revenue Breakdown', 'Growth Rate'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"type": "pie"}, {"secondary_y": False}]]
        )
        
        # Revenue growth line chart
        fig.add_trace(
            go.Scatter(x=years, y=revenues, mode='lines+markers',
                      name='Revenue', line=dict(color=self.colors['primary'], width=3),
                      marker=dict(size=8)),
            row=1, col=1
        )
        
        # Profit analysis bar chart
        fig.add_trace(
            go.Bar(x=years, y=gross_profits, name='Gross Profit',
                  marker_color=self.colors['secondary']),
            row=1, col=2
        )
        fig.add_trace(
            go.Bar(x=years, y=net_profits, name='Net Profit',
                  marker_color=self.colors['accent']),
            row=1, col=2
        )
        
        # Revenue breakdown pie chart (Year 5)
        if len(revenues) >= 5:
            year5_revenue = revenues[4]
            year5_gross = gross_profits[4] if len(gross_profits) >= 5 else 0
            year5_expenses = year5_revenue - year5_gross if year5_gross else year5_revenue * 0.4
            
            fig.add_trace(
                go.Pie(labels=['Gross Profit', 'Expenses'],
                      values=[year5_gross, year5_expenses],
                      hole=0.4,
                      marker=dict(colors=[self.colors['success'], self.colors['warning']])),
                row=2, col=1
            )
        
        # Growth rate calculation and display
        growth_rates = []
        for i in range(1, len(revenues)):
            if revenues[i-1] > 0:
                growth_rate = ((revenues[i] - revenues[i-1]) / revenues[i-1]) * 100
                growth_rates.append(growth_rate)
            else:
                growth_rates.append(0)
        
        if growth_rates:
            fig.add_trace(
                go.Bar(x=years[1:], y=growth_rates, name='Growth Rate (%)',
                      marker_color=self.colors['info']),
                row=2, col=2
            )
        
        # Update layout
        fig.update_layout(
            height=800,
            title_text="Financial Projections Dashboard",
            title_font_size=20,
            showlegend=True,
            template="plotly_white"
        )
        
        return fig
    
    def create_financial_metrics_pie_charts(self, financial_metrics: Dict[str, Any]) -> List[go.Figure]:
        """Create multiple pie charts for different financial metrics."""
        charts = []
        
        if not financial_metrics:
            return [self._create_empty_chart("No financial data available")]
        
        # Revenue Distribution over Years
        years = []
        revenues = []
        
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics and 'revenue' in financial_metrics[year_key]:
                years.append(f"Year {year}")
                revenues.append(financial_metrics[year_key]['revenue'])
        
        if revenues:
            fig1 = go.Figure(data=[go.Pie(
                labels=years,
                values=revenues,
                hole=0.4,
                textinfo='label+percent',
                textposition='outside',
                marker=dict(colors=px.colors.qualitative.Set3)
            )])
            
            fig1.update_layout(
                title="Revenue Distribution Across Years",
                title_font_size=16,
                height=400,
                template="plotly_white"
            )
            charts.append(fig1)
        
        # Profit Margin Analysis (Year 5)
        if 'year_5' in financial_metrics:
            year5_data = financial_metrics['year_5']
            revenue = year5_data.get('revenue', 0)
            gross_profit = year5_data.get('gross_profit', 0)
            net_profit = year5_data.get('net_profit', 0)
            
            if revenue > 0:
                costs = revenue - gross_profit
                operating_expenses = gross_profit - net_profit if net_profit > 0 else gross_profit * 0.7
                
                fig2 = go.Figure(data=[go.Pie(
                    labels=['Net Profit', 'Operating Expenses', 'Cost of Goods Sold'],
                    values=[net_profit, operating_expenses, costs],
                    hole=0.4,
                    textinfo='label+percent',
                    marker=dict(colors=[self.colors['success'], self.colors['warning'], self.colors['accent']])
                )])
                
                fig2.update_layout(
                    title="Year 5 Profit Structure",
                    title_font_size=16,
                    height=400,
                    template="plotly_white"
                )
                charts.append(fig2)
        
        # Cumulative Profit Distribution
        cumulative_profits = []
        profit_years = []
        
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics and 'net_profit' in financial_metrics[year_key]:
                profit = financial_metrics[year_key]['net_profit']
                if profit > 0:  # Only include profitable years
                    profit_years.append(f"Year {year}")
                    cumulative_profits.append(profit)
        
        if cumulative_profits:
            fig3 = go.Figure(data=[go.Pie(
                labels=profit_years,
                values=cumulative_profits,
                hole=0.4,
                textinfo='label+percent',
                marker=dict(colors=px.colors.qualitative.Pastel)
            )])
            
            fig3.update_layout(
                title="Profit Contribution by Year",
                title_font_size=16,
                height=400,
                template="plotly_white"
            )
            charts.append(fig3)
        
        return charts if charts else [self._create_empty_chart("No data for pie charts")]
    
    def create_kpi_dashboard(self, financial_data: Dict[str, Any]) -> go.Figure:
        """Create KPI dashboard with key financial indicators."""
        if not financial_data or 'financial_metrics' not in financial_data:
            return self._create_empty_chart("No financial data available")
        
        financial_metrics = financial_data['financial_metrics']
        
        # Calculate KPIs
        kpis = self._calculate_kpis(financial_metrics)
        
        # Create KPI visualization
        fig = make_subplots(
            rows=2, cols=3,
            subplot_titles=('Total Revenue (5Y)', 'Average Growth Rate', 'Break-even Point',
                          'Profit Margin Trend', 'ROI Projection', 'Cash Flow Summary'),
            specs=[[{"type": "indicator"}, {"type": "indicator"}, {"type": "indicator"}],
                   [{"secondary_y": False}, {"type": "indicator"}, {"secondary_y": False}]]
        )
        
        # Total Revenue KPI
        fig.add_trace(
            go.Indicator(
                mode="number",
                value=kpis['total_revenue'],
                title={"text": "Total 5-Year Revenue"},
                number={'prefix': "$", 'valueformat': ',.0f'},
                domain={'x': [0, 1], 'y': [0, 1]}
            ),
            row=1, col=1
        )
        
        # Average Growth Rate KPI
        fig.add_trace(
            go.Indicator(
                mode="gauge+number",
                value=kpis['avg_growth_rate'],
                title={'text': "Avg Growth Rate"},
                number={'suffix': "%"},
                gauge={'axis': {'range': [None, 50]},
                       'bar': {'color': self.colors['primary']},
                       'steps': [{'range': [0, 10], 'color': self.colors['accent']},
                                {'range': [10, 25], 'color': self.colors['warning']},
                                {'range': [25, 50], 'color': self.colors['success']}],
                       'threshold': {'line': {'color': "red", 'width': 4},
                                   'thickness': 0.75, 'value': 20}}
            ),
            row=1, col=2
        )
        
        # Break-even indicator
        fig.add_trace(
            go.Indicator(
                mode="number",
                value=kpis['breakeven_year'],
                title={"text": "Break-even Year"},
                number={'valueformat': '.1f'},
            ),
            row=1, col=3
        )
        
        # Profit margin trend
        if kpis['margin_trend']:
            years = list(range(1, len(kpis['margin_trend']) + 1))
            fig.add_trace(
                go.Scatter(x=years, y=kpis['margin_trend'],
                          mode='lines+markers',
                          name='Profit Margin %',
                          line=dict(color=self.colors['secondary'], width=3)),
                row=2, col=1
            )
        
        # ROI Projection
        fig.add_trace(
            go.Indicator(
                mode="gauge+number",
                value=kpis['projected_roi'],
                title={'text': "5-Year ROI"},
                number={'suffix': "%"},
                gauge={'axis': {'range': [0, 500]},
                       'bar': {'color': self.colors['success']},
                       'steps': [{'range': [0, 100], 'color': self.colors['accent']},
                                {'range': [100, 200], 'color': self.colors['warning']},
                                {'range': [200, 500], 'color': self.colors['success']}]}
            ),
            row=2, col=2
        )
        
        # Cash flow summary
        if kpis['cash_flow']:
            years = list(range(1, len(kpis['cash_flow']) + 1))
            fig.add_trace(
                go.Bar(x=years, y=kpis['cash_flow'],
                      name='Net Cash Flow',
                      marker_color=self.colors['info']),
                row=2, col=3
            )
        
        fig.update_layout(
            height=800,
            title_text="Financial KPI Dashboard",
            title_font_size=20,
            template="plotly_white"
        )
        
        return fig
    
    def create_funding_requirements_chart(self, funding_data: Dict[str, Any]) -> go.Figure:
        """Create funding requirements visualization."""
        # Sample funding data structure
        funding_stages = ['Bootstrap', 'Seed', 'Series A', 'Series B', 'Series C']
        funding_amounts = [50000, 500000, 2000000, 8000000, 15000000]
        equity_dilution = [0, 15, 25, 20, 15]
        
        # Create dual-axis chart
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Funding amounts bar chart
        fig.add_trace(
            go.Bar(x=funding_stages, y=funding_amounts,
                  name='Funding Amount',
                  marker_color=self.colors['primary']),
            secondary_y=False,
        )
        
        # Equity dilution line chart
        fig.add_trace(
            go.Scatter(x=funding_stages, y=equity_dilution,
                      mode='lines+markers',
                      name='Equity Dilution %',
                      line=dict(color=self.colors['accent'], width=3),
                      marker=dict(size=8)),
            secondary_y=True,
        )
        
        # Update axes
        fig.update_xaxes(title_text="Funding Stage")
        fig.update_yaxes(title_text="Funding Amount ($)", secondary_y=False)
        fig.update_yaxes(title_text="Equity Dilution (%)", secondary_y=True)
        
        fig.update_layout(
            title_text="Funding Requirements & Equity Dilution",
            title_font_size=16,
            height=500,
            template="plotly_white"
        )
        
        return fig
    
    def create_market_share_projection(self, market_data: Dict[str, Any]) -> go.Figure:
        """Create market share projection visualization."""
        # Sample market data
        years = ['Year 1', 'Year 2', 'Year 3', 'Year 4', 'Year 5']
        market_share = [0.1, 0.3, 0.8, 1.5, 2.2]  # Percentage
        market_size = [1000000000, 1100000000, 1210000000, 1331000000, 1464100000]  # Market size growth
        
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Market share area chart
        fig.add_trace(
            go.Scatter(x=years, y=market_share,
                      mode='lines+markers',
                      fill='tonexty',
                      name='Market Share %',
                      line=dict(color=self.colors['success'], width=3)),
            secondary_y=False,
        )
        
        # Market size line
        fig.add_trace(
            go.Scatter(x=years, y=market_size,
                      mode='lines+markers',
                      name='Total Market Size',
                      line=dict(color=self.colors['info'], width=2, dash='dash')),
            secondary_y=True,
        )
        
        fig.update_xaxes(title_text="Year")
        fig.update_yaxes(title_text="Market Share (%)", secondary_y=False)
        fig.update_yaxes(title_text="Market Size ($)", secondary_y=True)
        
        fig.update_layout(
            title_text="Market Share Growth Projection",
            title_font_size=16,
            height=400,
            template="plotly_white"
        )
        
        return fig
    
    def _calculate_kpis(self, financial_metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate key performance indicators."""
        total_revenue = 0
        growth_rates = []
        profit_margins = []
        cash_flows = []
        breakeven_year = None
        
        revenues = []
        net_profits = []
        
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics:
                revenue = financial_metrics[year_key].get('revenue', 0)
                net_profit = financial_metrics[year_key].get('net_profit', 0)
                
                revenues.append(revenue)
                net_profits.append(net_profit)
                total_revenue += revenue
                cash_flows.append(net_profit)
                
                # Calculate profit margin
                if revenue > 0:
                    margin = (net_profit / revenue) * 100
                    profit_margins.append(margin)
                    
                    # Check for break-even
                    if net_profit > 0 and breakeven_year is None:
                        breakeven_year = year
                
                # Calculate growth rate
                if year > 1 and len(revenues) > 1:
                    prev_revenue = revenues[-2]
                    if prev_revenue > 0:
                        growth_rate = ((revenue - prev_revenue) / prev_revenue) * 100
                        growth_rates.append(growth_rate)
        
        # Calculate average growth rate
        avg_growth_rate = sum(growth_rates) / len(growth_rates) if growth_rates else 0
        
        # Calculate projected ROI (assuming initial investment of $100k)
        initial_investment = 100000
        total_profit = sum(net_profits)
        projected_roi = (total_profit / initial_investment) * 100 if initial_investment > 0 else 0
        
        return {
            'total_revenue': total_revenue,
            'avg_growth_rate': avg_growth_rate,
            'breakeven_year': breakeven_year or 5,
            'margin_trend': profit_margins,
            'projected_roi': projected_roi,
            'cash_flow': cash_flows
        }
    
    def _create_empty_chart(self, message: str) -> go.Figure:
        """Create an empty chart with a message."""
        fig = go.Figure()
        fig.add_annotation(
            text=message,
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=16)
        )
        fig.update_layout(
            height=400,
            template="plotly_white",
            xaxis={'visible': False},
            yaxis={'visible': False}
        )
        return fig


def create_financial_dashboard() -> FinancialDashboard:
    """Factory function to create a FinancialDashboard instance."""
    return FinancialDashboard()
