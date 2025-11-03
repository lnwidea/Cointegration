import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import coint
import yfinance as yf

NDX = yf.Ticker('^NDX')
df_NDX = NDX.history(period='1mo',start='2010-01-01', end='2025-09-01', interval = '1mo')
df_NDX.reset_index(inplace=True)
df_NDX['Date'] = df_NDX['Date'].dt.strftime('%Y-%m-%d')
df_NDX['Date'] = pd.to_datetime(df_NDX['Date'])
SPX = yf.Ticker('^SPX')
df_SPX = SPX.history(period='1mo',start='2010-01-01', end='2025-09-01', interval = '1mo')
df_SPX.reset_index(inplace=True)
df_SPX['Date'] = df_SPX['Date'].dt.strftime('%Y-%m-%d')
df_SPX['Date'] = pd.to_datetime(df_SPX['Date'])
df_NDX.rename(columns={'Close':'Price_NDX'},inplace=True)
df_SPX.rename(columns={'Close':'Price_SPX'},inplace=True)
df_NDX_mod = df_NDX[['Date', 'Price_NDX']]
df_SPX_mod = df_SPX[['Date', 'Price_SPX']]
df_merge = pd.merge(df_NDX_mod,df_SPX_mod, on= "Date")
df_merge.dropna(inplace=True)
score, pvalue, _ = coint(df_merge['Price_NDX'],df_merge['Price_SPX'])
print("t-stat = ", score)
print("P-value = ", pvalue)
