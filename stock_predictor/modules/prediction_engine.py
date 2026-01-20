"""
Prediction Engine Module
Combines technical, fundamental, and sentiment analysis to generate predictions
"""

from typing import Dict, List
import warnings
warnings.filterwarnings('ignore')


class PredictionEngine:
    """Combines all analyses to generate investment predictions and recommendations"""

    def __init__(self, technical_analysis: Dict, fundamental_analysis: Dict, sentiment_analysis: Dict):
        """
        Initialize Prediction Engine with all analysis results

        Args:
            technical_analysis: Results from technical analysis
            fundamental_analysis: Results from fundamental analysis
            sentiment_analysis: Results from sentiment analysis
        """
        self.technical = technical_analysis
        self.fundamental = fundamental_analysis
        self.sentiment = sentiment_analysis

    def calculate_composite_score(self) -> Dict:
        """
        Calculate composite score from all analyses

        Returns:
            Dictionary with composite scores and weights
        """
        # Extract scores from each analysis
        technical_score = self.technical.get('technical_signals', {}).get('technical_score', 0)
        fundamental_score = self.fundamental.get('total_fundamental_score', 0)
        sentiment_score = self.sentiment.get('sentiment_score', 0)

        # Define weights (can be adjusted based on investment strategy)
        # Conservative: More weight on fundamentals
        # Aggressive: More weight on technicals
        # Balanced: Equal weights
        weights = {
            'technical': 0.35,
            'fundamental': 0.45,
            'sentiment': 0.20
        }

        # Calculate weighted composite score
        composite_score = (
            technical_score * weights['technical'] +
            fundamental_score * weights['fundamental'] +
            sentiment_score * weights['sentiment']
        )

        return {
            'technical_score': technical_score,
            'fundamental_score': fundamental_score,
            'sentiment_score': sentiment_score,
            'composite_score': composite_score,
            'weights': weights
        }

    def generate_recommendation(self) -> Dict:
        """
        Generate final investment recommendation

        Returns:
            Dictionary with recommendation and confidence level
        """
        scores = self.calculate_composite_score()
        composite_score = scores['composite_score']

        # Get individual recommendations
        tech_rec = self.technical.get('technical_signals', {}).get('technical_recommendation', 'HOLD')
        fund_rec = self.fundamental.get('fundamental_recommendation', 'HOLD')
        sent_rec = self.sentiment.get('sentiment_recommendation', 'HOLD')

        # Generate overall recommendation based on composite score
        if composite_score > 40:
            recommendation = 'STRONG BUY'
            confidence = 'HIGH'
            action = 'Consider taking a significant position'
        elif composite_score > 20:
            recommendation = 'BUY'
            confidence = 'MODERATE'
            action = 'Consider accumulating shares'
        elif composite_score > 5:
            recommendation = 'WEAK BUY'
            confidence = 'LOW'
            action = 'Small position may be appropriate'
        elif composite_score > -5:
            recommendation = 'HOLD'
            confidence = 'NEUTRAL'
            action = 'Maintain current position, monitor closely'
        elif composite_score > -20:
            recommendation = 'WEAK SELL'
            confidence = 'LOW'
            action = 'Consider reducing position'
        elif composite_score > -40:
            recommendation = 'SELL'
            confidence = 'MODERATE'
            action = 'Consider exiting position'
        else:
            recommendation = 'STRONG SELL'
            confidence = 'HIGH'
            action = 'Exit position immediately'

        # Calculate agreement level between analyses
        recommendations = [tech_rec, fund_rec, sent_rec]
        buy_signals = sum(1 for r in recommendations if 'BUY' in r)
        sell_signals = sum(1 for r in recommendations if 'SELL' in r)

        if buy_signals == 3 or sell_signals == 3:
            agreement = 'UNANIMOUS'
        elif buy_signals >= 2 or sell_signals >= 2:
            agreement = 'MAJORITY'
        else:
            agreement = 'MIXED'

        return {
            'recommendation': recommendation,
            'confidence': confidence,
            'action': action,
            'composite_score': composite_score,
            'agreement': agreement,
            'technical_recommendation': tech_rec,
            'fundamental_recommendation': fund_rec,
            'sentiment_recommendation': sent_rec
        }

    def generate_risk_assessment(self) -> Dict:
        """
        Generate risk assessment based on all analyses

        Returns:
            Dictionary with risk metrics and warnings
        """
        risks = []
        risk_score = 0  # 0-100, higher is riskier

        # Technical risks
        rsi = self.technical.get('rsi')
        if rsi:
            if rsi > 75:
                risks.append('Overbought conditions (RSI > 75) - High correction risk')
                risk_score += 15
            elif rsi < 25:
                risks.append('Oversold conditions (RSI < 25) - Potential bounce')
                risk_score -= 5

        # Volatility risk (ATR)
        atr = self.technical.get('atr')
        current_price = self.technical.get('current_price')
        if atr and current_price:
            volatility_pct = (atr / current_price) * 100
            if volatility_pct > 5:
                risks.append(f'High volatility detected ({volatility_pct:.1f}%) - Increased risk')
                risk_score += 20
            elif volatility_pct > 3:
                risks.append(f'Moderate volatility ({volatility_pct:.1f}%)')
                risk_score += 10

        # Fundamental risks
        valuation = self.fundamental.get('valuation', {})
        pe_ratio = valuation.get('valuation_score', 0)
        if pe_ratio < -10:
            risks.append('Overvaluation concerns - May be trading above fair value')
            risk_score += 15

        # Financial health risks
        health = self.fundamental.get('financial_health', {})
        debt_score = health.get('financial_health_score', 0)
        if debt_score < -10:
            risks.append('High debt levels - Financial stability concern')
            risk_score += 20

        # Growth risks
        growth = self.fundamental.get('growth', {})
        growth_score = growth.get('growth_score', 0)
        if growth_score < 0:
            risks.append('Declining growth metrics - Revenue/earnings concerns')
            risk_score += 15

        # Sentiment risks
        sentiment_score = self.sentiment.get('sentiment_score', 0)
        if sentiment_score < -15:
            risks.append('Very negative news sentiment - Market pessimism')
            risk_score += 10

        # Beta risk (from company info if available)
        # Higher beta means higher market risk

        # Determine overall risk level
        if risk_score > 60:
            risk_level = 'VERY HIGH'
            risk_action = 'High risk investment - Only for risk-tolerant investors'
        elif risk_score > 40:
            risk_level = 'HIGH'
            risk_action = 'Significant risks present - Use caution'
        elif risk_score > 20:
            risk_level = 'MODERATE'
            risk_action = 'Normal market risks - Appropriate position sizing recommended'
        else:
            risk_level = 'LOW'
            risk_action = 'Relatively low risk profile'

        return {
            'risk_level': risk_level,
            'risk_score': risk_score,
            'risk_action': risk_action,
            'identified_risks': risks if risks else ['No major risks identified'],
            'risk_factors_count': len(risks)
        }

    def generate_entry_exit_levels(self) -> Dict:
        """
        Generate suggested entry and exit price levels

        Returns:
            Dictionary with price targets and stop losses
        """
        current_price = self.technical.get('current_price')
        if not current_price:
            return {'error': 'Current price not available'}

        # Support and resistance levels from Bollinger Bands
        bb_upper = self.technical.get('bb_upper')
        bb_lower = self.technical.get('bb_lower')
        bb_middle = self.technical.get('bb_middle')

        # ATR for stop loss calculation
        atr = self.technical.get('atr', current_price * 0.02)  # Default 2% if not available

        levels = {}

        # Entry levels
        recommendation = self.generate_recommendation()['recommendation']

        if 'BUY' in recommendation:
            # For buy recommendation
            levels['entry_level_1'] = current_price  # Current market price
            levels['entry_level_2'] = bb_lower if bb_lower else current_price * 0.97  # Support level
            levels['entry_action'] = 'Consider buying at current level or on dips'

            # Stop loss (2 ATR below entry or 5% below, whichever is tighter)
            stop_loss_atr = current_price - (2 * atr)
            stop_loss_pct = current_price * 0.95
            levels['stop_loss'] = max(stop_loss_atr, stop_loss_pct)

            # Target prices
            levels['target_1'] = current_price * 1.05  # 5% gain
            levels['target_2'] = current_price * 1.10  # 10% gain
            levels['target_3'] = current_price * 1.15  # 15% gain (stretch target)

        elif 'SELL' in recommendation:
            # For sell recommendation
            levels['exit_level_1'] = current_price  # Exit at market
            levels['exit_level_2'] = bb_upper if bb_upper else current_price * 1.03  # Resistance level
            levels['exit_action'] = 'Consider exiting position soon'

            # If holding, stop loss above current price
            levels['stop_loss'] = current_price * 1.05  # Stop loss 5% higher (for shorts)

        else:  # HOLD
            levels['action'] = 'Hold current position'
            levels['watch_level_support'] = bb_lower if bb_lower else current_price * 0.95
            levels['watch_level_resistance'] = bb_upper if bb_upper else current_price * 1.05
            levels['stop_loss'] = current_price * 0.93  # 7% stop loss for existing positions

        # Risk/Reward Ratio
        if 'target_2' in levels and 'stop_loss' in levels:
            potential_gain = levels['target_2'] - current_price
            potential_loss = current_price - levels['stop_loss']
            if potential_loss > 0:
                levels['risk_reward_ratio'] = potential_gain / potential_loss
            else:
                levels['risk_reward_ratio'] = None

        return levels

    def generate_time_horizon_advice(self) -> Dict:
        """
        Generate investment time horizon recommendations

        Returns:
            Dictionary with time horizon advice
        """
        # Based on different aspects of analysis
        tech_signals = self.technical.get('technical_signals', {})
        fund_analysis = self.fundamental

        advice = {}

        # Short-term (1-4 weeks)
        tech_score = tech_signals.get('technical_score', 0)
        if abs(tech_score) > 20:
            if tech_score > 0:
                advice['short_term'] = 'BULLISH - Technical indicators favor near-term upside'
            else:
                advice['short_term'] = 'BEARISH - Technical indicators suggest near-term weakness'
        else:
            advice['short_term'] = 'NEUTRAL - No strong short-term signals'

        # Medium-term (1-6 months)
        sentiment_score = self.sentiment.get('sentiment_score', 0)
        if abs(sentiment_score) > 10 or abs(tech_score) > 15:
            momentum = 'positive' if (sentiment_score + tech_score) > 0 else 'negative'
            advice['medium_term'] = f'Market sentiment and technicals show {momentum} momentum'
        else:
            advice['medium_term'] = 'Mixed signals - Monitor developments'

        # Long-term (6+ months)
        fund_score = fund_analysis.get('total_fundamental_score', 0)
        if fund_score > 30:
            advice['long_term'] = 'STRONG - Fundamentals support long-term holding'
        elif fund_score > 10:
            advice['long_term'] = 'POSITIVE - Good long-term prospects'
        elif fund_score > -10:
            advice['long_term'] = 'NEUTRAL - Average long-term outlook'
        else:
            advice['long_term'] = 'WEAK - Fundamental concerns for long-term'

        # Recommended holding period
        if fund_score > 25 and tech_score > 10:
            advice['recommended_period'] = 'LONG-TERM (6-12+ months) - Strong fundamentals with good entry point'
        elif abs(tech_score) > 20:
            advice['recommended_period'] = 'SHORT-TERM (1-4 weeks) - Capitalize on technical setup'
        elif fund_score > 15:
            advice['recommended_period'] = 'MEDIUM-LONG TERM (3-12 months) - Solid fundamentals'
        else:
            advice['recommended_period'] = 'SHORT-MEDIUM TERM (1-3 months) - Monitor closely'

        return advice

    def generate_complete_prediction(self) -> Dict:
        """
        Generate complete prediction with all components

        Returns:
            Comprehensive prediction dictionary
        """
        return {
            'scores': self.calculate_composite_score(),
            'recommendation': self.generate_recommendation(),
            'risk_assessment': self.generate_risk_assessment(),
            'price_levels': self.generate_entry_exit_levels(),
            'time_horizon': self.generate_time_horizon_advice()
        }
