import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the datasets
hist_df = pd.read_csv("historical_data.csv")
fg_df = pd.read_csv("fear_greed_index.csv")

# 2. Data Cleaning and Date Formatting
# Convert Timestamp IST to datetime and extract Date in YYYY-MM-DD format
hist_df['Datetime'] = pd.to_datetime(hist_df['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce')
hist_df['date'] = hist_df['Datetime'].dt.strftime('%Y-%m-%d')

# Merge Datasets on the date column
merged_df = pd.merge(hist_df, fg_df, on='date', how='inner')

# Identify trades that actually closed a position (where Closed PnL is non-zero)
closed_trades = merged_df[merged_df['Closed PnL'] != 0].copy()
closed_trades['Win'] = closed_trades['Closed PnL'] > 0

# 3. Aggregation & Metrics
sentiment_stats = closed_trades.groupby('classification').agg(
    Trade_Count=('Account', 'count'),
    Total_PnL=('Closed PnL', 'sum'),
    Avg_PnL=('Closed PnL', 'mean'),
    Win_Rate=('Win', 'mean'),
    Avg_Size_USD=('Size USD', 'mean')
).reset_index()

# Sort logically based on standard Fear/Greed progression
sort_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
sentiment_stats['classification'] = pd.Categorical(sentiment_stats['classification'], categories=sort_order, ordered=True)
sentiment_stats = sentiment_stats.sort_values('classification')

# 4. Visualizations (Generates the chart)
plt.style.use('dark_background') 
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Plot 1: Win Rate
sns.barplot(x='classification', y='Win_Rate', data=sentiment_stats, ax=axes[0], palette='coolwarm')
axes[0].set_title('Trader Win Rate by Market Sentiment')
axes[0].set_ylabel('Win Rate (%)')
axes[0].tick_params(axis='x', rotation=45)

# Plot 2: Average PnL
sns.barplot(x='classification', y='Avg_PnL', data=sentiment_stats, ax=axes[1], palette='coolwarm')
axes[1].set_title('Average PnL per Trade by Sentiment')
axes[1].set_ylabel('Avg Closed PnL (USD)')
axes[1].tick_params(axis='x', rotation=45)

# Plot 3: Trade Sizes
sns.barplot(x='classification', y='Avg_Size_USD', data=sentiment_stats, ax=axes[2], palette='viridis')
axes[2].set_title('Average Trade Size (USD) by Sentiment')
axes[2].set_ylabel('Avg Position Size (USD)')
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('sentiment_analysis.png', transparent=True)
print("Analysis complete. Chart saved as sentiment_analysis.png")
plt.show()