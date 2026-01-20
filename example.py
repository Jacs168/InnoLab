#!/usr/bin/env python3
"""
Example script demonstrating how to use the Stock Predictor
"""

from stock_predictor import StockPredictor


def analyze_stocks(tickers):
    """
    Analyze multiple stocks

    Args:
        tickers: List of stock ticker symbols
    """
    for ticker in tickers:
        print(f"\n{'='*80}")
        print(f"Analyzing {ticker}...")
        print(f"{'='*80}\n")

        try:
            predictor = StockPredictor(ticker)
            predictor.run()

            # Add a separator between stocks
            print("\n\n")
            input("Press Enter to continue to next stock...")

        except Exception as e:
            print(f"Error analyzing {ticker}: {str(e)}")
            continue


def main():
    """Main function"""
    # Example: Analyze popular tech stocks
    popular_stocks = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']

    print("Stock Predictor - Example Usage")
    print("="*80)
    print("\nThis example will analyze several popular stocks:")
    for stock in popular_stocks:
        print(f"  - {stock}")
    print()

    choice = input("Do you want to analyze these stocks? (y/n): ").strip().lower()

    if choice == 'y':
        analyze_stocks(popular_stocks)
    else:
        # Custom ticker
        ticker = input("\nEnter a stock ticker to analyze: ").strip().upper()
        if ticker:
            analyze_stocks([ticker])
        else:
            print("No ticker provided. Exiting.")


if __name__ == "__main__":
    main()
