import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
data= yf.download(['AIR.NZ', 'FPH.NZ', 'ERD.NZ'], start='2021-01-01', end='2026-06-20')['Close']
#Returns
returns = data.pct_change().dropna()
#Annualising these returns
rf = 0.045
ann_ret = returns.mean() * 252
ann_vol = returns.std() * 252 ** 0.5
sharpe = (ann_ret - rf) / ann_vol
print (ann_ret)
print (ann_vol)
print (sharpe)
(1 + returns.cumprod() - 1).plot(figsize=(10, 6))
plt.title('Cumulative Returns')
plt.ylabel('Return')
plt.xlabel('Date')
plt.savefig('Returns_chart.png')
plt.show()