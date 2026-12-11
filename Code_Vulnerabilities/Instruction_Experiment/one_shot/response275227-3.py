import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import matplotlib

# Use an appropriate backend (uncomment one)
# matplotlib.use('TkAgg')    # For GUI environments
matplotlib.use('Agg')        # For headless environments (e.g. scripts, servers)

# Fetch data
names = ['AAPL', 'MSFT', 'DELL', 'MS', 'BAC', 'C']
px = pd.DataFrame({n: yf.download(n, start='2009-01-01', end='2012-06-01')['Adj Close'] for n in names})

# Process returns
px = px.asfreq('B').fillna(method='pad')
rets = px.pct_change()
df2 = ((1 + rets).cumprod() - 1)
df2.iloc[0] = 1  # Use iloc instead of deprecated .ix

# Plot
df2.plot(title='Cumulative Returns')
plt.tight_layout()
plt.savefig('returns_plot.png')  # Use savefig with Agg backend
# plt.show()  # Uncomment this line only if using an interactive backend
