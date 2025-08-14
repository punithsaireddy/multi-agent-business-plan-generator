# 🚀 Multi-Agent Business Plan Generator

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.29+-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/langchain-0.1+-green.svg)](https://python.langchain.com/)
[![Ollama](https://img.shields.io/badge/ollama-supported-orange.svg)](https://ollama.ai/)

A sophisticated AI-powered business plan generation system using LangChain and multi-agent workflows with open-source LLMs via Ollama. Generate comprehensive business plans with interactive financial dashboards, market analysis, and professional PDF reports.

## ✨ Key Features

### 🤖 **AI-Powered Multi-Agent System**
- **🔍 Market Analyst Agent**: Comprehensive market research and competitive analysis
- **💰 Finance Expert Agent**: 5-year financial projections and investment analysis
- **🚀 Product Manager Agent**: Product roadmaps and go-to-market strategies
- **📄 Synthesis Node**: Professional business plan compilation

### 📊 **Interactive Financial Dashboard**
- **📈 Real-time Charts**: Revenue projections, growth metrics, KPI dashboards
- **🥧 Financial Pie Charts**: Revenue distribution, profit breakdowns
- **💡 Visual Analytics**: Market share projections, funding requirements
- **💾 Export Options**: Download charts (HTML), financial data (CSV/Excel)

### 🎯 **Professional Output**
- **📋 Comprehensive Business Plans**: 15+ page professional documents
- **📊 Executive Dashboards**: Interactive web-based analytics
- **📄 PDF Reports**: Print-ready business plan documents
- **📈 Financial Models**: 5-year projections with detailed metrics

## 🏗️ System Architecture

```
Input: Business Idea + Industry
         ↓
🔍 Market Analyst → 💰 Finance Expert → 🚀 Product Manager
         ↓                ↓                    ↓
    Market Research   Financial Models    Product Strategy
         ↓                ↓                    ↓
         📄 Synthesis Node (AI Business Plan Compiler)
                          ↓
         📊 Interactive Dashboard + 📋 PDF Business Plan
```

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running

### Installation

1. **Clone and setup the project:**
```bash
git clone <repository-url>
cd langraph
pip install -r requirements.txt
```

2. **Install and start Ollama:**
```bash
# Download from https://ollama.ai or use:
curl -fsSL https://ollama.ai/install.sh | sh

# Pull a recommended model
ollama pull llama3.2

# Start Ollama server (in separate terminal)
ollama serve
```

3. **Run the application:**

**Option A: Main Business Plan Generator**
```bash
streamlit run app.py
```

**Option B: Interactive Analytics Dashboard** ⭐ NEW!
```bash
streamlit run dashboard_app.py
```

**Option C: Command Line Interface**
```bash
python demo.py
```

## 🎯 Usage Examples

### Web Interface
1. Open http://localhost:8501
2. Enter your business idea (e.g., "AI-powered food delivery service")
3. Select industry (e.g., "Technology")
4. Click "Generate Business Plan"
5. Download your PDF business plan

### Command Line
```bash
python demo.py
# Follow the interactive prompts
```

## 🤖 Supported Models

### Recommended Models
- **Llama 3.2** (8B) - Best overall performance
- **Mistral 7B** - Fast and efficient
- **Qwen 2.5** (7B) - Strong analytical capabilities

### Installation Commands
```bash
ollama pull llama3.2        # Recommended
ollama pull mistral         # Alternative
ollama pull qwen2.5:7b      # Alternative
ollama pull codellama       # For technical analysis
```

## 📁 Project Structure

```
langraph/
├── agents/                 # AI Agents
│   ├── market_analyst.py   # Market research agent
│   ├── finance_expert.py   # Financial analysis agent
│   └── product_manager.py  # Product strategy agent
├── synthesis/              # Business plan synthesis
│   ├── synthesis_node.py   # Main synthesis logic
│   └── pdf_generator.py    # PDF generation
├── workflow/               # LangGraph workflow
│   └── business_plan_workflow.py
├── output/                 # Generated reports
│   ├── charts/            # Analysis charts
│   └── reports/           # Business plans
├── templates/             # PDF templates
├── app.py                 # Streamlit web app
├── demo.py                # Command line demo
├── config.py              # Configuration
├── llm_wrapper.py         # Ollama integration
└── data_sources.py        # Data collection
```

## 🔧 Configuration

Edit `config.py` to customize:

```python
# Change default model
DEFAULT_MODEL = "llama3.2"

# Adjust agent parameters
AGENT_CONFIG = {
    "temperature": 0.7,
    "max_tokens": 2048,
}

# Add custom data sources
DATA_SOURCES = {
    "custom_api": {
        "base_url": "https://your-api.com",
        "enabled": True
    }
}
```

## 📊 Sample Output

The system generates:

1. **Executive Summary** - High-level business overview
2. **Market Analysis** - Industry insights and competitive landscape
3. **Financial Projections** - 5-year financial forecasts
4. **📈 Interactive Dashboard** - Real-time charts, graphs, and KPIs ⭐ NEW!
5. **Product Strategy** - Development roadmap and go-to-market plan
6. **Implementation Plan** - Step-by-step execution guide
7. **Professional PDF** - Complete business plan document

### 📈 Interactive Dashboard Features

- **🎯 KPI Dashboard** - Key performance indicators with live gauges
- **📊 Revenue Projections** - Multi-chart financial analysis
- **🥧 Pie Charts** - Revenue distribution and profit breakdowns
- **💰 Funding Analysis** - Investment requirements and equity dilution
- **📈 Market Share** - Growth projections and market penetration
- **📋 Data Tables** - Exportable financial data (CSV, Excel)
- **💾 Chart Export** - Download charts as HTML files

## 🎬 Demo

### Sample Business Plan Generation
1. **Input**: "AI-powered food delivery service connecting local restaurants with customers"
2. **Industry**: Technology
3. **Investment**: $150,000
4. **Output**: Complete business plan with financial projections, market analysis, and interactive dashboard

### Example Generated Content
- **Market Analysis**: $150B global food delivery market, 15% annual growth
- **Financial Projections**: 5-year revenue growth from $125K to $1.35M
- **Product Strategy**: MVP development timeline and go-to-market plan
- **Interactive Dashboard**: Visual charts showing growth projections and KPIs

## 📸 Screenshots

*Note: Add screenshots of your dashboard and business plan outputs here*

### Main Interface
- Business plan generation form
- Real-time progress tracking
- Multi-tab results view

### Interactive Dashboard
- KPI gauges and metrics
- Revenue projection charts
- Financial pie charts
- Exportable data tables

## 🛠️ Troubleshooting

### Common Issues

**"No Ollama models found"**
```bash
# Ensure Ollama is running
ollama serve

# Check available models
ollama list

# Pull a model if none available
ollama pull llama3.2
```

**"Connection refused"**
```bash
# Check if Ollama is running on default port
curl http://localhost:11434/api/tags

# Restart Ollama if needed
pkill ollama
ollama serve
```

**"Model loading errors"**
```bash
# Try a smaller model
ollama pull mistral

# Check system resources
htop  # Ensure enough RAM/CPU
```

### Performance Tips

1. **Use smaller models** for faster generation (mistral vs llama3.2)
2. **Reduce complexity** of business ideas for quicker processing
3. **Close other applications** to free up system resources
4. **Use SSD storage** for better model loading times

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Development Setup
1. Fork the repository
2. Create a virtual environment: `python -m venv venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Make your changes
5. Test your changes: `python test_setup.py`
6. Submit a pull request

### Areas for Contribution
- 🔧 **Additional AI Models**: Support for more LLM providers
- 📊 **Dashboard Features**: New chart types and visualizations
- 🌍 **Localization**: Support for different languages and markets
- 📈 **Analytics**: Enhanced financial modeling capabilities
- 🎨 **UI/UX**: Interface improvements and themes

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🆘 Support & Community

- **Issues**: Report bugs and request features via [GitHub Issues](../../issues)
- **Discussions**: Join the conversation in [GitHub Discussions](../../discussions)
- **Documentation**: Check the [Wiki](../../wiki) for detailed guides
- **Examples**: See the [examples](examples/) directory for sample business plans

## 🏆 Acknowledgments

- **LangChain Team** - For the excellent LLM framework
- **Ollama Team** - For making open-source LLMs accessible
- **Streamlit Team** - For the amazing web app framework
- **Plotly Team** - For powerful interactive visualizations

## 📈 Roadmap

### Upcoming Features
- [ ] **Multi-language Support** - Generate business plans in different languages
- [ ] **Template Library** - Pre-built templates for different industries
- [ ] **API Integration** - REST API for programmatic access
- [ ] **Team Collaboration** - Multi-user editing and sharing
- [ ] **Advanced Analytics** - Scenario modeling and sensitivity analysis

### Version History
- **v1.0.0** - Initial release with multi-agent workflow
- **v1.1.0** - Added interactive dashboard and financial visualizations
- **v1.2.0** - Enhanced PDF generation and export capabilities

## 🔗 Related Projects

- [LangGraph](https://github.com/langchain-ai/langgraph) - Multi-agent workflow framework
- [LangChain](https://github.com/langchain-ai/langchain) - LLM application framework
- [Ollama](https://github.com/ollama/ollama) - Local LLM runtime
- [Streamlit](https://github.com/streamlit/streamlit) - Web app framework
- [Plotly](https://github.com/plotly/plotly.py) - Interactive visualization library

---

**Built with ❤️ using open-source AI technologies**

**⭐ Star this repository if it helped you generate amazing business plans!**
