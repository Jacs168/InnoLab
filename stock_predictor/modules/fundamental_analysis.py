"""
Fundamental Analysis Module
Analyzes company fundamentals and financial health
"""

from typing import Dict
import warnings
warnings.filterwarnings('ignore')


class FundamentalAnalysis:
    """Performs fundamental analysis on company data"""

    def __init__(self, company_info: Dict):
        """
        Initialize Fundamental Analysis with company information

        Args:
            company_info: Dictionary containing company fundamental data
        """
        self.info = company_info

    def analyze_valuation(self) -> Dict:
        """
        Analyze company valuation metrics

        Returns:
            Dictionary with valuation analysis and signals
        """
        signals = {}
        score = 0

        # P/E Ratio Analysis
        pe_ratio = self.info.get('pe_ratio')
        if pe_ratio:
            if pe_ratio < 15:
                signals['pe_analysis'] = f'Undervalued (P/E: {pe_ratio:.2f} < 15)'
                score += 15
            elif pe_ratio < 25:
                signals['pe_analysis'] = f'Fairly Valued (P/E: {pe_ratio:.2f})'
                score += 5
            else:
                signals['pe_analysis'] = f'Overvalued (P/E: {pe_ratio:.2f} > 25)'
                score -= 10
        else:
            signals['pe_analysis'] = 'P/E Ratio not available'

        # Forward P/E
        forward_pe = self.info.get('forward_pe')
        if forward_pe:
            if forward_pe < pe_ratio if pe_ratio else True:
                signals['forward_pe_analysis'] = f'Growth Expected (Forward P/E: {forward_pe:.2f})'
                score += 10
            else:
                signals['forward_pe_analysis'] = f'Slower Growth (Forward P/E: {forward_pe:.2f})'

        # PEG Ratio (P/E to Growth)
        peg_ratio = self.info.get('peg_ratio')
        if peg_ratio:
            if peg_ratio < 1:
                signals['peg_analysis'] = f'Undervalued relative to growth (PEG: {peg_ratio:.2f})'
                score += 15
            elif peg_ratio < 2:
                signals['peg_analysis'] = f'Fair valuation (PEG: {peg_ratio:.2f})'
                score += 5
            else:
                signals['peg_analysis'] = f'Overvalued relative to growth (PEG: {peg_ratio:.2f})'
                score -= 10
        else:
            signals['peg_analysis'] = 'PEG Ratio not available'

        # Price to Book
        price_to_book = self.info.get('price_to_book')
        if price_to_book:
            if price_to_book < 1:
                signals['pb_analysis'] = f'Trading below book value (P/B: {price_to_book:.2f})'
                score += 10
            elif price_to_book < 3:
                signals['pb_analysis'] = f'Reasonable P/B ratio ({price_to_book:.2f})'
                score += 5
            else:
                signals['pb_analysis'] = f'High P/B ratio ({price_to_book:.2f})'
                score -= 5

        signals['valuation_score'] = score
        return signals

    def analyze_profitability(self) -> Dict:
        """
        Analyze company profitability metrics

        Returns:
            Dictionary with profitability analysis
        """
        signals = {}
        score = 0

        # Profit Margin
        profit_margin = self.info.get('profit_margin')
        if profit_margin:
            profit_pct = profit_margin * 100
            if profit_pct > 20:
                signals['profit_margin_analysis'] = f'Excellent profitability ({profit_pct:.2f}%)'
                score += 15
            elif profit_pct > 10:
                signals['profit_margin_analysis'] = f'Good profitability ({profit_pct:.2f}%)'
                score += 10
            elif profit_pct > 5:
                signals['profit_margin_analysis'] = f'Moderate profitability ({profit_pct:.2f}%)'
                score += 5
            else:
                signals['profit_margin_analysis'] = f'Low profitability ({profit_pct:.2f}%)'
                score -= 5

        # Operating Margin
        operating_margin = self.info.get('operating_margin')
        if operating_margin:
            op_pct = operating_margin * 100
            if op_pct > 15:
                signals['operating_margin_analysis'] = f'Strong operations ({op_pct:.2f}%)'
                score += 10
            elif op_pct > 10:
                signals['operating_margin_analysis'] = f'Healthy operations ({op_pct:.2f}%)'
                score += 5
            else:
                signals['operating_margin_analysis'] = f'Weak operations ({op_pct:.2f}%)'

        # ROE (Return on Equity)
        roe = self.info.get('roe')
        if roe:
            roe_pct = roe * 100
            if roe_pct > 20:
                signals['roe_analysis'] = f'Excellent ROE ({roe_pct:.2f}%)'
                score += 15
            elif roe_pct > 15:
                signals['roe_analysis'] = f'Good ROE ({roe_pct:.2f}%)'
                score += 10
            elif roe_pct > 10:
                signals['roe_analysis'] = f'Average ROE ({roe_pct:.2f}%)'
                score += 5
            else:
                signals['roe_analysis'] = f'Low ROE ({roe_pct:.2f}%)'

        # ROA (Return on Assets)
        roa = self.info.get('roa')
        if roa:
            roa_pct = roa * 100
            if roa_pct > 10:
                signals['roa_analysis'] = f'Efficient asset use ({roa_pct:.2f}%)'
                score += 10
            elif roa_pct > 5:
                signals['roa_analysis'] = f'Moderate efficiency ({roa_pct:.2f}%)'
                score += 5

        signals['profitability_score'] = score
        return signals

    def analyze_growth(self) -> Dict:
        """
        Analyze company growth metrics

        Returns:
            Dictionary with growth analysis
        """
        signals = {}
        score = 0

        # Revenue Growth
        revenue_growth = self.info.get('revenue_growth')
        if revenue_growth:
            growth_pct = revenue_growth * 100
            if growth_pct > 20:
                signals['revenue_growth_analysis'] = f'Strong growth ({growth_pct:.2f}%)'
                score += 20
            elif growth_pct > 10:
                signals['revenue_growth_analysis'] = f'Good growth ({growth_pct:.2f}%)'
                score += 15
            elif growth_pct > 5:
                signals['revenue_growth_analysis'] = f'Moderate growth ({growth_pct:.2f}%)'
                score += 10
            elif growth_pct > 0:
                signals['revenue_growth_analysis'] = f'Slow growth ({growth_pct:.2f}%)'
                score += 5
            else:
                signals['revenue_growth_analysis'] = f'Declining revenue ({growth_pct:.2f}%)'
                score -= 15

        # Earnings Growth
        earnings_growth = self.info.get('earnings_growth')
        if earnings_growth:
            eg_pct = earnings_growth * 100
            if eg_pct > 25:
                signals['earnings_growth_analysis'] = f'Exceptional earnings growth ({eg_pct:.2f}%)'
                score += 20
            elif eg_pct > 15:
                signals['earnings_growth_analysis'] = f'Strong earnings growth ({eg_pct:.2f}%)'
                score += 15
            elif eg_pct > 5:
                signals['earnings_growth_analysis'] = f'Moderate earnings growth ({eg_pct:.2f}%)'
                score += 10
            elif eg_pct > 0:
                signals['earnings_growth_analysis'] = f'Slow earnings growth ({eg_pct:.2f}%)'
                score += 5
            else:
                signals['earnings_growth_analysis'] = f'Declining earnings ({eg_pct:.2f}%)'
                score -= 15

        signals['growth_score'] = score
        return signals

    def analyze_financial_health(self) -> Dict:
        """
        Analyze company financial health and stability

        Returns:
            Dictionary with financial health analysis
        """
        signals = {}
        score = 0

        # Debt to Equity
        debt_to_equity = self.info.get('debt_to_equity')
        if debt_to_equity is not None:
            if debt_to_equity < 50:
                signals['debt_analysis'] = f'Low debt (D/E: {debt_to_equity:.2f})'
                score += 15
            elif debt_to_equity < 100:
                signals['debt_analysis'] = f'Moderate debt (D/E: {debt_to_equity:.2f})'
                score += 5
            elif debt_to_equity < 200:
                signals['debt_analysis'] = f'High debt (D/E: {debt_to_equity:.2f})'
                score -= 5
            else:
                signals['debt_analysis'] = f'Very high debt (D/E: {debt_to_equity:.2f})'
                score -= 15

        # Current Ratio (Liquidity)
        current_ratio = self.info.get('current_ratio')
        if current_ratio:
            if current_ratio > 2:
                signals['liquidity_analysis'] = f'Excellent liquidity (CR: {current_ratio:.2f})'
                score += 10
            elif current_ratio > 1.5:
                signals['liquidity_analysis'] = f'Good liquidity (CR: {current_ratio:.2f})'
                score += 5
            elif current_ratio > 1:
                signals['liquidity_analysis'] = f'Adequate liquidity (CR: {current_ratio:.2f})'
            else:
                signals['liquidity_analysis'] = f'Poor liquidity (CR: {current_ratio:.2f})'
                score -= 10

        # Quick Ratio
        quick_ratio = self.info.get('quick_ratio')
        if quick_ratio:
            if quick_ratio > 1:
                signals['quick_ratio_analysis'] = f'Good short-term health (QR: {quick_ratio:.2f})'
                score += 5
            else:
                signals['quick_ratio_analysis'] = f'Weak short-term position (QR: {quick_ratio:.2f})'
                score -= 5

        signals['financial_health_score'] = score
        return signals

    def analyze_dividend(self) -> Dict:
        """
        Analyze dividend metrics

        Returns:
            Dictionary with dividend analysis
        """
        signals = {}
        score = 0

        dividend_yield = self.info.get('dividend_yield')
        if dividend_yield and dividend_yield > 0:
            yield_pct = dividend_yield * 100
            if yield_pct > 4:
                signals['dividend_analysis'] = f'High dividend yield ({yield_pct:.2f}%)'
                score += 10
            elif yield_pct > 2:
                signals['dividend_analysis'] = f'Good dividend yield ({yield_pct:.2f}%)'
                score += 5
            else:
                signals['dividend_analysis'] = f'Low dividend yield ({yield_pct:.2f}%)'
                score += 2
        else:
            signals['dividend_analysis'] = 'No dividend or N/A'

        signals['dividend_score'] = score
        return signals

    def analyze_market_sentiment(self) -> Dict:
        """
        Analyze analyst ratings and market sentiment

        Returns:
            Dictionary with market sentiment analysis
        """
        signals = {}
        score = 0

        # Analyst Recommendation
        recommendation = self.info.get('recommendation', '').lower()
        analyst_rating = self.info.get('analyst_rating')

        if recommendation:
            if 'strong buy' in recommendation or 'buy' in recommendation:
                signals['analyst_recommendation'] = f'Analysts recommend: {recommendation.upper()}'
                score += 15
            elif 'hold' in recommendation:
                signals['analyst_recommendation'] = f'Analysts recommend: {recommendation.upper()}'
                score += 5
            elif 'sell' in recommendation:
                signals['analyst_recommendation'] = f'Analysts recommend: {recommendation.upper()}'
                score -= 15

        if analyst_rating:
            # Rating scale: 1=Strong Buy, 2=Buy, 3=Hold, 4=Sell, 5=Strong Sell
            if analyst_rating <= 2:
                signals['analyst_rating_score'] = f'Positive rating ({analyst_rating:.2f}/5)'
                score += 10
            elif analyst_rating <= 3:
                signals['analyst_rating_score'] = f'Neutral rating ({analyst_rating:.2f}/5)'
            else:
                signals['analyst_rating_score'] = f'Negative rating ({analyst_rating:.2f}/5)'
                score -= 10

        # Price Target
        current_price = self.info.get('current_price')
        target_price = self.info.get('target_mean_price')

        if current_price and target_price:
            upside = ((target_price - current_price) / current_price) * 100
            if upside > 20:
                signals['price_target'] = f'Significant upside potential ({upside:.1f}%)'
                score += 15
            elif upside > 10:
                signals['price_target'] = f'Good upside potential ({upside:.1f}%)'
                score += 10
            elif upside > 0:
                signals['price_target'] = f'Modest upside potential ({upside:.1f}%)'
                score += 5
            else:
                signals['price_target'] = f'Price above target ({upside:.1f}%)'
                score -= 10

        signals['sentiment_score'] = score
        return signals

    def comprehensive_analysis(self) -> Dict:
        """
        Perform comprehensive fundamental analysis

        Returns:
            Complete fundamental analysis with overall recommendation
        """
        valuation = self.analyze_valuation()
        profitability = self.analyze_profitability()
        growth = self.analyze_growth()
        health = self.analyze_financial_health()
        dividend = self.analyze_dividend()
        sentiment = self.analyze_market_sentiment()

        # Calculate overall score
        total_score = (
            valuation.get('valuation_score', 0) +
            profitability.get('profitability_score', 0) +
            growth.get('growth_score', 0) +
            health.get('financial_health_score', 0) +
            dividend.get('dividend_score', 0) +
            sentiment.get('sentiment_score', 0)
        )

        # Generate overall recommendation
        if total_score > 50:
            fundamental_recommendation = 'STRONG BUY'
        elif total_score > 25:
            fundamental_recommendation = 'BUY'
        elif total_score > -10:
            fundamental_recommendation = 'HOLD'
        elif total_score > -30:
            fundamental_recommendation = 'SELL'
        else:
            fundamental_recommendation = 'STRONG SELL'

        return {
            'valuation': valuation,
            'profitability': profitability,
            'growth': growth,
            'financial_health': health,
            'dividend': dividend,
            'market_sentiment': sentiment,
            'total_fundamental_score': total_score,
            'fundamental_recommendation': fundamental_recommendation
        }
