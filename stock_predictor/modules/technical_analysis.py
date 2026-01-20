"""
Technical Analysis Module
Implements various technical indicators and chart patterns
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
import warnings
warnings.filterwarnings('ignore')


class TechnicalAnalysis:
    """Performs technical analysis on stock data"""

    def __init__(self, data: pd.DataFrame):
        """
        Initialize Technical Analysis with historical data

        Args:
            data: DataFrame with OHLCV data
        """
        self.data = data.copy()
        self.signals = {}

    def calculate_sma(self, period: int = 20) -> pd.Series:
        """Calculate Simple Moving Average"""
        return self.data['Close'].rolling(window=period).mean()

    def calculate_ema(self, period: int = 20) -> pd.Series:
        """Calculate Exponential Moving Average"""
        return self.data['Close'].ewm(span=period, adjust=False).mean()

    def calculate_rsi(self, period: int = 14) -> pd.Series:
        """
        Calculate Relative Strength Index (RSI)

        Args:
            period: RSI period (default: 14)

        Returns:
            RSI values
        """
        delta = self.data['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()

        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def calculate_macd(self, fast: int = 12, slow: int = 26, signal: int = 9) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """
        Calculate MACD (Moving Average Convergence Divergence)

        Args:
            fast: Fast EMA period (default: 12)
            slow: Slow EMA period (default: 26)
            signal: Signal line period (default: 9)

        Returns:
            Tuple of (macd_line, signal_line, histogram)
        """
        ema_fast = self.data['Close'].ewm(span=fast, adjust=False).mean()
        ema_slow = self.data['Close'].ewm(span=slow, adjust=False).mean()

        macd_line = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=signal, adjust=False).mean()
        histogram = macd_line - signal_line

        return macd_line, signal_line, histogram

    def calculate_bollinger_bands(self, period: int = 20, std_dev: int = 2) -> Tuple[pd.Series, pd.Series, pd.Series]:
        """
        Calculate Bollinger Bands

        Args:
            period: Moving average period (default: 20)
            std_dev: Number of standard deviations (default: 2)

        Returns:
            Tuple of (upper_band, middle_band, lower_band)
        """
        middle_band = self.calculate_sma(period)
        std = self.data['Close'].rolling(window=period).std()

        upper_band = middle_band + (std * std_dev)
        lower_band = middle_band - (std * std_dev)

        return upper_band, middle_band, lower_band

    def calculate_stochastic(self, k_period: int = 14, d_period: int = 3) -> Tuple[pd.Series, pd.Series]:
        """
        Calculate Stochastic Oscillator

        Args:
            k_period: %K period (default: 14)
            d_period: %D period (default: 3)

        Returns:
            Tuple of (%K, %D)
        """
        low_min = self.data['Low'].rolling(window=k_period).min()
        high_max = self.data['High'].rolling(window=k_period).max()

        k_percent = 100 * ((self.data['Close'] - low_min) / (high_max - low_min))
        d_percent = k_percent.rolling(window=d_period).mean()

        return k_percent, d_percent

    def calculate_atr(self, period: int = 14) -> pd.Series:
        """
        Calculate Average True Range (ATR)

        Args:
            period: ATR period (default: 14)

        Returns:
            ATR values
        """
        high_low = self.data['High'] - self.data['Low']
        high_close = np.abs(self.data['High'] - self.data['Close'].shift())
        low_close = np.abs(self.data['Low'] - self.data['Close'].shift())

        true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        atr = true_range.rolling(window=period).mean()

        return atr

    def calculate_obv(self) -> pd.Series:
        """
        Calculate On-Balance Volume (OBV)

        Returns:
            OBV values
        """
        obv = pd.Series(index=self.data.index, dtype=float)
        obv.iloc[0] = self.data['Volume'].iloc[0]

        for i in range(1, len(self.data)):
            if self.data['Close'].iloc[i] > self.data['Close'].iloc[i - 1]:
                obv.iloc[i] = obv.iloc[i - 1] + self.data['Volume'].iloc[i]
            elif self.data['Close'].iloc[i] < self.data['Close'].iloc[i - 1]:
                obv.iloc[i] = obv.iloc[i - 1] - self.data['Volume'].iloc[i]
            else:
                obv.iloc[i] = obv.iloc[i - 1]

        return obv

    def calculate_adx(self, period: int = 14) -> pd.Series:
        """
        Calculate Average Directional Index (ADX)

        Args:
            period: ADX period (default: 14)

        Returns:
            ADX values
        """
        high_diff = self.data['High'].diff()
        low_diff = -self.data['Low'].diff()

        plus_dm = high_diff.where((high_diff > low_diff) & (high_diff > 0), 0)
        minus_dm = low_diff.where((low_diff > high_diff) & (low_diff > 0), 0)

        atr = self.calculate_atr(period)

        plus_di = 100 * (plus_dm.rolling(window=period).mean() / atr)
        minus_di = 100 * (minus_dm.rolling(window=period).mean() / atr)

        dx = 100 * np.abs(plus_di - minus_di) / (plus_di + minus_di)
        adx = dx.rolling(window=period).mean()

        return adx

    def analyze_all_indicators(self) -> Dict:
        """
        Calculate all technical indicators and generate signals

        Returns:
            Dictionary containing all indicators and their signals
        """
        current_price = self.data['Close'].iloc[-1]

        # Moving Averages
        sma_20 = self.calculate_sma(20)
        sma_50 = self.calculate_sma(50)
        sma_200 = self.calculate_sma(200)
        ema_12 = self.calculate_ema(12)
        ema_26 = self.calculate_ema(26)

        # RSI
        rsi = self.calculate_rsi(14)
        current_rsi = rsi.iloc[-1]

        # MACD
        macd_line, signal_line, histogram = self.calculate_macd()

        # Bollinger Bands
        upper_band, middle_band, lower_band = self.calculate_bollinger_bands()

        # Stochastic
        k_percent, d_percent = self.calculate_stochastic()

        # ATR
        atr = self.calculate_atr()

        # OBV
        obv = self.calculate_obv()

        # ADX
        adx = self.calculate_adx()

        # Generate signals
        signals = {
            'current_price': current_price,
            'sma_20': sma_20.iloc[-1] if not pd.isna(sma_20.iloc[-1]) else None,
            'sma_50': sma_50.iloc[-1] if not pd.isna(sma_50.iloc[-1]) else None,
            'sma_200': sma_200.iloc[-1] if not pd.isna(sma_200.iloc[-1]) else None,
            'ema_12': ema_12.iloc[-1] if not pd.isna(ema_12.iloc[-1]) else None,
            'ema_26': ema_26.iloc[-1] if not pd.isna(ema_26.iloc[-1]) else None,
            'rsi': current_rsi if not pd.isna(current_rsi) else None,
            'macd': macd_line.iloc[-1] if not pd.isna(macd_line.iloc[-1]) else None,
            'macd_signal': signal_line.iloc[-1] if not pd.isna(signal_line.iloc[-1]) else None,
            'macd_histogram': histogram.iloc[-1] if not pd.isna(histogram.iloc[-1]) else None,
            'bb_upper': upper_band.iloc[-1] if not pd.isna(upper_band.iloc[-1]) else None,
            'bb_middle': middle_band.iloc[-1] if not pd.isna(middle_band.iloc[-1]) else None,
            'bb_lower': lower_band.iloc[-1] if not pd.isna(lower_band.iloc[-1]) else None,
            'stoch_k': k_percent.iloc[-1] if not pd.isna(k_percent.iloc[-1]) else None,
            'stoch_d': d_percent.iloc[-1] if not pd.isna(d_percent.iloc[-1]) else None,
            'atr': atr.iloc[-1] if not pd.isna(atr.iloc[-1]) else None,
            'obv': obv.iloc[-1] if not pd.isna(obv.iloc[-1]) else None,
            'adx': adx.iloc[-1] if not pd.isna(adx.iloc[-1]) else None,
        }

        # Technical signals
        technical_signals = self._generate_technical_signals(signals)
        signals['technical_signals'] = technical_signals

        return signals

    def _generate_technical_signals(self, indicators: Dict) -> Dict:
        """
        Generate buy/sell/hold signals based on technical indicators

        Args:
            indicators: Dictionary of calculated indicators

        Returns:
            Dictionary of signals with explanations
        """
        signals = {}
        score = 0  # Overall technical score (-100 to 100)

        # RSI Signal
        if indicators['rsi'] is not None:
            if indicators['rsi'] < 30:
                signals['rsi_signal'] = 'OVERSOLD (Potential Buy)'
                score += 15
            elif indicators['rsi'] > 70:
                signals['rsi_signal'] = 'OVERBOUGHT (Potential Sell)'
                score -= 15
            else:
                signals['rsi_signal'] = 'NEUTRAL'

        # MACD Signal
        if indicators['macd'] is not None and indicators['macd_signal'] is not None:
            if indicators['macd'] > indicators['macd_signal']:
                signals['macd_signal'] = 'BULLISH (Buy Signal)'
                score += 10
            else:
                signals['macd_signal'] = 'BEARISH (Sell Signal)'
                score -= 10

        # Moving Average Signals
        if indicators['sma_50'] is not None and indicators['sma_200'] is not None:
            if indicators['sma_50'] > indicators['sma_200']:
                signals['golden_cross'] = 'YES (Bullish)'
                score += 15
            elif indicators['sma_50'] < indicators['sma_200']:
                signals['death_cross'] = 'YES (Bearish)'
                score -= 15

        # Price vs Moving Averages
        ma_signals = []
        if indicators['sma_20'] is not None:
            if indicators['current_price'] > indicators['sma_20']:
                ma_signals.append('Above SMA20')
                score += 5
            else:
                ma_signals.append('Below SMA20')
                score -= 5

        if indicators['sma_50'] is not None:
            if indicators['current_price'] > indicators['sma_50']:
                ma_signals.append('Above SMA50')
                score += 5
            else:
                ma_signals.append('Below SMA50')
                score -= 5

        signals['ma_position'] = ', '.join(ma_signals) if ma_signals else 'N/A'

        # Bollinger Bands Signal
        if all([indicators['bb_upper'], indicators['bb_lower'], indicators['bb_middle']]):
            if indicators['current_price'] < indicators['bb_lower']:
                signals['bb_signal'] = 'Near Lower Band (Potential Buy)'
                score += 10
            elif indicators['current_price'] > indicators['bb_upper']:
                signals['bb_signal'] = 'Near Upper Band (Potential Sell)'
                score -= 10
            else:
                signals['bb_signal'] = 'Within Bands (Normal)'

        # Stochastic Signal
        if indicators['stoch_k'] is not None:
            if indicators['stoch_k'] < 20:
                signals['stochastic_signal'] = 'OVERSOLD (Potential Buy)'
                score += 10
            elif indicators['stoch_k'] > 80:
                signals['stochastic_signal'] = 'OVERBOUGHT (Potential Sell)'
                score -= 10
            else:
                signals['stochastic_signal'] = 'NEUTRAL'

        # ADX Trend Strength
        if indicators['adx'] is not None:
            if indicators['adx'] > 25:
                signals['trend_strength'] = 'STRONG TREND'
            else:
                signals['trend_strength'] = 'WEAK TREND'
                score -= 5

        # Overall Score
        signals['technical_score'] = max(-100, min(100, score))

        # Overall Recommendation
        if score > 30:
            signals['technical_recommendation'] = 'STRONG BUY'
        elif score > 10:
            signals['technical_recommendation'] = 'BUY'
        elif score > -10:
            signals['technical_recommendation'] = 'HOLD'
        elif score > -30:
            signals['technical_recommendation'] = 'SELL'
        else:
            signals['technical_recommendation'] = 'STRONG SELL'

        return signals
