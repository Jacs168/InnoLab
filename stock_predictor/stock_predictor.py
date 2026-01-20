"""
Stock Predictor - US Share Market Investment Tool
Provides predictions and recommendations based on:
- Technical Analysis
- Fundamental Analysis (Company Performance)
- Sentiment Analysis (News & Market Sentiment)

Data from authoritative sources: Yahoo Finance
"""

import sys
import os
from datetime import datetime

# Add modules to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.data_fetcher import DataFetcher
from modules.technical_analysis import TechnicalAnalysis
from modules.fundamental_analysis import FundamentalAnalysis
from modules.sentiment_analysis import SentimentAnalysis
from modules.prediction_engine import PredictionEngine


class StockPredictor:
    """Main Stock Predictor Application"""

    def __init__(self, ticker: str):
        """
        Initialize Stock Predictor

        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'MSFT', 'GOOGL')
        """
        self.ticker = ticker.upper()
        self.data_fetcher = None
        self.historical_data = None
        self.company_info = None

    def fetch_data(self):
        """Fetch all required data"""
        print(f"\n{'='*80}")
        print(f"  STOCK PREDICTOR - Analyzing {self.ticker}")
        print(f"{'='*80}\n")

        print("📊 Fetching data from Yahoo Finance...")

        try:
            self.data_fetcher = DataFetcher(self.ticker)

            # Validate ticker
            if not self.data_fetcher.validate_ticker():
                raise ValueError(f"Invalid ticker symbol: {self.ticker}")

            # Fetch historical data
            print("  ✓ Fetching historical price data...")
            self.historical_data = self.data_fetcher.get_historical_data(period="1y")

            # Fetch company information
            print("  ✓ Fetching company fundamentals...")
            self.company_info = self.data_fetcher.get_company_info()

            # Fetch news
            print("  ✓ Fetching latest news...")
            self.news = self.data_fetcher.get_news(max_items=10)

            print("  ✓ Data fetching complete!\n")

        except Exception as e:
            print(f"\n❌ Error fetching data: {str(e)}\n")
            sys.exit(1)

    def analyze_stock(self):
        """Perform complete stock analysis"""
        print("🔍 Analyzing stock...")

        # Technical Analysis
        print("  ✓ Running technical analysis...")
        tech_analyzer = TechnicalAnalysis(self.historical_data)
        technical_results = tech_analyzer.analyze_all_indicators()

        # Fundamental Analysis
        print("  ✓ Running fundamental analysis...")
        fund_analyzer = FundamentalAnalysis(self.company_info)
        fundamental_results = fund_analyzer.comprehensive_analysis()

        # Sentiment Analysis
        print("  ✓ Running sentiment analysis...")
        sent_analyzer = SentimentAnalysis(self.news)
        sentiment_results = sent_analyzer.get_sentiment_signals()

        # Generate Predictions
        print("  ✓ Generating predictions...\n")
        predictor = PredictionEngine(technical_results, fundamental_results, sentiment_results)
        predictions = predictor.generate_complete_prediction()

        return {
            'technical': technical_results,
            'fundamental': fundamental_results,
            'sentiment': sentiment_results,
            'prediction': predictions
        }

    def display_results(self, results):
        """Display analysis results in a formatted manner"""

        # Company Overview
        self._display_company_overview()

        # Technical Analysis
        self._display_technical_analysis(results['technical'])

        # Fundamental Analysis
        self._display_fundamental_analysis(results['fundamental'])

        # Sentiment Analysis
        self._display_sentiment_analysis(results['sentiment'])

        # Final Prediction
        self._display_prediction(results['prediction'])

    def _display_company_overview(self):
        """Display company overview"""
        print(f"\n{'='*80}")
        print("  COMPANY OVERVIEW")
        print(f"{'='*80}\n")

        print(f"Company Name:    {self.company_info.get('name', 'N/A')}")
        print(f"Ticker:          {self.ticker}")
        print(f"Sector:          {self.company_info.get('sector', 'N/A')}")
        print(f"Industry:        {self.company_info.get('industry', 'N/A')}")

        market_cap = self.company_info.get('market_cap', 0)
        if market_cap:
            market_cap_b = market_cap / 1e9
            print(f"Market Cap:      ${market_cap_b:.2f}B")

        current_price = self.company_info.get('current_price')
        if current_price:
            print(f"Current Price:   ${current_price:.2f}")

        week_52_high = self.company_info.get('52_week_high')
        week_52_low = self.company_info.get('52_week_low')
        if week_52_high and week_52_low:
            print(f"52-Week Range:   ${week_52_low:.2f} - ${week_52_high:.2f}")

    def _display_technical_analysis(self, technical):
        """Display technical analysis results"""
        print(f"\n{'='*80}")
        print("  TECHNICAL ANALYSIS")
        print(f"{'='*80}\n")

        signals = technical.get('technical_signals', {})

        print(f"Current Price:       ${technical.get('current_price', 0):.2f}")

        if technical.get('sma_20'):
            print(f"SMA 20:              ${technical['sma_20']:.2f}")
        if technical.get('sma_50'):
            print(f"SMA 50:              ${technical['sma_50']:.2f}")
        if technical.get('sma_200'):
            print(f"SMA 200:             ${technical['sma_200']:.2f}")

        print()

        if technical.get('rsi'):
            print(f"RSI (14):            {technical['rsi']:.2f}")
            print(f"RSI Signal:          {signals.get('rsi_signal', 'N/A')}")

        print()

        if signals.get('macd_signal'):
            print(f"MACD Signal:         {signals['macd_signal']}")

        if signals.get('bb_signal'):
            print(f"Bollinger Bands:     {signals['bb_signal']}")

        if signals.get('stochastic_signal'):
            print(f"Stochastic:          {signals['stochastic_signal']}")

        print()
        print(f"MA Position:         {signals.get('ma_position', 'N/A')}")
        print(f"Trend Strength:      {signals.get('trend_strength', 'N/A')}")

        print()
        print(f"Technical Score:     {signals.get('technical_score', 0)}/100")
        print(f"Recommendation:      {signals.get('technical_recommendation', 'N/A')}")

    def _display_fundamental_analysis(self, fundamental):
        """Display fundamental analysis results"""
        print(f"\n{'='*80}")
        print("  FUNDAMENTAL ANALYSIS")
        print(f"{'='*80}\n")

        # Valuation
        print("📈 Valuation Metrics:")
        valuation = fundamental.get('valuation', {})
        for key, value in valuation.items():
            if key != 'valuation_score' and not key.endswith('_score'):
                print(f"  • {value}")

        # Profitability
        print("\n💰 Profitability:")
        profitability = fundamental.get('profitability', {})
        for key, value in profitability.items():
            if key != 'profitability_score':
                print(f"  • {value}")

        # Growth
        print("\n📊 Growth Metrics:")
        growth = fundamental.get('growth', {})
        for key, value in growth.items():
            if key != 'growth_score':
                print(f"  • {value}")

        # Financial Health
        print("\n🏥 Financial Health:")
        health = fundamental.get('financial_health', {})
        for key, value in health.items():
            if key != 'financial_health_score':
                print(f"  • {value}")

        # Market Sentiment
        print("\n🎯 Analyst Ratings:")
        sentiment = fundamental.get('market_sentiment', {})
        for key, value in sentiment.items():
            if key != 'sentiment_score':
                print(f"  • {value}")

        print()
        print(f"Fundamental Score:   {fundamental.get('total_fundamental_score', 0)}/100")
        print(f"Recommendation:      {fundamental.get('fundamental_recommendation', 'N/A')}")

    def _display_sentiment_analysis(self, sentiment):
        """Display sentiment analysis results"""
        print(f"\n{'='*80}")
        print("  SENTIMENT ANALYSIS")
        print(f"{'='*80}\n")

        print(f"News Sentiment:      {sentiment.get('news_sentiment', 'N/A')}")
        print(f"Sentiment Strength:  {sentiment.get('sentiment_strength', 'N/A')}")
        print(f"News Count:          {sentiment.get('news_count', 0)} articles analyzed")
        print(f"Distribution:        {sentiment.get('news_distribution', 'N/A')}")

        print()
        print(f"Sentiment Score:     {sentiment.get('sentiment_score', 0)}/100")
        print(f"Recommendation:      {sentiment.get('sentiment_recommendation', 'N/A')}")

        # Recent headlines
        headlines = sentiment.get('recent_headlines', [])
        if headlines:
            print("\n📰 Recent News Headlines:")
            for i, news in enumerate(headlines[:5], 1):
                print(f"  {i}. {news['title'][:70]}...")
                print(f"     Sentiment: {news['sentiment']} | Source: {news['publisher']}")

    def _display_prediction(self, prediction):
        """Display final prediction and recommendation"""
        print(f"\n{'='*80}")
        print("  FINAL PREDICTION & RECOMMENDATION")
        print(f"{'='*80}\n")

        scores = prediction.get('scores', {})
        recommendation = prediction.get('recommendation', {})
        risk = prediction.get('risk_assessment', {})
        levels = prediction.get('price_levels', {})
        horizon = prediction.get('time_horizon', {})

        # Scores Summary
        print("📊 Analysis Scores:")
        print(f"  Technical Score:     {scores.get('technical_score', 0):.1f}")
        print(f"  Fundamental Score:   {scores.get('fundamental_score', 0):.1f}")
        print(f"  Sentiment Score:     {scores.get('sentiment_score', 0):.1f}")
        print(f"  ─────────────────────────────")
        print(f"  Composite Score:     {scores.get('composite_score', 0):.1f}")

        # Recommendation
        print(f"\n🎯 OVERALL RECOMMENDATION: {recommendation.get('recommendation', 'N/A')}")
        print(f"   Confidence Level: {recommendation.get('confidence', 'N/A')}")
        print(f"   Signal Agreement: {recommendation.get('agreement', 'N/A')}")
        print(f"\n   Action: {recommendation.get('action', 'N/A')}")

        # Individual recommendations
        print(f"\n   Technical:    {recommendation.get('technical_recommendation', 'N/A')}")
        print(f"   Fundamental:  {recommendation.get('fundamental_recommendation', 'N/A')}")
        print(f"   Sentiment:    {recommendation.get('sentiment_recommendation', 'N/A')}")

        # Risk Assessment
        print(f"\n⚠️  RISK ASSESSMENT:")
        print(f"   Risk Level: {risk.get('risk_level', 'N/A')}")
        print(f"   Risk Score: {risk.get('risk_score', 0)}/100")
        print(f"   {risk.get('risk_action', 'N/A')}")

        identified_risks = risk.get('identified_risks', [])
        if identified_risks:
            print(f"\n   Identified Risks:")
            for r in identified_risks[:5]:
                print(f"   • {r}")

        # Price Levels
        print(f"\n💵 PRICE LEVELS:")
        if 'entry_level_1' in levels:
            print(f"   Entry Level:     ${levels.get('entry_level_1', 0):.2f}")
            if 'target_1' in levels:
                print(f"   Target 1:        ${levels.get('target_1', 0):.2f}")
                print(f"   Target 2:        ${levels.get('target_2', 0):.2f}")
                print(f"   Target 3:        ${levels.get('target_3', 0):.2f}")
        if 'stop_loss' in levels:
            print(f"   Stop Loss:       ${levels.get('stop_loss', 0):.2f}")
        if levels.get('risk_reward_ratio'):
            print(f"   Risk/Reward:     {levels['risk_reward_ratio']:.2f}:1")

        # Time Horizon
        print(f"\n⏰ TIME HORIZON:")
        print(f"   Short-term:      {horizon.get('short_term', 'N/A')}")
        print(f"   Medium-term:     {horizon.get('medium_term', 'N/A')}")
        print(f"   Long-term:       {horizon.get('long_term', 'N/A')}")
        print(f"\n   Recommended:     {horizon.get('recommended_period', 'N/A')}")

        # Disclaimer
        print(f"\n{'='*80}")
        print("  DISCLAIMER")
        print(f"{'='*80}")
        print("\n⚠️  This analysis is for informational purposes only.")
        print("   Not financial advice. Always conduct your own research.")
        print("   Past performance does not guarantee future results.")
        print("   Invest only what you can afford to lose.")
        print(f"\n{'='*80}\n")

    def run(self):
        """Run the complete stock prediction analysis"""
        try:
            # Fetch data
            self.fetch_data()

            # Analyze stock
            results = self.analyze_stock()

            # Display results
            self.display_results(results)

        except Exception as e:
            print(f"\n❌ Error during analysis: {str(e)}\n")
            import traceback
            traceback.print_exc()


def main():
    """Main entry point"""
    print("\n" + "="*80)
    print("  STOCK PREDICTOR - US Share Market Investment Tool")
    print("  Data from Yahoo Finance | Multi-Factor Analysis")
    print("="*80)

    if len(sys.argv) > 1:
        ticker = sys.argv[1]
    else:
        ticker = input("\nEnter stock ticker symbol (e.g., AAPL, MSFT, GOOGL): ").strip()

    if not ticker:
        print("\n❌ No ticker provided. Exiting.\n")
        sys.exit(1)

    predictor = StockPredictor(ticker)
    predictor.run()


if __name__ == "__main__":
    main()
