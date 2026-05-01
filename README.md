# Hyperliquid Trader Performance vs. Bitcoin Market Sentiment

## 📌 Assignment Overview
This project explores the relationship between trader execution performance on Hyperliquid and the overarching market psychology, quantified by the Bitcoin Fear & Greed Index. The objective is to uncover behavioral patterns and derive actionable, data-driven Web3 trading strategies.

## 🛠 Methodology
1. **Data Integration:** Merged granular Hyperliquid historical trader data with daily Bitcoin Fear/Greed classifications using standard timestamp alignment.
2. **Filtering:** Isolated execution data to specifically evaluate trades that closed a position, ensuring accurate PnL and Win Rate calculations.
3. **Aggregation:** Grouped trader metrics (Win Rate, Avg PnL, Position Sizing) across the five standard market sentiment tiers.

## 📊 Key Findings & Visualizations
![Sentiment Analysis](sentiment_analysis.png)

By aggregating the merged datasets, several counterintuitive trading behaviors emerged:

* **The Paradox of Position Sizing:** Traders drastically reduce their risk exposure during times of "Extreme Greed" (Avg. Position: $2,779). Conversely, they deploy their largest position sizes during standard "Fear" conditions (Avg. Position: $8,041).
* **The "Extreme Greed" Sweet Spot:** Despite smaller position sizes, trading during "Extreme Greed" yields the highest Average PnL per trade ($130.20) and the highest overall Win Rate (89.1%).
* **The Danger of "Extreme Fear":** When the market bottoms out in "Extreme Fear," trader performance suffers. This sentiment tier produces the lowest Win Rate (76.2%) and ties for the lowest Average PnL ($71.02).
* **Directional Penalties:** During "Extreme Fear," opening pure "Sell" positions acts as a massive wealth destroyer (42.2% win rate). In contrast, "Sell" actions executed during "Extreme Greed" boast a 92.4% win rate.

## 🚀 Proposed Trading Strategies
Based on the statistical evidence, I propose the following systematic strategies to optimize execution algorithms:

1. **Counter-Trend Shorting in Euphoria:** The data strongly supports taking aggressive "Sell" actions specifically when the market reaches "Extreme Greed." Algorithms should scale into short positions as the index crosses 75+.
2. **Invert the Retail Sizing Curve:** Current cohorts allocate massive capital during "Fear" (moderate returns) and scale back during "Extreme Greed" (highest statistical edge). A quantitative strategy should inverse this: allocate maximum leverage to mean-reversion setups specifically during Extreme Greed conditions.
3. **Hard Shorting Ban in Extreme Fear:** Implement a risk-management block on opening new short positions when the index drops below 25. Downward momentum is largely exhausted here; the system should strictly look to systemically "Close Shorts" during this window to lock in profits.