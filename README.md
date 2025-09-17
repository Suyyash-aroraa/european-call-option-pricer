# 📈 Black-Scholes European Call Option Pricer

A Python implementation of the famous Black-Scholes model for pricing European call options using real-time market data.

## 🚀 Features

- **Real-time data**: Fetches current stock prices and risk-free rates automatically
- **Accurate pricing**: Implements the complete Black-Scholes formula
- **Dynamic volatility**: Calculates historical volatility from actual price movements
- **Interactive interface**: User-friendly command-line interface
- **Comprehensive output**: Displays all key option parameters and pricing details

## 📊 What is the Black-Scholes Model?

The Black-Scholes model is a mathematical framework for pricing options contracts. It calculates the theoretical price of a European call option based on:

- **S₀**: Current stock price
- **X**: Strike/exercise price  
- **r**: Risk-free interest rate
- **T**: Time to expiration
- **σ**: Volatility of the underlying stock

### The Formula

```
C₀ = S₀ × N(d₁) - X × e^(-rT) × N(d₂)
```

Where:
- `d₁ = [ln(S₀/X) + (r + σ²/2)T] / (σ√T)`
- `d₂ = d₁ - σ√T`
- `N(x)` = Cumulative standard normal distribution

## 🛠️ Installation

### Prerequisites

Make sure you have Python 3.7+ installed, then install the required packages:

```bash
pip install pandas numpy scipy yfinance
```

### Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scipy**: Statistical functions
- **yfinance**: Yahoo Finance API for market data

## 💻 Usage

### Basic Usage

```bash
python black_scholes_pricer.py
```

### Example Session

```
=== Black-Scholes European Call Option Pricer ===

Enter stock symbol (e.g., AAPL, TSLA): AAPL
Enter exercise/strike price ($): 150
Enter time to expiry (in years, e.g., 0.25 for 3 months): 0.25
Enter number of days for volatility calculation (default 50): 50

Calculating option price...
----------------------------------------

Option Details:
Stock Symbol: AAPL
Current Stock Price: $175.43
Strike Price: $150.00
Risk-free Rate: 0.0525 (5.25%)
Time to Expiry: 0.2500 years
Volatility (annualized): 0.2840 (28.40%)

Call Option Price: $27.65
```

## 🏗️ Code Structure

### Classes

#### `CallOption`
The main class that encapsulates all option pricing logic:

```python
CallOption(stockSign, exercisePrice, Time, period)
```

**Parameters:**
- `stockSign`: Stock ticker symbol (e.g., "AAPL")
- `exercisePrice`: Strike price of the option
- `Time`: Time to expiration in years
- `period`: Number of historical days for volatility calculation

**Methods:**
- `calc_price()`: Calculates and returns the Black-Scholes option price

### Functions

#### `calc_riskFreeReturn()`
Automatically fetches the current 3-month Treasury bill rate as a proxy for the risk-free rate.

## 📈 How It Works

1. **Data Retrieval**: Fetches current stock price from Yahoo Finance
2. **Volatility Calculation**: Computes annualized volatility from historical log returns
3. **Risk-free Rate**: Automatically gets current Treasury bill rates
4. **Option Pricing**: Applies the Black-Scholes formula with real market data
5. **Results Display**: Shows all parameters and final option price

## 🎯 Use Cases

- **Educational**: Learn option pricing theory with real data
- **Research**: Analyze option values across different scenarios
- **Trading**: Quick theoretical price estimates (not investment advice!)
- **Academic**: Demonstrate financial modeling concepts

## ⚠️ Important Notes

- This calculator is for **European options only** (can only be exercised at expiration)
- Results are theoretical and assume market efficiency
- **Not investment advice** - always consult financial professionals
- Real option prices may differ due to market factors not captured in the model

## 🔧 Customization Ideas

Want to extend the project? Try adding:

- **Put option pricing**
- **Greeks calculation** (Delta, Gamma, Theta, Vega, Rho)
- **Graphical interface** with matplotlib
- **Multiple option comparison**
- **Monte Carlo simulation validation**
- **American option pricing** (binomial trees)

## 📝 Example Output Interpretation

If the calculated option price is **$27.65**:
- This represents the theoretical fair value of the call option
- If the market price is higher, the option might be overvalued
- If lower, it might be undervalued
- The actual price depends on supply, demand, and other market factors

## 🤝 Contributing

Feel free to fork this project and submit pull requests for:
- Bug fixes
- Feature enhancements
- Documentation improvements
- Code optimization

## 📜 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Fischer Black, Myron Scholes, and Robert Merton** for developing the groundbreaking option pricing model
- **Yahoo Finance** for providing free market data API
- **Python community** for excellent financial libraries

---

*Happy trading! 📊✨*

**Disclaimer**: This tool is for educational and research purposes only. It is not intended as investment advice. Always consult with qualified financial advisors before making investment decisions.