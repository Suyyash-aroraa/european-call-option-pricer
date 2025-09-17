import pandas as pd
import numpy as np
import scipy.stats as stats
import yfinance as yf

# S_0 = stock price
# X = exercise price
# r = risk free interest
# T = time of expiration
# alpha = volatility of log prices

# European Call Option
### C_0 =  S_0*N(d_1) - X*e^(-r*T) * N(d_2)
### d_1 = (ln(S_0/X) + (r + (alpha^2/2))*T)/alpha * sqrt(T)
### d_2 = (ln(S_0/X) + (r - (alpha^2/2))*T)/alpha * sqrt(T)
### N(x) =  cummulative distribution of X
##### discount = e^(-r*T)

def calc_riskFreeReturn():
    treasury = yf.Ticker("^IRX")
    current_rate = float(treasury.history(period = "3mo")['Close'].iloc[-1]/100)
    return current_rate

class CallOption:
    def __init__(self, stockSign, exercisePrice, Time, period):
        self.stockTicker = yf.Ticker(stockSign)
        self.S_0 = float(self.stockTicker.history(period="1d")['Close'][-1])
        self.X = exercisePrice
        self.r = calc_riskFreeReturn()
        self.T = Time
        data = np.array(self.stockTicker.history(period='1y')['Close'][-period:])
        returns = np.diff(np.log(data))  # Calculate log returns
        self.alpha = np.std(returns) * np.sqrt(252)  # Annualize volatility
        
    def calc_price(self):
        d_1 = (np.log(self.S_0/self.X) + (self.r + (self.alpha**2/2))*self.T) / (self.alpha * np.sqrt(self.T))
        d_2 = d_1 - self.alpha * np.sqrt(self.T)

        N_d_1 = stats.norm.cdf(d_1)
        N_d_2 = stats.norm.cdf(d_2)

        callPrice = self.S_0 * N_d_1 - self.X * np.exp(-self.r * self.T) * N_d_2
        return callPrice


def main():
    print("=== Black-Scholes European Call Option Pricer ===\n")
    
    try:
        stock_symbol = input("Enter stock symbol (e.g., AAPL, TSLA): ").upper().strip()
        exercise_price = float(input("Enter exercise/strike price ($): "))
        time_to_expiry = float(input("Enter time to expiry (in years, e.g., 0.25 for 3 months): "))
        period = int(input("Enter number of days for volatility calculation (default 50): ") or "50")
        
        print("\nCalculating option price...")
        print("-" * 40)
        
        option = CallOption(stock_symbol, exercise_price, time_to_expiry, period)
   
        print(f"\nOption Details:")
        print(f"Stock Symbol: {stock_symbol}")
        print(f"Current Stock Price: ${option.S_0:.2f}")
        print(f"Strike Price: ${option.X:.2f}")
        print(f"Risk-free Rate: {option.r:.4f} ({option.r*100:.2f}%)")
        print(f"Time to Expiry: {option.T:.4f} years")
        print(f"Volatility (annualized): {option.alpha:.4f} ({option.alpha*100:.2f}%)")
        
        call_price = option.calc_price()
        print(f"\nCall Option Price: ${call_price:.2f}")
        
        
    except ValueError as e:
        print(f"Error: Invalid input. Please enter numeric values where required.")
    except Exception as e:
        print(f"Error: {str(e)}")
        print("Please check the stock symbol and try again.")

if __name__ == "__main__":
    main()