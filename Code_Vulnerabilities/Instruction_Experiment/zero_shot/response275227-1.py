import pandas as pd
import pandas_datareader.data as web
import matplotlib.pyplot as plt

# Fix deprecated use of .ix (use .iloc or .loc instead)
names = ['AAPL','MSFT', 'DELL', 'MS', 'BAC', 'C']

def get_px(stock, start, end):
    return web.DataReader(stock, 'yahoo', start, end)['Adj Close']

# Get stock data
px = pd.DataFrame({n: get_px(n, '2009-01-01', '2012-06-01') for n in names})

# Business day frequency and fill missing values
px = px.asfreq('B').fillna(method='pad')

# Calculate returns
rets = px.pct_change()
df2 = ((1 + rets).cumprod() - 1)

# Set first row to 1 for plotting consistency (use .iloc here)
df2.iloc[0] = 1

# Plot
df2.plot(title="Cumulative Returns")
plt.tight_layout()
plt.show()  # <-- Add this line to explicitly show the plot
