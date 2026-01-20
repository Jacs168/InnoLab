"""
Data Fetcher Module
Fetches stock data from authoritative sources (Yahoo Finance)
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')


class DataFetcher:
    """Fetches stock data from Yahoo Finance API"""

    def __init__(self, ticker: str):
        """
        Initialize DataFetcher with stock ticker

        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
        """
        self.ticker = ticker.upper()
        self.stock = yf.Ticker(self.ticker)

    def get_historical_data(self, period: str = "1y") -> pd.DataFrame:
        """
        Fetch historical price data

        Args:
            period: Time period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max)

        Returns:
            DataFrame with OHLCV data
        """
        try:
            data = self.stock.history(period=period)
            if data.empty:
                raise ValueError(f"No data found for ticker {self.ticker}")
            return data
        except Exception as e:
            raise Exception(f"Error fetching historical data: {str(e)}")

    def get_company_info(self) -> Dict:
        """
        Fetch company fundamental information

        Returns:
            Dictionary containing company information
        """
        try:
            info = self.stock.info

            # Extract key metrics
            company_data = {
                'name': info.get('longName', 'N/A'),
                'sector': info.get('sector', 'N/A'),
                'industry': info.get('industry', 'N/A'),
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', None),
                'forward_pe': info.get('forwardPE', None),
                'peg_ratio': info.get('pegRatio', None),
                'price_to_book': info.get('priceToBook', None),
                'dividend_yield': info.get('dividendYield', 0),
                'profit_margin': info.get('profitMargins', None),
                'operating_margin': info.get('operatingMargins', None),
                'roe': info.get('returnOnEquity', None),
                'roa': info.get('returnOnAssets', None),
                'revenue_growth': info.get('revenueGrowth', None),
                'earnings_growth': info.get('earningsGrowth', None),
                'debt_to_equity': info.get('debtToEquity', None),
                'current_ratio': info.get('currentRatio', None),
                'quick_ratio': info.get('quickRatio', None),
                'beta': info.get('beta', None),
                '52_week_high': info.get('fiftyTwoWeekHigh', None),
                '52_week_low': info.get('fiftyTwoWeekLow', None),
                'current_price': info.get('currentPrice', None),
                'target_mean_price': info.get('targetMeanPrice', None),
                'recommendation': info.get('recommendationKey', 'N/A'),
                'analyst_rating': info.get('recommendationMean', None),
            }

            return company_data

        except Exception as e:
            raise Exception(f"Error fetching company info: {str(e)}")

    def get_financial_statements(self) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """
        Fetch financial statements

        Returns:
            Tuple of (income_statement, balance_sheet, cash_flow)
        """
        try:
            income_stmt = self.stock.financials
            balance_sheet = self.stock.balance_sheet
            cash_flow = self.stock.cashflow

            return income_stmt, balance_sheet, cash_flow

        except Exception as e:
            raise Exception(f"Error fetching financial statements: {str(e)}")

    def get_news(self, max_items: int = 10) -> list:
        """
        Fetch recent news about the stock

        Args:
            max_items: Maximum number of news items to return

        Returns:
            List of news items
        """
        try:
            news = self.stock.news[:max_items] if self.stock.news else []
            return news
        except Exception as e:
            print(f"Warning: Could not fetch news: {str(e)}")
            return []

    def get_recommendations(self) -> pd.DataFrame:
        """
        Fetch analyst recommendations

        Returns:
            DataFrame with analyst recommendations
        """
        try:
            recommendations = self.stock.recommendations
            if recommendations is not None and not recommendations.empty:
                return recommendations.tail(10)  # Last 10 recommendations
            return pd.DataFrame()
        except Exception as e:
            print(f"Warning: Could not fetch recommendations: {str(e)}")
            return pd.DataFrame()

    def get_institutional_holders(self) -> pd.DataFrame:
        """
        Fetch institutional holders data

        Returns:
            DataFrame with institutional holders
        """
        try:
            return self.stock.institutional_holders
        except Exception as e:
            print(f"Warning: Could not fetch institutional holders: {str(e)}")
            return pd.DataFrame()

    def validate_ticker(self) -> bool:
        """
        Validate if ticker exists and has data

        Returns:
            True if valid, False otherwise
        """
        try:
            info = self.stock.info
            return 'regularMarketPrice' in info or 'currentPrice' in info
        except:
            return False
