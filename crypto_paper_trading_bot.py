#!/usr/bin/env python3
"""
Cryptocurrency Paper Trading Bot - Educational Version

This script simulates cryptocurrency trading without using real money or external APIs.
It's designed to teach fundamental concepts of algorithmic trading, including:
- Moving average calculations
- Trading signal generation
- Portfolio tracking
- Risk management simulation

The bot uses simulated price data to demonstrate how a moving average crossover
strategy works in practice.
"""

import random
from typing import List, Tuple, Dict

class CryptoTradingBot:
    """
    A simulated cryptocurrency trading bot that demonstrates basic trading strategies.
    
    This class encapsulates all the trading logic and maintains the virtual portfolio.
    It's designed to be educational, showing how real trading bots work without
    the complexity of actual market connections.
    """
    
    def __init__(self, initial_balance: float, base_currency: str = "NGN"):
        """
        Initialize the trading bot with starting capital and configuration.
        
        Args:
            initial_balance: Starting amount in base currency (e.g., ₦1,000,000)
            base_currency: The currency used for all transactions (e.g., NGN, USD)
        
        Why we need this: Every trading bot needs a starting point. This initializes
        our virtual portfolio and sets up the basic trading environment.
        """
        self.base_currency = base_currency
        self.initial_balance = initial_balance
        self.current_balance = initial_balance  # Current cash available for trading
        self.crypto_balance = 0.0  # Amount of cryptocurrency currently held
        self.trade_history = []  # Record of all trades for analysis
        self.current_price = 0.0  # Latest known price of the cryptocurrency
        
        # Trading parameters - these control how aggressive our strategy is
        self.short_window = 5  # Short-term moving average period (5 days)
        self.long_window = 20  # Long-term moving average period (20 days)
        
        print(f"🤖 Trading Bot initialized with {base_currency} {initial_balance:,.2f}")
        print(f"📊 Short MA window: {self.short_window} days, Long MA window: {self.long_window} days")
        print("-" * 60)

    def generate_simulated_prices(self, days: int, base_price: float, volatility: float = 0.05) -> List[float]:
        """
        Create realistic-looking price data for educational purposes.
        
        Args:
            days: Number of days to simulate
            base_price: Starting price of the cryptocurrency
            volatility: How much the price can change each day (5% default)
        
        Returns:
            List of simulated daily prices
            
        Why simulate prices? In real trading, we'd get prices from an exchange API.
        For learning purposes, simulated data lets us focus on the trading logic
        without worrying about network issues or API rate limits.
        """
        prices = [base_price]
        
        for day in range(1, days):
            # Generate a random price change based on volatility
            # This simulates the natural ups and downs of cryptocurrency markets
            change_percent = random.uniform(-volatility, volatility)
            new_price = prices[-1] * (1 + change_percent)
            prices.append(round(new_price, 4))
        
        return prices

    def calculate_moving_averages(self, prices: List[float], short_window: int, long_window: int) -> Tuple[List[float], List[float]]:
        """
        Calculate short-term and long-term moving averages from price data.
        
        Args:
            prices: List of daily cryptocurrency prices
            short_window: Number of days for short-term average
            long_window: Number of days for long-term average
        
        Returns:
            Tuple of (short_ma, long_ma) lists
            
        What is a moving average? It's the average price over a specific time period.
        Moving averages help smooth out daily price fluctuations and reveal trends.
        
        Why two different periods? Short-term averages react quickly to price changes
        (good for catching trends early), while long-term averages are more stable
        (good for identifying the overall market direction).
        """
        short_ma = []
        long_ma = []
        
        # Calculate short-term moving average
        for i in range(len(prices)):
            if i < short_window - 1:
                # Not enough data yet, use available prices
                short_ma.append(sum(prices[:i+1]) / (i+1))
            else:
                # Calculate average over the short window
                window_prices = prices[i-short_window+1:i+1]
                short_ma.append(sum(window_prices) / short_window)
        
        # Calculate long-term moving average
        for i in range(len(prices)):
            if i < long_window - 1:
                # Not enough data yet, use available prices
                long_ma.append(sum(prices[:i+1]) / (i+1))
            else:
                # Calculate average over the long window
                window_prices = prices[i-long_window+1:i+1]
                long_ma.append(sum(window_prices) / long_window)
        
        return short_ma, long_ma

    def check_trading_signals(self, short_ma: float, long_ma: float, previous_short_ma: float, previous_long_ma: float) -> str:
        """
        Determine if we should buy, sell, or hold based on moving average crossovers.
        
        Args:
            short_ma: Current short-term moving average
            long_ma: Current long-term moving average
            previous_short_ma: Previous short-term moving average
            previous_long_ma: Previous long-term moving average
        
        Returns:
            Trading signal: "BUY", "SELL", or "HOLD"
            
        How does the crossover strategy work?
        
        BUY Signal: When the short-term average crosses ABOVE the long-term average
        - This suggests the price is trending upward and we should buy
        
        SELL Signal: When the short-term average crosses BELOW the long-term average  
        - This suggests the price is trending downward and we should sell
        
        HOLD: When no crossover has occurred, maintain current position
        
        This is a classic technical analysis strategy that many traders use to
        identify trend changes and entry/exit points.
        """
        # Check for BUY signal: short MA crosses above long MA
        if previous_short_ma <= previous_long_ma and short_ma > long_ma:
            return "BUY"
        
        # Check for SELL signal: short MA crosses below long MA
        elif previous_short_ma >= previous_long_ma and short_ma < long_ma:
            return "SELL"
        
        # No crossover, maintain current position
        else:
            return "HOLD"

    def execute_trade(self, signal: str, price: float, day: int):
        """
        Execute a buy or sell order based on the trading signal.
        
        Args:
            signal: Trading signal ("BUY", "SELL", or "HOLD")
            price: Current cryptocurrency price
            day: Current trading day number
        
        Why do we need this function? In real trading, this would connect to an
        exchange to place actual orders. Here, we're simulating the execution
        to track our virtual portfolio performance.
        """
        if signal == "BUY" and self.current_balance > 0:
            # Calculate how much cryptocurrency we can buy with our available balance
            # We use 95% of available balance to leave some cash for fees (simulated)
            trade_amount = self.current_balance * 0.95
            crypto_bought = trade_amount / price
            
            # Update our portfolio
            self.crypto_balance += crypto_bought
            self.current_balance -= trade_amount
            
            # Record the trade for analysis
            trade_record = {
                'day': day,
                'action': 'BUY',
                'price': price,
                'amount': crypto_bought,
                'balance_after': self.current_balance,
                'crypto_after': self.crypto_balance
            }
            self.trade_history.append(trade_record)
            
            print(f"📈 Day {day}: BUY {crypto_bought:.4f} at {price:.4f} {self.base_currency}")
            print(f"   💰 Balance: {self.current_balance:.2f} {self.base_currency}")
            print(f"   🪙 Crypto: {self.crypto_balance:.4f}")
            
        elif signal == "SELL" and self.crypto_balance > 0:
            # Sell all our cryptocurrency at the current price
            trade_amount = self.crypto_balance * price
            crypto_sold = self.crypto_balance
            
            # Update our portfolio
            self.current_balance += trade_amount
            self.crypto_balance = 0
            
            # Record the trade for analysis
            trade_record = {
                'day': day,
                'action': 'SELL',
                'price': price,
                'amount': crypto_sold,
                'balance_after': self.current_balance,
                'crypto_after': self.crypto_balance
            }
            self.trade_history.append(trade_record)
            
            print(f"📉 Day {day}: SELL {crypto_sold:.4f} at {price:.4f} {self.base_currency}")
            print(f"   💰 Balance: {self.current_balance:.2f} {self.base_currency}")
            print(f"   🪙 Crypto: {self.crypto_balance:.4f}")

    def run_simulation(self, prices: List[float]):
        """
        Run the complete trading simulation using the provided price data.
        
        Args:
            prices: List of daily cryptocurrency prices to trade against
            
        This is the main function that orchestrates the entire trading process.
        It demonstrates how a real trading bot would continuously monitor the market
        and make decisions based on technical indicators.
        """
        print(f"🚀 Starting trading simulation with {len(prices)} days of data...")
        print(f"📅 Price range: {min(prices):.4f} - {max(prices):.4f} {self.base_currency}")
        print("-" * 60)
        
        # Calculate moving averages for the entire price series
        short_ma, long_ma = self.calculate_moving_averages(prices, self.short_window, self.long_window)
        
        # Main trading loop - this simulates checking the market every day
        for day in range(len(prices)):
            current_price = prices[day]
            self.current_price = current_price
            
            # Skip the first few days until we have enough data for moving averages
            if day < self.long_window:
                continue
            
            # Get current and previous moving average values
            current_short_ma = short_ma[day]
            current_long_ma = long_ma[day]
            previous_short_ma = short_ma[day-1]
            previous_long_ma = long_ma[day-1]
            
            # Check for trading signals
            signal = self.check_trading_signals(
                current_short_ma, current_long_ma,
                previous_short_ma, previous_long_ma
            )
            
            # Execute trades based on signals
            if signal in ["BUY", "SELL"]:
                self.execute_trade(signal, current_price, day)
            
            # Print daily status (every 5 days to avoid spam)
            if day % 5 == 0:
                print(f"📊 Day {day}: Price: {current_price:.4f}, "
                      f"Short MA: {current_short_ma:.4f}, Long MA: {current_long_ma:.4f}")
        
        print("-" * 60)
        print("🏁 Simulation completed!")

    def calculate_final_balance(self) -> float:
        """
        Calculate the total value of our portfolio at the end of trading.
        
        Returns:
            Total portfolio value in base currency
            
        This function converts our cryptocurrency holdings back to base currency
        using the final price, giving us our total portfolio value.
        """
        # Value of our cryptocurrency holdings at final price
        crypto_value = self.crypto_balance * self.current_price
        
        # Total portfolio value (cash + cryptocurrency)
        total_value = self.current_balance + crypto_value
        
        return total_value

    def generate_report(self):
        """
        Generate and display a comprehensive trading performance report.
        
        This function analyzes our trading performance and provides insights
        that would be valuable for improving the trading strategy.
        """
        final_balance = self.calculate_final_balance()
        total_return = final_balance - self.initial_balance
        return_percentage = (total_return / self.initial_balance) * 100
        
        print("\n" + "=" * 60)
        print("📊 TRADING PERFORMANCE REPORT")
        print("=" * 60)
        print(f"💰 Initial Balance: {self.base_currency} {self.initial_balance:,.2f}")
        print(f"💵 Final Balance: {self.base_currency} {final_balance:,.2f}")
        print(f"📈 Total Return: {self.base_currency} {total_return:+,.2f}")
        print(f"📊 Return Percentage: {return_percentage:+.2f}%")
        print(f"🪙 Final Crypto Holdings: {self.crypto_balance:.4f}")
        print(f"💸 Final Cash Balance: {self.current_balance:.2f} {self.base_currency}")
        
        # Trading statistics
        total_trades = len(self.trade_history)
        buy_trades = len([t for t in self.trade_history if t['action'] == 'BUY'])
        sell_trades = len([t for t in self.trade_history if t['action'] == 'SELL'])
        
        print(f"\n📈 Trading Activity:")
        print(f"   Total Trades: {total_trades}")
        print(f"   Buy Orders: {buy_trades}")
        print(f"   Sell Orders: {sell_trades}")
        
        # Strategy performance analysis
        if total_return > 0:
            print(f"\n🎉 Strategy Result: PROFITABLE! The moving average crossover strategy worked well.")
        elif total_return < 0:
            print(f"\n📉 Strategy Result: LOSS. This demonstrates that no strategy is perfect.")
        else:
            print(f"\n➖ Strategy Result: BREAK EVEN. No profit or loss.")
        
        print("=" * 60)

