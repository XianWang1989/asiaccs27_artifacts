import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the stock data
Stocks = pd.read_csv('StockPrices.csv', parse_dates=True, index_col=0)
IBM = Stocks['IBM']
GE = Stocks['GE']

# Define the fixed window from GE (e.g., rows 1000 to 1029)
fixed_window_start = 1000
fixed_window_length = 30
GE_fixed = GE.iloc[fixed_window_start:fixed_window_start + fixed_window_length]

# Make sure the fixed window has the correct length
if len(GE_fixed) != fixed_window_length:
    raise ValueError("Fixed window is not of the correct length.")

# Compute rolling correlations of GE_fixed against all rolling windows of IBM
correlations = []
indices = []

for i in range(len(IBM) - fixed_window_length + 1):
    IBM_window = IBM.iloc[i:i + fixed_window_length]
    if IBM_window.isnull().any() or GE_fixed.isnull().any():
        correlations.append(np.nan)
    else:
        corr = GE_fixed.corr(IBM_window)
        correlations.append(corr)
    indices.append(IBM.index[i + fixed_window_length - 1])

# Convert to Series for easy plotting
rolling_corrs = pd.Series(correlations, index=indices)

# Plot the correlations
plt.figure(figsize=(12, 6))
plt.plot(rolling_corrs)
plt.title('Rolling Correlation: Fixed GE[1000:1030] vs Rolling IBM Windows')
plt.xlabel('Date')
plt.ylabel('Correlation')
plt.grid(True)
plt.show()
