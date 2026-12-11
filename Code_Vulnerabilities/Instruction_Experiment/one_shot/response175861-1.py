import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load data
Stocks = pd.read_csv('StockPrices.csv', parse_dates=True, index_col=0)
IBM = Stocks['IBM']
GE = Stocks['GE']

# Select fixed 30-day window from IBM (e.g., days 1001-1030)
fixed_window_start = 1000  # Python 0-based index; 1001st row
fixed_window_end = 1030
IBM_fixed = IBM.iloc[fixed_window_start:fixed_window_end]

# Compute rolling correlation with all 30-day windows of GE
rolling_window_size = 30
correlations = []

for i in range(len(GE) - rolling_window_size + 1):
    GE_window = GE.iloc[i:i + rolling_window_size]
    if len(GE_window) == len(IBM_fixed):
        corr = IBM_fixed.corr(GE_window)
        correlations.append(corr)
    else:
        correlations.append(np.nan)

# Plot the results
plt.plot(correlations)
plt.title('Correlation: IBM (days 1001-1030) vs Rolling GE Windows')
plt.xlabel('Start index of GE window')
plt.ylabel('Correlation')
plt.grid(True)
plt.show()
