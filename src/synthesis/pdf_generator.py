"""PDF Generator for business plan synthesis."""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from datetime import datetime
from typing import Dict, Any, List
import os
import json


class BusinessPlanPDFGenerator:
    """Generates professional business plan PDFs."""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Set up custom paragraph styles."""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Title'],
            fontSize=24,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        ))
        
        # Heading style
        self.styles.add(ParagraphStyle(
            name='CustomHeading1',
            parent=self.styles['Heading1'],
            fontSize=16,
            spaceBefore=20,
            spaceAfter=12,
            textColor=colors.darkblue
        ))
        
        # Subheading style
        self.styles.add(ParagraphStyle(
            name='CustomHeading2',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceBefore=16,
            spaceAfter=8,
            textColor=colors.darkblue
        ))
        
        # Body text style
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=12,
            alignment=TA_JUSTIFY,
            leading=14
        ))
    
    def generate_business_plan(self, business_data: Dict[str, Any], output_path: str) -> str:
        """Generate complete business plan PDF."""
        try:
            # Create PDF document
            doc = SimpleDocTemplate(output_path, pagesize=A4, 
                                  rightMargin=inch, leftMargin=inch,
                                  topMargin=inch, bottomMargin=inch)
            
            # Build content
            story = []
            
            # Cover page
            story.extend(self._create_cover_page(business_data))
            story.append(PageBreak())
            
            # Table of contents
            story.extend(self._create_table_of_contents())
            story.append(PageBreak())
            
            # Executive summary
            story.extend(self._create_executive_summary(business_data))
            story.append(PageBreak())
            
            # Market analysis
            story.extend(self._create_market_analysis_section(business_data))
            story.append(PageBreak())
            
            # Product strategy
            story.extend(self._create_product_strategy_section(business_data))
            story.append(PageBreak())
            
            # Financial projections
            story.extend(self._create_financial_section(business_data))
            story.append(PageBreak())
            
            # Implementation plan
            story.extend(self._create_implementation_section(business_data))
            story.append(PageBreak())
            
            # Appendices
            story.extend(self._create_appendices(business_data))
            
            # Build PDF
            doc.build(story)
            
            return f"Business plan PDF generated successfully: {output_path}"
            
        except Exception as e:
            return f"PDF generation failed: {str(e)}"
    
    def _create_cover_page(self, business_data: Dict[str, Any]) -> List:
        """Create cover page."""
        elements = []
        
        # Title
        business_idea = business_data.get('business_idea', 'Business Plan')
        elements.append(Spacer(1, 2*inch))
        elements.append(Paragraph(f"Business Plan", self.styles['CustomTitle']))
        elements.append(Spacer(1, 0.5*inch))
        elements.append(Paragraph(f"{business_idea}", self.styles['CustomTitle']))
        
        # Date and version
        elements.append(Spacer(1, 2*inch))
        date_str = datetime.now().strftime("%B %Y")
        elements.append(Paragraph(f"Generated: {date_str}", self.styles['CustomBody']))
        elements.append(Paragraph("Confidential Business Plan", self.styles['CustomBody']))
        
        return elements
    
    def _create_table_of_contents(self) -> List:
        """Create table of contents."""
        elements = []
        
        elements.append(Paragraph("Table of Contents", self.styles['CustomHeading1']))
        elements.append(Spacer(1, 20))
        
        toc_data = [
            ["Section", "Page"],
            ["Executive Summary", "3"],
            ["Market Analysis", "4"],
            ["Product Strategy", "5"],
            ["Financial Projections", "6"],
            ["Implementation Plan", "7"],
            ["Appendices", "8"]
        ]
        
        toc_table = Table(toc_data, colWidths=[4*inch, 1*inch])
        toc_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        elements.append(toc_table)
        
        return elements
    
    def _create_executive_summary(self, business_data: Dict[str, Any]) -> List:
        """Create executive summary section."""
        elements = []
        
        elements.append(Paragraph("Executive Summary", self.styles['CustomHeading1']))
        
        # Get summaries from each agent
        market_summary = business_data.get('market_analysis', {}).get('executive_summary', 'No market summary available.')
        financial_summary = business_data.get('financial_analysis', {}).get('executive_summary', 'No financial summary available.')
        product_summary = business_data.get('product_strategy', {}).get('executive_summary', 'No product summary available.')
        
        # Business overview
        elements.append(Paragraph("Business Overview", self.styles['CustomHeading2']))
        elements.append(Paragraph(f"Business Idea: {business_data.get('business_idea', 'N/A')}", self.styles['CustomBody']))
        elements.append(Paragraph(f"Industry: {business_data.get('industry', 'N/A')}", self.styles['CustomBody']))
        
        # Market opportunity
        elements.append(Paragraph("Market Opportunity", self.styles['CustomHeading2']))
        elements.append(Paragraph(self._clean_text(market_summary), self.styles['CustomBody']))
        
        # Financial highlights
        elements.append(Paragraph("Financial Highlights", self.styles['CustomHeading2']))
        elements.append(Paragraph(self._clean_text(financial_summary), self.styles['CustomBody']))
        
        # Product strategy
        elements.append(Paragraph("Product Strategy", self.styles['CustomHeading2']))
        elements.append(Paragraph(self._clean_text(product_summary), self.styles['CustomBody']))
        
        return elements
    
    def _create_market_analysis_section(self, business_data: Dict[str, Any]) -> List:
        """Create market analysis section."""
        elements = []
        
        elements.append(Paragraph("Market Analysis", self.styles['CustomHeading1']))
        
        market_data = business_data.get('market_analysis', {})
        
        # Market opportunity
        if 'market_opportunity' in market_data:
            elements.append(Paragraph("Market Opportunity", self.styles['CustomHeading2']))
            analysis = market_data['market_opportunity'].get('analysis', 'No analysis available.')
            elements.append(Paragraph(self._clean_text(analysis), self.styles['CustomBody']))
        
        # Competitive analysis
        if 'competitive_analysis' in market_data:
            elements.append(Paragraph("Competitive Analysis", self.styles['CustomHeading2']))
            analysis = market_data['competitive_analysis'].get('competitive_analysis', 'No analysis available.')
            elements.append(Paragraph(self._clean_text(analysis), self.styles['CustomBody']))
        
        # Target segments
        if 'target_segments' in market_data:
            elements.append(Paragraph("Target Market Segments", self.styles['CustomHeading2']))
            analysis = market_data['target_segments'].get('segmentation_analysis', 'No analysis available.')
            elements.append(Paragraph(self._clean_text(analysis), self.styles['CustomBody']))
        
        return elements
    
    def _create_product_strategy_section(self, business_data: Dict[str, Any]) -> List:
        """Create product strategy section."""
        elements = []
        
        elements.append(Paragraph("Product Strategy & Implementation", self.styles['CustomHeading1']))
        
        product_data = business_data.get('product_strategy', {})
        
        # Product strategy
        if 'product_strategy' in product_data:
            elements.append(Paragraph("Product Strategy", self.styles['CustomHeading2']))
            strategy = product_data['product_strategy'].get('product_strategy', 'No strategy available.')
            elements.append(Paragraph(self._clean_text(strategy), self.styles['CustomBody']))
        
        # Product roadmap
        if 'product_roadmap' in product_data:
            elements.append(Paragraph("Product Roadmap", self.styles['CustomHeading2']))
            roadmap = product_data['product_roadmap'].get('product_roadmap', 'No roadmap available.')
            elements.append(Paragraph(self._clean_text(roadmap), self.styles['CustomBody']))
        
        # MVP specification
        if 'mvp_specification' in product_data:
            elements.append(Paragraph("MVP Specification", self.styles['CustomHeading2']))
            mvp = product_data['mvp_specification'].get('mvp_specification', 'No MVP spec available.')
            elements.append(Paragraph(self._clean_text(mvp), self.styles['CustomBody']))
        
        return elements
    
    def _create_financial_section(self, business_data: Dict[str, Any]) -> List:
        """Create financial projections section."""
        elements = []
        
        elements.append(Paragraph("Financial Projections & Analysis", self.styles['CustomHeading1']))
        
        financial_data = business_data.get('financial_analysis', {})
        
        # Financial projections
        if 'financial_projections' in financial_data:
            elements.append(Paragraph("Financial Projections", self.styles['CustomHeading2']))
            projections = financial_data['financial_projections'].get('financial_analysis', 'No projections available.')
            elements.append(Paragraph(self._clean_text(projections), self.styles['CustomBody']))
            
            # Add financial table if data is available
            if 'financial_metrics' in financial_data['financial_projections']:
                elements.append(self._create_financial_table(financial_data['financial_projections']['financial_metrics']))
        
        # Funding analysis
        if 'funding_analysis' in financial_data:
            elements.append(Paragraph("Funding Requirements", self.styles['CustomHeading2']))
            funding = financial_data['funding_analysis'].get('funding_analysis', 'No funding analysis available.')
            elements.append(Paragraph(self._clean_text(funding), self.styles['CustomBody']))
        
        # Valuation
        if 'valuation_analysis' in financial_data:
            elements.append(Paragraph("Business Valuation", self.styles['CustomHeading2']))
            valuation = financial_data['valuation_analysis'].get('valuation_analysis', 'No valuation available.')
            elements.append(Paragraph(self._clean_text(valuation), self.styles['CustomBody']))
        
        return elements
    
    def _create_financial_table(self, financial_metrics: Dict[str, Any]) -> Table:
        """Create financial projections table."""
        # Prepare table data
        headers = ["Metric", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5"]
        table_data = [headers]
        
        # Revenue row
        revenue_row = ["Revenue ($)"]
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics and 'revenue' in financial_metrics[year_key]:
                revenue_row.append(f"${financial_metrics[year_key]['revenue']:,.0f}")
            else:
                revenue_row.append("N/A")
        table_data.append(revenue_row)
        
        # Gross profit row
        gross_profit_row = ["Gross Profit ($)"]
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics and 'gross_profit' in financial_metrics[year_key]:
                gross_profit_row.append(f"${financial_metrics[year_key]['gross_profit']:,.0f}")
            else:
                gross_profit_row.append("N/A")
        table_data.append(gross_profit_row)
        
        # Net profit row
        net_profit_row = ["Net Profit ($)"]
        for year in range(1, 6):
            year_key = f"year_{year}"
            if year_key in financial_metrics and 'net_profit' in financial_metrics[year_key]:
                net_profit_row.append(f"${financial_metrics[year_key]['net_profit']:,.0f}")
            else:
                net_profit_row.append("N/A")
        table_data.append(net_profit_row)
        
        # Create table
        table = Table(table_data, colWidths=[1.5*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.8*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9)
        ]))
        
        return table
    
    def _create_implementation_section(self, business_data: Dict[str, Any]) -> List:
        """Create implementation plan section."""
        elements = []
        
        elements.append(Paragraph("Implementation Plan", self.styles['CustomHeading1']))
        
        product_data = business_data.get('product_strategy', {})
        
        # Go-to-market strategy
        if 'go_to_market_strategy' in product_data:
            elements.append(Paragraph("Go-to-Market Strategy", self.styles['CustomHeading2']))
            gtm = product_data['go_to_market_strategy'].get('go_to_market_strategy', 'No GTM strategy available.')
            elements.append(Paragraph(self._clean_text(gtm), self.styles['CustomBody']))
        
        # Implementation timeline
        elements.append(Paragraph("Implementation Timeline", self.styles['CustomHeading2']))
        timeline_text = """
        Phase 1 (Months 1-3): MVP Development and Initial Launch
        • Core product development
        • Initial user acquisition
        • Feedback collection and iteration
        
        Phase 2 (Months 4-9): Growth and Optimization
        • Feature enhancement
        • Market expansion
        • Operational scaling
        
        Phase 3 (Months 10-18): Scale and Expansion
        • Advanced features
        • New market segments
        • Funding and growth acceleration
        """
        elements.append(Paragraph(timeline_text, self.styles['CustomBody']))
        
        return elements
    
    def _create_appendices(self, business_data: Dict[str, Any]) -> List:
        """Create appendices section."""
        elements = []
        
        elements.append(Paragraph("Appendices", self.styles['CustomHeading1']))
        
        # Market data appendix
        elements.append(Paragraph("Appendix A: Market Data Sources", self.styles['CustomHeading2']))
        appendix_text = """
        This business plan was generated using data from the following sources:
        • Industry analysis and market sizing
        • Financial benchmarks and projections
        • Competitive landscape research
        • Product strategy frameworks
        
        All projections are based on current market conditions and industry benchmarks.
        Results may vary based on execution and market changes.
        """
        elements.append(Paragraph(appendix_text, self.styles['CustomBody']))
        
        # Generation info
        elements.append(Paragraph("Appendix B: Document Information", self.styles['CustomHeading2']))
        generation_info = f"""
        This business plan was generated on {datetime.now().strftime('%B %d, %Y')} using
        an AI-powered multi-agent system with the following components:
        • Market Analyst Agent
        • Finance Expert Agent  
        • Product Manager Agent
        • Business Plan Synthesis Engine
        """
        elements.append(Paragraph(generation_info, self.styles['CustomBody']))
        
        return elements
    
    def _clean_text(self, text: str) -> str:
        """Clean and format text for PDF."""
        if not text or text == 'N/A':
            return "Information not available."
        
        # Remove excessive whitespace and format
        cleaned = ' '.join(text.split())
        
        # Truncate if too long
        if len(cleaned) > 2000:
            cleaned = cleaned[:2000] + "..."
        
        return cleaned
