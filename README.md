# Stock Predictor - US Share Market Investment Tool

A comprehensive investment prediction tool for the US stock market that provides predictions and recommendations based on:
- **Technical Analysis** - Chart patterns, indicators (RSI, MACD, Bollinger Bands, etc.)
- **Fundamental Analysis** - Company performance, financials, valuation metrics
- **Sentiment Analysis** - News sentiment using proven NLP techniques

## Features

### 📊 Technical Analysis
- Moving Averages (SMA, EMA)
- Relative Strength Index (RSI)
- MACD (Moving Average Convergence Divergence)
- Bollinger Bands
- Stochastic Oscillator
- ATR (Average True Range)
- ADX (Average Directional Index)
- OBV (On-Balance Volume)
- Support & Resistance levels

### 💰 Fundamental Analysis
- **Valuation Metrics**: P/E Ratio, PEG Ratio, Price-to-Book
- **Profitability**: Profit Margin, Operating Margin, ROE, ROA
- **Growth**: Revenue Growth, Earnings Growth
- **Financial Health**: Debt-to-Equity, Current Ratio, Quick Ratio
- **Dividend Analysis**
- **Analyst Ratings & Price Targets**

### 📰 Sentiment Analysis
- News sentiment analysis using TextBlob (proven NLP library)
- Aggregate sentiment scoring
- Fear & Greed Index
- Recent headlines with sentiment classification

### 🎯 Prediction Engine
- Composite scoring system
- Multi-factor recommendation (STRONG BUY, BUY, HOLD, SELL, STRONG SELL)
- Risk assessment
- Entry/Exit price levels
- Stop-loss recommendations
- Time horizon analysis (short, medium, long-term)

## Data Sources

All data is fetched from **Yahoo Finance**, an authoritative and reliable financial data provider:
- Real-time and historical stock prices
- Company fundamentals and financial statements
- Analyst ratings and recommendations
- Recent news from reputable publishers

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Download TextBlob corpora for sentiment analysis:
```bash
python -m textblob.download_corpora
```

## Usage

### Command Line Interface

Run the predictor with a stock ticker symbol:

```bash
python stock_predictor/stock_predictor.py AAPL
```

Or run interactively:

```bash
python stock_predictor/stock_predictor.py
```
Then enter the ticker when prompted.

### Python API

You can also use the predictor programmatically:

```python
from stock_predictor import StockPredictor

# Create predictor instance
predictor = StockPredictor('AAPL')

# Run analysis
predictor.run()
```

### Example Usage

```bash
# Analyze Apple Inc.
python stock_predictor/stock_predictor.py AAPL

# Analyze Microsoft
python stock_predictor/stock_predictor.py MSFT

# Analyze Tesla
python stock_predictor/stock_predictor.py TSLA

# Analyze Alphabet (Google)
python stock_predictor/stock_predictor.py GOOGL
```

## Output

The tool provides a comprehensive report including:

1. **Company Overview**
   - Basic information (name, sector, industry)
   - Market cap, current price
   - 52-week range

2. **Technical Analysis**
   - Current indicator values
   - Technical signals (overbought/oversold, trend strength)
   - Technical recommendation

3. **Fundamental Analysis**
   - Valuation assessment
   - Profitability metrics
   - Growth analysis
   - Financial health
   - Fundamental recommendation

4. **Sentiment Analysis**
   - Overall news sentiment
   - Recent headlines with sentiment
   - Sentiment recommendation

5. **Final Prediction**
   - Composite score from all analyses
   - Overall recommendation (BUY/SELL/HOLD)
   - Confidence level
   - Risk assessment
   - Entry/exit price levels
   - Stop-loss suggestions
   - Time horizon recommendations

## Project Structure

```
InnoLab/
├── stock_predictor/
│   ├── __init__.py
│   ├── stock_predictor.py          # Main application
│   └── modules/
│       ├── __init__.py
│       ├── data_fetcher.py         # Yahoo Finance data fetching
│       ├── technical_analysis.py   # Technical indicators
│       ├── fundamental_analysis.py # Fundamental metrics
│       ├── sentiment_analysis.py   # News sentiment analysis
│       └── prediction_engine.py    # Prediction & recommendations
├── requirements.txt
└── README.md
```

## Technical Indicators Explained

### RSI (Relative Strength Index)
- **Range**: 0-100
- **Oversold**: < 30 (potential buy signal)
- **Overbought**: > 70 (potential sell signal)

### MACD (Moving Average Convergence Divergence)
- **Bullish**: MACD line crosses above signal line
- **Bearish**: MACD line crosses below signal line

### Bollinger Bands
- **Upper Band**: Resistance level
- **Lower Band**: Support level
- Price near lower band = potential buy
- Price near upper band = potential sell

### Moving Averages
- **Golden Cross**: 50-day MA crosses above 200-day MA (bullish)
- **Death Cross**: 50-day MA crosses below 200-day MA (bearish)

## Scoring System

The tool uses a weighted scoring system:
- **Technical Analysis**: 35%
- **Fundamental Analysis**: 45%
- **Sentiment Analysis**: 20%

Scores range from -100 (strong sell) to +100 (strong buy).

## Risk Disclaimer

⚠️ **IMPORTANT DISCLAIMER**

This tool is for **informational and educational purposes only**. It is NOT financial advice.

- Always conduct your own research
- Consult with a qualified financial advisor
- Past performance does not guarantee future results
- Stock market investments carry risk
- Never invest more than you can afford to lose
- The tool's predictions are based on historical data and current metrics
- Market conditions can change rapidly

## Limitations

- Predictions are based on historical data and may not account for future events
- Sentiment analysis is limited to available news articles
- Technical indicators can give false signals
- Fundamental data may be outdated or subject to revisions
- No prediction model is 100% accurate

## Requirements

- Python 3.8+
- yfinance >= 0.2.32
- pandas >= 2.0.0
- numpy >= 1.24.0
- textblob >= 0.17.1

## Support

For issues or questions, please open an issue on the GitHub repository.

## License

This project is provided as-is for educational purposes.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

---

**Remember**: Invest responsibly and always do your own due diligence!
