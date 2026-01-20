"""
Sentiment Analysis Module
Analyzes news sentiment and market mood using proven NLP techniques
"""

from textblob import TextBlob
from typing import Dict, List
import warnings
warnings.filterwarnings('ignore')


class SentimentAnalysis:
    """Performs sentiment analysis on news and text data"""

    def __init__(self, news_data: List[Dict]):
        """
        Initialize Sentiment Analysis with news data

        Args:
            news_data: List of news items from authoritative sources
        """
        self.news_data = news_data

    def analyze_text_sentiment(self, text: str) -> Dict:
        """
        Analyze sentiment of a single text using TextBlob

        Args:
            text: Text to analyze

        Returns:
            Dictionary with sentiment scores
        """
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity  # -1 (negative) to 1 (positive)
            subjectivity = blob.sentiment.subjectivity  # 0 (objective) to 1 (subjective)

            # Classify sentiment
            if polarity > 0.3:
                sentiment_label = 'POSITIVE'
            elif polarity > 0.1:
                sentiment_label = 'SLIGHTLY POSITIVE'
            elif polarity > -0.1:
                sentiment_label = 'NEUTRAL'
            elif polarity > -0.3:
                sentiment_label = 'SLIGHTLY NEGATIVE'
            else:
                sentiment_label = 'NEGATIVE'

            return {
                'polarity': polarity,
                'subjectivity': subjectivity,
                'sentiment': sentiment_label
            }
        except Exception as e:
            return {
                'polarity': 0,
                'subjectivity': 0,
                'sentiment': 'NEUTRAL',
                'error': str(e)
            }

    def analyze_news_sentiment(self) -> Dict:
        """
        Analyze sentiment of all news articles

        Returns:
            Dictionary with aggregated news sentiment analysis
        """
        if not self.news_data:
            return {
                'overall_sentiment': 'NEUTRAL',
                'average_polarity': 0,
                'sentiment_score': 0,
                'news_count': 0,
                'message': 'No news data available'
            }

        sentiments = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0

        analyzed_news = []

        for news_item in self.news_data:
            # Extract title and summary
            title = news_item.get('title', '')
            summary = news_item.get('summary', '')

            # Combine title and summary for analysis (title weighted more)
            text = f"{title}. {title}. {summary}"

            sentiment = self.analyze_text_sentiment(text)
            sentiments.append(sentiment['polarity'])

            if sentiment['sentiment'] in ['POSITIVE', 'SLIGHTLY POSITIVE']:
                positive_count += 1
            elif sentiment['sentiment'] in ['NEGATIVE', 'SLIGHTLY NEGATIVE']:
                negative_count += 1
            else:
                neutral_count += 1

            analyzed_news.append({
                'title': title,
                'sentiment': sentiment['sentiment'],
                'polarity': sentiment['polarity'],
                'link': news_item.get('link', ''),
                'publisher': news_item.get('publisher', 'Unknown')
            })

        # Calculate average sentiment
        avg_polarity = sum(sentiments) / len(sentiments) if sentiments else 0

        # Determine overall sentiment
        if avg_polarity > 0.2:
            overall_sentiment = 'BULLISH'
            sentiment_score = 20
        elif avg_polarity > 0.1:
            overall_sentiment = 'SLIGHTLY BULLISH'
            sentiment_score = 10
        elif avg_polarity > -0.1:
            overall_sentiment = 'NEUTRAL'
            sentiment_score = 0
        elif avg_polarity > -0.2:
            overall_sentiment = 'SLIGHTLY BEARISH'
            sentiment_score = -10
        else:
            overall_sentiment = 'BEARISH'
            sentiment_score = -20

        # Calculate sentiment distribution
        total_news = len(self.news_data)
        positive_ratio = (positive_count / total_news * 100) if total_news > 0 else 0
        negative_ratio = (negative_count / total_news * 100) if total_news > 0 else 0
        neutral_ratio = (neutral_count / total_news * 100) if total_news > 0 else 0

        return {
            'overall_sentiment': overall_sentiment,
            'average_polarity': avg_polarity,
            'sentiment_score': sentiment_score,
            'news_count': total_news,
            'positive_count': positive_count,
            'negative_count': negative_count,
            'neutral_count': neutral_count,
            'positive_ratio': positive_ratio,
            'negative_ratio': negative_ratio,
            'neutral_ratio': neutral_ratio,
            'analyzed_news': analyzed_news[:5]  # Top 5 news items
        }

    def get_sentiment_signals(self) -> Dict:
        """
        Generate trading signals based on sentiment analysis

        Returns:
            Dictionary with sentiment-based signals
        """
        sentiment_analysis = self.analyze_news_sentiment()

        signals = {}
        score = sentiment_analysis.get('sentiment_score', 0)

        # Overall sentiment signal
        overall = sentiment_analysis.get('overall_sentiment', 'NEUTRAL')
        signals['news_sentiment'] = overall

        # Sentiment strength
        avg_polarity = sentiment_analysis.get('average_polarity', 0)
        if abs(avg_polarity) > 0.3:
            signals['sentiment_strength'] = 'STRONG'
        elif abs(avg_polarity) > 0.15:
            signals['sentiment_strength'] = 'MODERATE'
        else:
            signals['sentiment_strength'] = 'WEAK'

        # News distribution analysis
        positive_ratio = sentiment_analysis.get('positive_ratio', 0)
        negative_ratio = sentiment_analysis.get('negative_ratio', 0)

        if positive_ratio > 60:
            signals['news_distribution'] = f'Predominantly positive ({positive_ratio:.1f}% positive)'
        elif negative_ratio > 60:
            signals['news_distribution'] = f'Predominantly negative ({negative_ratio:.1f}% negative)'
        else:
            signals['news_distribution'] = 'Mixed news sentiment'

        # Generate recommendation based on sentiment
        if score > 15:
            signals['sentiment_recommendation'] = 'STRONG BUY (Very positive news)'
        elif score > 5:
            signals['sentiment_recommendation'] = 'BUY (Positive news)'
        elif score > -5:
            signals['sentiment_recommendation'] = 'HOLD (Neutral news)'
        elif score > -15:
            signals['sentiment_recommendation'] = 'SELL (Negative news)'
        else:
            signals['sentiment_recommendation'] = 'STRONG SELL (Very negative news)'

        signals['sentiment_score'] = score
        signals['news_count'] = sentiment_analysis.get('news_count', 0)

        # Include top news headlines
        top_news = sentiment_analysis.get('analyzed_news', [])
        if top_news:
            signals['recent_headlines'] = [
                {
                    'title': item['title'],
                    'sentiment': item['sentiment'],
                    'publisher': item['publisher']
                }
                for item in top_news
            ]

        return signals

    def calculate_fear_greed_index(self, market_data: Dict = None) -> Dict:
        """
        Calculate a simplified fear & greed index based on news sentiment

        Args:
            market_data: Optional market data for enhanced calculation

        Returns:
            Dictionary with fear & greed index
        """
        sentiment_analysis = self.analyze_news_sentiment()
        avg_polarity = sentiment_analysis.get('average_polarity', 0)

        # Convert polarity to 0-100 scale (50 is neutral)
        # Polarity ranges from -1 to 1, we map to 0-100
        index = int((avg_polarity + 1) * 50)
        index = max(0, min(100, index))  # Clamp between 0-100

        if index >= 75:
            classification = 'EXTREME GREED'
            signal = 'Market may be overheated - Consider taking profits'
        elif index >= 60:
            classification = 'GREED'
            signal = 'Market is optimistic - Watch for reversal signs'
        elif index >= 45:
            classification = 'NEUTRAL (Slight Greed)'
            signal = 'Market is balanced with slight optimism'
        elif index >= 30:
            classification = 'NEUTRAL (Slight Fear)'
            signal = 'Market is balanced with slight caution'
        elif index >= 15:
            classification = 'FEAR'
            signal = 'Market is pessimistic - Potential buying opportunity'
        else:
            classification = 'EXTREME FEAR'
            signal = 'Market panic - Strong contrarian buy signal'

        return {
            'fear_greed_index': index,
            'classification': classification,
            'signal': signal,
            'based_on': 'News sentiment analysis'
        }
