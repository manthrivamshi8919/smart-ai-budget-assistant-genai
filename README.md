<div align="center">

# 💰 Smart AI Budget Assistant

**AI-Powered Personal Finance Management Made Simple**

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Framework-orange)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Groq-AI-purple)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

*A modern, intuitive financial assistant that leverages cutting-edge AI to help you master your personal finances*

</div>

## 🌟 Key Features

### 📊 Comprehensive Financial Tools

- **📈 Budget Analysis** - Get AI-powered insights on your spending patterns and optimization opportunities
- **🎯 Savings Goal Planner** - Create personalized plans for emergency funds, vacations, home purchases, and retirement
- **📝 Expense Tracking** - Monitor daily spending with category breakdowns and trend analysis
- **💼 Investment Advice** - Receive tailored recommendations based on risk tolerance and financial goals
- **🔗 Debt Management** - Develop effective strategies to eliminate debt faster
- **📁 File Analysis** - Upload CSV/Excel files for automated financial data analysis

### 🤖 AI-Powered Intelligence

- Real-time financial advice from advanced AI models
- Personalized recommendations based on your specific situation
- Pattern recognition in spending and saving behaviors
- Data-driven insights for better financial decisions

## ⚡ Quick Start

### Prerequisites
- Python 3.7 or higher
- Groq API key (free at [groq.com](https://groq.com))

### Installation Steps

1. **Clone and Setup**
```bash
# Clone the repository
git clone <repository-url>
cd Smart_Ai_budget

# Create virtual environment (recommended)
python -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Get Your API Key**
- Visit [groq.com](https://groq.com) and sign up for free
- Navigate to API Keys section
- Copy your API key for later use

4. **Launch the Application**
```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

## 🎯 How to Use

### Getting Started

1. **Configure API Access**
   - Open the sidebar menu
   - Paste your Groq API key in the designated field
   - The key is securely stored in your session

2. **Choose Your Financial Service**
   - Select from six specialized tools:
     - Budget Analysis
     - Savings Goal Planning
     - Expense Tracking
     - Investment Advice
     - Debt Management
     - File Upload Analysis

3. **Provide Your Information**
   - Enter relevant financial data
   - Use realistic figures for accurate advice
   - All data is processed locally

4. **Receive AI Insights**
   - Click analyze buttons to get recommendations
   - Review personalized financial strategies
   - Export advice for future reference

## 🛠️ Technical Specifications

### System Requirements
- **Python**: 3.7 or higher
- **Operating System**: Windows, macOS, or Linux
- **Browser**: Modern web browser (Chrome, Firefox, Safari, Edge)
- **Internet**: Required for API access

### Core Dependencies
| Package | Version | Purpose |
|---------|---------|---------|
| `streamlit` | ≥ 1.40.0 | Web application framework |
| `groq` | ≥ 1.0.0 | AI API client |
| `pandas` | ≥ 1.3.0 | Data processing and analysis |
| `openpyxl` | ≥ 3.0.0 | Excel file support |

### Built-in Modules
- `json` - JSON data handling
- `datetime` - Date and time operations
- `io` - Input/output operations

## 🔐 Security & Privacy

### Data Protection
- **Local Processing**: All financial data is processed on your device
- **Secure Transmission**: Data is encrypted when sent to Groq API
- **No Storage**: Groq does not store your personal financial information
- **Session-Based**: API keys are stored temporarily in your browser session

### Best Practices
- Never share your API key publicly
- Use environment variables for production deployments
- Regularly rotate your API keys
- Review Groq's privacy policy at [groq.com](https://groq.com)

## 🆘 Support

### Common Issues

**API Key Errors**
- Verify your API key is correct
- Check internet connectivity
- Ensure you have Groq API credits

**File Upload Problems**
- Use CSV or Excel formats only
- Ensure proper column headers
- Check file size limitations

**Performance Issues**
- Close other browser tabs
- Refresh the page
- Check system requirements

### Getting Help
- Check the console for error messages
- Verify all dependencies are installed
- Ensure Python version compatibility

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Powered by [Groq](https://groq.com) AI technology
- Built with [Streamlit](https://streamlit.io) framework
- Data processing powered by [Pandas](https://pandas.pydata.org)
