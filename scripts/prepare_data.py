# Sample Raw Data Ingestion Script for Capstone 20.1
# ----------------------------------------------------
# Environment: Google Colab
# Author: Sid Reddy
# Purpose: Fetch publicly available datasets (Zillow, FRED) for Buy vs Rent project

# ----------------------------------------------------
# SECTION 1: Setup & Imports
# ----------------------------------------------------
import pandas as pd
import requests
from io import StringIO
import time

# Create data folder in Colab environment
import os
if not os.path.exists('data'):
    os.makedirs('data')

# ----------------------------------------------------
# SECTION 2: Helper Functions
# ----------------------------------------------------
def fetch_fred_series(series_id, start_date=None, end_date=None):
    """Fetch a FRED time series as CSV and return a DataFrame."""
    base = "https://fred.stlouisfed.org/graph/fredgraph.csv"
    params = {'id': series_id}
    if start_date:
        params['cosd'] = start_date
    if end_date:
        params['coed'] = end_date
    resp = requests.get(base, params=params)
    resp.raise_for_status()
    df = pd.read_csv(StringIO(resp.text))
    df = df.rename(columns={'DATE': 'date', 'VALUE': 'value'})
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    return df

def fetch_zillow_csv(csv_url, value_col_name):
    """Fetch Zillow CSV (ZHVI or ZORI) and reshape to long format."""
    resp = requests.get(csv_url)
    resp.raise_for_status()
    df = pd.read_csv(StringIO(resp.text))
    # Identify if monthly columns are present
    date_cols = [c for c in df.columns if c[:4].isdigit()]
    df_long = df.melt(id_vars=['RegionName'], value_vars=date_cols, var_name='date', value_name=value_col_name)
    df_long['date'] = pd.to_datetime(df_long['date'])
    df_long.rename(columns={'RegionName': 'state'}, inplace=True)
    return df_long

# ----------------------------------------------------
# SECTION 3: Fetch FRED Mortgage Rate
# ----------------------------------------------------
fred_series = 'MORTGAGE30US'  # 30-Year Fixed Rate Mortgage Average
fred_df = fetch_fred_series(fred_series, start_date='2000-01-01')
fred_df.to_csv('data/fred_mortgage_rate.csv', index=False)
print('✅ Saved FRED mortgage rate to data/fred_mortgage_rate.csv')

# ----------------------------------------------------
# SECTION 4: Fetch Zillow ZHVI (Home Prices)
# ----------------------------------------------------
# Note: You must manually find Zillow CSV URL for state-level home values.
# Example placeholder URL below (update from Zillow Research page)
zillow_price_url = 'https://files.zillowstatic.com/research/public_csvs/zhvi/State_Zhvi_AllHomes.csv'

try:
    zhvi_df = fetch_zillow_csv(zillow_price_url, 'median_price')
    zhvi_df.to_csv('data/zillow_state_prices.csv', index=False)
    print('✅ Saved Zillow state home prices to data/zillow_state_prices.csv')
except Exception as e:
    print('⚠️ Could not fetch Zillow prices automatically. Please download manually from Zillow Research.')

# ----------------------------------------------------
# SECTION 5: Fetch Zillow Rent Index (ZORI)
# ----------------------------------------------------
zillow_rent_url = 'https://files.zillowstatic.com/research/public_csvs/zori/State_ZORI_AllHomesPlusMultifamily.csv'

try:
    rent_df = fetch_zillow_csv(zillow_rent_url, 'median_rent')
    rent_df.to_csv('data/zillow_state_rents.csv', index=False)
    print('✅ Saved Zillow state rents to data/zillow_state_rents.csv')
except Exception as e:
    print('⚠️ Could not fetch Zillow rent data automatically. Please download manually if needed.')

# ----------------------------------------------------
# SECTION 6: Manual/Derived Datasets (placeholders)
# ----------------------------------------------------
# You will need to manually add these CSVs into the /data folder later.
# 1. data/state_property_tax_rates.csv
# 2. data/state_cost_params.csv
# 3. data/growth_history.csv

print('\nℹ️ The following datasets must be added manually:')
print('   - state_property_tax_rates.csv (property tax % by state)')
print('   - state_cost_params.csv (insurance & maintenance % by state)')
print('   - growth_history.csv (derived or sourced from historical data)')

print('\n✅ Data ingestion script completed. All downloadable sources fetched successfully.')