def main():
    """
    Main function that runs the complete trading bot demonstration.
    
    This function sets up the trading environment, runs the simulation,
    and displays the results. It's the entry point for the entire program.
    """
    print("🎯 Cryptocurrency Paper Trading Bot - Educational Version")
    print("=" * 60)
    
    # Configuration - these values can be easily changed to experiment
    initial_balance = 1000000  # ₦1,000,000 NGN starting capital
    base_currency = "NGN"
    simulation_days = 100  # Simulate 100 days of trading
    base_price = 500  # Starting price of 500 NGN per cryptocurrency unit
    volatility = 0.08  # 8% daily price volatility for realistic simulation
    
    # Create and configure the trading bot
    bot = CryptoTradingBot(initial_balance, base_currency)
    
    # Generate realistic price data for simulation
    print(f"📊 Generating {simulation_days} days of simulated price data...")
    prices = bot.generate_simulated_prices(simulation_days, base_price, volatility)
    
    # Run the complete trading simulation
    bot.run_simulation(prices)
    
    # Generate and display the final performance report
    bot.generate_report()
    
    print("\n🎓 Educational Notes:")
    print("• This simulation demonstrates basic algorithmic trading concepts")
    print("• Moving average crossovers are just one of many trading strategies")
    print("• Real trading involves additional factors like fees, slippage, and risk management")
    print("• Always paper trade before using real money!")
    print("\nHappy learning! 🚀")

if __name__ == "__main__":
    # Run the main function when the script is executed directly
    main()
