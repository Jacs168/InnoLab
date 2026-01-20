# Setup Guide for Stock Predictor

## Quick Start

Follow these steps to get the Stock Predictor up and running:

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `yfinance` - For fetching stock data from Yahoo Finance
- `pandas` - For data manipulation
- `numpy` - For numerical computations
- `textblob` - For sentiment analysis

### 2. Download TextBlob Corpora

After installing the packages, download the required corpora for sentiment analysis:

```bash
python -m textblob.download_corpora
```

This is required for the sentiment analysis module to work properly.

### 3. Verify Installation

Check that all modules are installed correctly:

```bash
python -c "import yfinance, pandas, numpy, textblob; print('✓ All dependencies installed successfully!')"
```

### 4. Run the Stock Predictor

Analyze a stock by providing its ticker symbol:

```bash
python stock_predictor/stock_predictor.py AAPL
```

Replace `AAPL` with any US stock ticker (e.g., MSFT, GOOGL, TSLA, AMZN).

### 5. Run Interactive Mode

Or run without arguments for interactive mode:

```bash
python stock_predictor/stock_predictor.py
```

You'll be prompted to enter a ticker symbol.

## Alternative: Using Virtual Environment (Recommended)

It's recommended to use a virtual environment to avoid conflicts with other Python projects:

### Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### Install Dependencies in Virtual Environment

```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

### Run the Tool

```bash
python stock_predictor/stock_predictor.py AAPL
```

### Deactivate Virtual Environment

When done:

```bash
deactivate
```

## Troubleshooting

### Issue: "No module named 'yfinance'"
**Solution**: Run `pip install -r requirements.txt`

### Issue: "LookupError: Resource punkt not found"
**Solution**: Run `python -m textblob.download_corpora`

### Issue: "Invalid ticker symbol"
**Solution**: Make sure you're using a valid US stock ticker. Check on Yahoo Finance first.

### Issue: "Connection error" or "Timeout"
**Solution**:
- Check your internet connection
- Yahoo Finance might be temporarily unavailable
- Try again after a few minutes

### Issue: "No data found for ticker"
**Solution**:
- The ticker might be delisted or invalid
- Try a different ticker
- Some tickers might have insufficient historical data

## System Requirements

- Python 3.8 or higher
- Internet connection (required for fetching data from Yahoo Finance)
- At least 100MB free disk space
- 2GB RAM recommended

## Example Stocks to Try

Popular US stocks you can analyze:

**Technology:**
- AAPL (Apple)
- MSFT (Microsoft)
- GOOGL (Alphabet/Google)
- AMZN (Amazon)
- TSLA (Tesla)
- META (Meta/Facebook)
- NVDA (NVIDIA)

**Finance:**
- JPM (JPMorgan Chase)
- BAC (Bank of America)
- WFC (Wells Fargo)

**Healthcare:**
- JNJ (Johnson & Johnson)
- PFE (Pfizer)
- UNH (UnitedHealth)

**Consumer:**
- KO (Coca-Cola)
- PEP (PepsiCo)
- WMT (Walmart)

## Getting Help

If you encounter any issues:
1. Check the troubleshooting section above
2. Review the error message carefully
3. Ensure all dependencies are installed
4. Check your internet connection
5. Try with a different stock ticker

## Next Steps

After setup:
1. Read the README.md for detailed usage instructions
2. Try analyzing different stocks
3. Compare predictions with actual market performance
4. Adjust your investment strategy based on comprehensive analysis

---

Happy analyzing! 📈
