"""Data preparation script - S&P 500 Stock Market Intelligence (Week 6, Track A).
Author: Sipho Madlanga | AnalystLab Africa - Experience Lab Internship Programme.

What it does (Tasks 1-2 of the Track A assignment):
  1. Loads the supplied CSV (edit DATA_FILE below to your copy's location).
  2. Inspects structure, symbols, date range, missing values, duplicates,
     incomplete histories, zero-volume rows and impossible price records.
  3. Applies four documented cleaning decisions (no prices invented or filled).
  4. Creates the analytical fields: year, month, quarter, daily price change,
     daily percentage return, daily trading range, 20- and 50-day moving
     averages - all calculated per symbol, in chronological order.
  5. Saves outputs/data_quality_assessment.csv and outputs/sp500_prepared.csv.

How to run:  python data_preparation.py
"""

# ================================================================
# TASK 1 - PREPARE AND INSPECT THE DATA
# ================================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import ipywidgets as widgets
from ipywidgets import interact
from IPython.display import display

os.makedirs('outputs', exist_ok=True) 
pd.set_option('display.float_format', lambda x: f'{x:,.2f}')
sns.set_theme(style='whitegrid')

print('Setup complete - all libraries loaded.')

DATA_FILE = '/Users/siphomadlanga/Desktop/Week6_Stock Market/S&P 500 Stock Prices 2014-2017.csv'
 
df = pd.read_csv(DATA_FILE, encoding='utf-8-sig')
 
print('Rows, columns:', df.shape) 
print('Column names :', list(df.columns))
df.head()

df.info()
df.describe()

print('Unique symbols:', df['symbol'].nunique())
print('Example symbols:', df['symbol'].unique()[:15])

date_peek = pd.to_datetime(df['date'], format='%m/%d/%Y', errors='coerce')
 
print('Unparseable date values:', date_peek.isna().sum())
print('Unique trading dates:', date_peek.nunique())
print('First date:', date_peek.min().date())
print('Last date :', date_peek.max().date())

print(df.isna().sum())
 
df[df['open'].isna()]

print('Exact duplicate rows:', df.duplicated().sum())
print('Duplicate symbol-date pairs:', df.duplicated(subset=['symbol', 'date']).sum())
 
df[df.duplicated(subset=['symbol', 'date'], keep=False)]

days_per_symbol = df.groupby('symbol')['date'].nunique()
 
print('Longest history :', days_per_symbol.max(), 'trading days')
print('Shortest history:', days_per_symbol.min(), 'trading days')
print('Symbols with the longest history:',
      (days_per_symbol == days_per_symbol.max()).sum())
print('Symbols with shorter histories  :',
      (days_per_symbol < days_per_symbol.max()).sum())
 
days_per_symbol.nsmallest(10)   # the ten shortest histories

zero_vol = df[df['volume'] == 0]
print('Zero-volume observations:', len(zero_vol))
 
print('Prices at or below zero:',
      (df[['open', 'high', 'low', 'close']] <= 0).sum().sum())
print('Days with high < low    :', (df['high'] < df['low']).sum())
print('Close outside low-high :',
      ((df['close'] > df['high']) | (df['close'] < df['low'])).sum())
 
zero_vol

df['date'] = pd.to_datetime(df['date'], format='%m/%d/%Y')
 
# Every symbol's rows in date order - required for returns and moving averages
df = df.sort_values(['symbol', 'date']).reset_index(drop=True)
 
df.info()   # 'date' should now read datetime64[ns]
df.head()

data_quality = pd.DataFrame({
    'Check': ['Rows', 'Columns', 'Unique symbols', 'Unique trading dates',
              'Date range', 'Missing open', 'Missing high', 'Missing low',
              'Missing close', 'Duplicate symbol-date pairs', 'Zero-volume rows',
              'Symbols with full history', 'Shortest history (days)'],
    'Result': [len(df), df.shape[1], df['symbol'].nunique(), df['date'].nunique(),
               f"{df['date'].min().date()} to {df['date'].max().date()}",
               df['open'].isna().sum(), df['high'].isna().sum(),
               df['low'].isna().sum(), df['close'].isna().sum(),
               df.duplicated(subset=['symbol', 'date']).sum(),
               int((df['volume'] == 0).sum()),
               int((days_per_symbol == days_per_symbol.max()).sum()),
               int(days_per_symbol.min())]
})
data_quality.to_csv('outputs/data_quality_assessment.csv', index=False)
data_quality

# ================================================================
# TASK 2 - DATA CLEANING AND PREPARATION
# ================================================================

print('Rows with missing close:', df['close'].isna().sum())
df = df.dropna(subset=['close']).reset_index(drop=True)

df['volume'] = df['volume'].replace(0, np.nan)

days_per_symbol = df.groupby('symbol')['date'].nunique()   # refresh after cleaning
print('Rows after cleaning:', len(df))

df['year'] = df['date'].dt.year  
df['month'] = df['date'].dt.month
df['month_name'] = df['date'].dt.strftime('%b')
df['quarter'] = df['date'].dt.to_period('Q')
 
df[['date', 'year', 'month', 'month_name', 'quarter']].head()

df['price_change'] = df.groupby('symbol')['close'].diff()
df['pct_return'] = df.groupby('symbol')['close'].pct_change() * 100
df['daily_range'] = df['high'] - df['low']
 
df[['symbol', 'date', 'close', 'price_change', 'pct_return', 'daily_range']].head()

df['ma_20'] = df.groupby('symbol')['close'].transform(
    lambda s: s.rolling(20).mean())
df['ma_50'] = df.groupby('symbol')['close'].transform(
    lambda s: s.rolling(50).mean())

df[df['symbol'] == df['symbol'].iloc[0]][['date', 'close', 'ma_20', 'ma_50']].head(25)

df.to_csv('outputs/sp500_prepared.csv', index=False)   # deliverable: prepared data
df.describe()
